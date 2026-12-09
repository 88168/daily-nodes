#!/usr/bin/env python3
# 莆仙戏自动录制：盯莆田二套+仙游台当前节目名，含莆仙戏关键词才录，30分钟切段传阿里云盘。
# 环境变量：RECORD_TOKEN（Worker 口令）、WORKER_URL（默认 putian-record Worker）
# 参数：--minutes 窗口分钟数（默认 240）
import argparse, json, os, re, sys, threading, time, urllib.request
from datetime import datetime, timezone, timedelta

BJ = timezone(timedelta(hours=8))
API = "https://mapi.ptbtv.com/api/v1/channel.php"
UA = "node"
CHANNELS = [
    {"id": 5, "stream": "pttv2", "name": "莆田二套"},
    {"id": 6, "stream": "xytv", "name": "仙游电视台"},
]
KEYWORDS = ["莆仙戏", "剧场", "戏曲", "鲤声"]
CHUNK_SECONDS = 30 * 60
WORKER_URL = os.environ.get("WORKER_URL", "https://putian-record.chen168.workers.dev")
RECORD_TOKEN = os.environ.get("RECORD_TOKEN", "")
FOLDER_NAME = "莆仙戏录制"

def log(*a):
    print(datetime.now(BJ).strftime("%H:%M:%S"), *a, flush=True)

def http_get(url, timeout=15, headers=None):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()

def fetch_channels():
    _, raw = http_get(API, headers={"User-Agent": UA, "Accept": "application/json"})
    payload = json.loads(raw.decode("utf-8"))
    out = {}
    for ch in CHANNELS:
        for item in payload:
            if isinstance(item, dict) and item.get("id") == ch["id"]:
                prog = ""
                cp = item.get("cur_program")
                if isinstance(cp, dict) and cp.get("program"):
                    prog = cp["program"]
                url = item.get("m3u8") if isinstance(item.get("m3u8"), str) else ""
                if not url:
                    for s in item.get("channel_stream") or []:
                        if isinstance(s, dict) and isinstance(s.get("m3u8"), str) and ch["stream"] in s["m3u8"]:
                            url = s["m3u8"]; break
                out[ch["stream"]] = {"program": prog, "url": url, "name": ch["name"]}
    return out

def is_opera(prog):
    return any(k in (prog or "") for k in KEYWORDS)

def safe_name(s):
    s = re.sub(r"[\\/:*?\"<>|]", "", s or "").strip()
    return s[:40] or "莆仙戏"

# ---------- 阿里云盘 ----------
class Aliyun:
    def __init__(self):
        self.ali = None
        self.folder_id = None
        self.lock = threading.Lock()
    def _token_from_worker(self):
        req = urllib.request.Request(WORKER_URL + "/token",
            headers={"Authorization": "Bearer " + RECORD_TOKEN})
        with urllib.request.urlopen(req, timeout=20) as r:
            j = json.loads(r.read().decode())
        return j.get("refresh_token")
    def _token_to_worker(self, rt):
        req = urllib.request.Request(WORKER_URL + "/token",
            data=json.dumps({"refresh_token": rt}).encode(),
            headers={"Authorization": "Bearer " + RECORD_TOKEN, "Content-Type": "application/json"},
            method="PUT")
        with urllib.request.urlopen(req, timeout=20) as r:
            r.read()
    def _sync_back(self):
        try:
            p = os.path.expanduser("~/.aligo/aligo.json")
            with open(p) as f:
                rt = json.load(f).get("refresh_token")
            if rt:
                self._token_to_worker(rt)
                log("[阿里云] 轮换令牌已写回 Worker")
        except Exception as e:
            log("[阿里云] 令牌写回失败:", e)
    def connect(self):
        from aligo import Aligo, Auth
        rt = self._token_from_worker()
        if not rt:
            raise RuntimeError("Worker 里没有 refresh_token")
        self.ali = Aligo(auth=Auth(refresh_token=rt))
        self._sync_back()
        for it in self.ali.get_file_list():
            if it.type == "folder" and it.name == FOLDER_NAME:
                self.folder_id = it.file_id
        if not self.folder_id:
            f = self.ali.create_folder(FOLDER_NAME)
            self.folder_id = f.file_id
        log("[阿里云] 已连接，录制文件夹 id 已就绪")
    def upload(self, path, name):
        with self.lock:
            if self.ali is None:
                self.connect()
            log("[上传] 开始", name, os.path.getsize(path) // 1048576, "MB")
            self.ali.upload_file(path, parent_file_id=self.folder_id, name=name)
            log("[上传] 完成", name)
            self._sync_back()

ALI = Aliyun()
state = {ch["stream"]: {"program": "", "url": "", "recording": False} for ch in CHANNELS}
stop_at = 0

def upload_async(path, name):
    def job():
        try:
            ALI.upload(path, name)
            os.remove(path)
        except Exception as e:
            log("[上传] 失败保留本地", name, e)
    threading.Thread(target=job, daemon=True).start()

def record_channel(ch):
    stream, name = ch["stream"], ch["name"]
    seen = set()
    chunk = None; chunk_start = 0; part = 0; prog_name = ""
    def open_chunk():
        nonlocal chunk, chunk_start, part
        part += 1
        ts = datetime.now(BJ).strftime("%Y%m%d-%H%M")
        fname = "%s-%s-%s-%d.ts" % (ts, name, safe_name(prog_name), part)
        path = os.path.join("/tmp/rec", fname)
        chunk = open(path, "wb"); chunk_start = time.time()
        log("[录制]", name, "开段", fname)
        return path, fname
    cur_path = cur_name = None
    while time.time() < stop_at:
        st = state[stream]
        if not (st["recording"] and is_opera(st["program"])):
            if chunk:
                chunk.close(); chunk = None
                log("[录制]", name, "节目结束，收段", cur_name)
                upload_async(cur_path, cur_name)
            time.sleep(5); continue
        if chunk is None:
            prog_name = st["program"]; part = 0; seen = set()
            cur_path, cur_name = open_chunk()
        if time.time() - chunk_start >= CHUNK_SECONDS:
            chunk.close()
            upload_async(cur_path, cur_name)
            cur_path, cur_name = open_chunk()
        url = st["url"]
        try:
            _, raw = http_get(url, timeout=10, headers={"User-Agent": UA})
            base = url.rsplit("/", 1)[0] + "/"
            for line in raw.decode("utf-8", "ignore").splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                seg = line if line.startswith("http") else urllib.request.urljoin(base, line)
                key = seg.split("?")[0]
                if key in seen:
                    continue
                seen.add(key)
                for attempt in range(3):
                    try:
                        _, data = http_get(seg, timeout=20, headers={"User-Agent": UA})
                        chunk.write(data); chunk.flush()
                        break
                    except Exception as e:
                        if attempt == 2:
                            log("[录制]", name, "分片失败", e)
                        time.sleep(2)
        except Exception as e:
            log("[录制]", name, "清单失败", e)
            time.sleep(5)
        time.sleep(6)
    if chunk:
        chunk.close()
        upload_async(cur_path, cur_name)
    log("[录制]", name, "窗口结束")

def main():
    global stop_at
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=int, default=240)
    args = ap.parse_args()
    os.makedirs("/tmp/rec", exist_ok=True)
    stop_at = time.time() + args.minutes * 60
    log("录制窗口", args.minutes, "分钟，盯节目名:", KEYWORDS)
    threads = [threading.Thread(target=record_channel, args=(ch,), daemon=True) for ch in CHANNELS]
    for t in threads: t.start()
    while time.time() < stop_at:
        try:
            info = fetch_channels()
            for stream, d in info.items():
                st = state[stream]
                if d["program"] != st["program"]:
                    log("[节目]", d["name"], "当前:", d["program"] or "—",
                        "→ 录" if is_opera(d["program"]) else "→ 不录")
                st["program"] = d["program"]
                if d["url"]:
                    st["url"] = d["url"]
                st["recording"] = True
        except Exception as e:
            log("[节目] 接口失败:", e)
        time.sleep(60)
    log("窗口结束，等上传收尾 120 秒")
    time.sleep(120)
    log("RECORD_DONE")

if __name__ == "__main__":
    main()
