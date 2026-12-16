#!/usr/bin/env python3
# 莆仙戏自动录制：盯莆田二套+仙游台，含莆仙戏关键词才录，30分钟切段双存(R2播放留3天+阿里云盘备份)。
# 环境变量：RECORD_TOKEN（Worker 口令）、WORKER_URL（默认 putian-record Worker）
# 参数：--minutes 窗口分钟数（默认 240）
import argparse, json, os, queue, re, sys, threading, time, urllib.request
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
WORKER_URL = os.environ.get("WORKER_URL", "https://record.750319.xyz")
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

def parse_playlist(text, base):
    """返回 [(seq, seg_url)]。seq 用 EXT-X-MEDIA-SEQUENCE 递增；
    莆田分片文件名会回收复用（同名不同内容），绝不能用文件名/去query的URL做去重键，
    否则第一批后全被 seen 挡掉、后续段 0 字节（2026-12-15 实测真因）。"""
    seq = None
    out = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#EXT-X-MEDIA-SEQUENCE:"):
            try: seq = int(line.split(":", 1)[1])
            except ValueError: seq = None
            continue
        if not line or line.startswith("#"):
            continue
        seg = line if line.startswith("http") else urllib.request.urljoin(base, line)
        out.append((seq, seg))
        if seq is not None: seq += 1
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
    def preflight(self):
        """上传前校验令牌/账号/文件夹，403 时能分清是令牌、账号还是分片上传环节。"""
        user = self.ali.get_user()
        log("[阿里云] preflight user ok, drive_id=%s folder=%s" % (
            getattr(user, "default_drive_id", "?"), self.folder_id))
    def upload(self, path, name):
        if os.path.getsize(path) == 0:
            log("[上传] 跳过0字节段", name); return
        # 失败重试3次，每次断开重连、从 Worker 取最新令牌：
        # 403/401 常是令牌被另一端(Worker /list、网页版)轮换作废，重连即可恢复。
        with self.lock:
            last = None
            for attempt in range(1, 4):
                try:
                    if self.ali is None:
                        self.connect()
                    self.preflight()
                    log("[上传] 开始", name, os.path.getsize(path) // 1048576, "MB",
                        "第%d次" % attempt)
                    self.ali.upload_file(path, parent_file_id=self.folder_id, name=name)
                    log("[上传] 完成", name)
                    self._sync_back()
                    return
                except Exception as e:
                    last = e
                    detail = ""
                    resp = getattr(e, "response", None)
                    if resp is not None:
                        detail = " HTTP %s body=%s headers=%s" % (
                            getattr(resp, "status_code", "?"),
                            (getattr(resp, "text", "") or "")[:2000],
                            dict(getattr(resp, "headers", {}) or {}))
                    else:
                        detail = " args=%r" % (getattr(e, "args", ()),)
                    log("[上传] 第%d次失败" % attempt, name, type(e).__name__, e, detail)
                    self.ali = None
                    self.folder_id = None
                    if attempt < 3:
                        time.sleep(30 * attempt)
            raise last

# ---------- R2 双存(播放源,经 Worker 分片上传,留3天) ----------
import urllib.parse, urllib.error
R2_PART = 64 * 1048576
def _worker_req(path, data=None, method="POST", ctype=None, timeout=300):
    headers = {"Authorization": "Bearer " + RECORD_TOKEN}
    if ctype: headers["Content-Type"] = ctype
    req = urllib.request.Request(WORKER_URL + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError("Worker %s HTTP %s %s" % (path, e.code, e.read().decode('utf-8','ignore')[:300]))
def upload_r2(path, name):
    size = os.path.getsize(path)
    if size == 0:
        log("[R2] 跳过0字节段", name); return
    q = urllib.parse.quote(name)
    if size <= R2_PART:
        with open(path, "rb") as f: data = f.read()
        j = _worker_req("/upload/" + q, data=data, ctype="video/mp2t")
        log("[R2] 直传完成", name, j.get("size"))
        return
    j = _worker_req("/r2-multipart/create/" + q, data=b"")
    uid = j["uploadId"]; parts = []
    try:
        with open(path, "rb") as f:
            n = 0
            while True:
                data = f.read(R2_PART)
                if not data: break
                n += 1
                for attempt in range(1, 4):
                    try:
                        pj = _worker_req("/r2-multipart/part/%s?uploadId=%s&part=%d" % (q, uid, n),
                                         data=data, ctype="video/mp2t")
                        break
                    except Exception as e:
                        log("[R2] 分片%d第%d次失败" % (n, attempt), e)
                        if attempt == 3: raise
                        time.sleep(10 * attempt)
                parts.append({"partNumber": pj["partNumber"], "etag": pj["etag"]})
                log("[R2] 分片", n, "/", (size + R2_PART - 1) // R2_PART, name)
        j = _worker_req("/r2-multipart/complete/%s?uploadId=%s" % (q, uid),
                        data=json.dumps({"uploadId": uid, "parts": parts}).encode(),
                        ctype="application/json")
        log("[R2] 分片上传完成", name, j.get("size"), "清理旧文件", j.get("cleaned"))
    except Exception:
        try: _worker_req("/r2-multipart/abort/%s?uploadId=%s" % (q, uid),
                         data=json.dumps({"uploadId": uid}).encode(), ctype="application/json", timeout=30)
        except Exception: pass
        raise
def cleanup_r2():
    try:
        j = _worker_req("/cleanup", data=b"", timeout=60)
        log("[R2] 清理3天前文件", j.get("deleted"))
    except Exception as e:
        log("[R2] 清理失败(不影响录制)", e)

ALI = Aliyun()
state = {ch["stream"]: {"program": "", "url": "", "recording": False} for ch in CHANNELS}
stop_at = 0

# 上传走单队列串行处理。旧版每段开一个 daemon 线程、窗口结束只等120秒：
# 30分钟段约700MB，两台串行上传远超120秒，进程退出会把最后一段截断/丢掉。
UPLOAD_Q = queue.Queue()

def _upload_worker():
    while True:
        item = UPLOAD_Q.get()
        if item is None:
            UPLOAD_Q.task_done()
            return
        path, name = item
        r2_ok = ali_ok = False
        try:
            upload_r2(path, name); r2_ok = True
        except Exception as e:
            log("[R2] 上传失败(继续传阿里云盘备份)", name, e)
        try:
            ALI.upload(path, name); ali_ok = True
        except Exception as e:
            log("[阿里云] 备份失败(R2播放不受影响)" if r2_ok else "[阿里云] 备份失败", name, e)
        if r2_ok or ali_ok:
            os.remove(path)
            log("[双存]", name, "R2=%s 阿里云=%s" % (r2_ok, ali_ok))
        else:
            # 两边都失败才保留本地，工作流 artifact 兜底存下来，不随 runner 销毁
            log("[双存] 两边都失败保留本地(等artifact兜底)", name)
        UPLOAD_Q.task_done()

threading.Thread(target=_upload_worker, daemon=True).start()

def upload_async(path, name):
    UPLOAD_Q.put((path, name))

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
            text = raw.decode("utf-8", "ignore")
            items = parse_playlist(text, base)
            # 主清单跟进子清单（旧 bug：把子清单文本写进 .ts 导致空段）
            if items and all(".m3u8" in s for _, s in items):
                sub = items[0][1]
                _, raw2 = http_get(sub, timeout=10, headers={"User-Agent": UA})
                base = sub.rsplit("/", 1)[0] + "/"
                items = parse_playlist(raw2.decode("utf-8", "ignore"), base)
            for seq, seg in items:
                # 去重键：有序号用序号；无序号用完整URL（含签名query，文件名回收时query不同）
                key = ("seq", seq) if seq is not None else ("url", seg)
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
            if len(seen) > 5000:
                seen = set(sorted([k for k in seen if k[0] == "seq"], key=lambda k: k[1])[-1000:])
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
    cleanup_r2()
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
    # 等上传队列真正清空(最多50分钟；工作流 timeout 350 分钟、窗口默认240，有余量)。
    # 旧版固定等120秒就退出，最后一段大文件必被截断。
    for t in threads:
        t.join(timeout=60)  # 等录制线程把最后一段收尾入队，避免误判队列已空
    log("窗口结束，等上传队列清空(最多50分钟)，待传段数约", UPLOAD_Q.qsize())
    deadline = time.time() + 50 * 60
    while UPLOAD_Q.unfinished_tasks and time.time() < deadline:
        time.sleep(10)
    if UPLOAD_Q.unfinished_tasks:
        log("[上传] 收尾超时，仍有", UPLOAD_Q.unfinished_tasks, "段未完成，靠artifact兜底")
    else:
        log("[上传] 队列已清空")
    log("RECORD_DONE")

if __name__ == "__main__":
    main()
