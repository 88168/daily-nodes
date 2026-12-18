#!/usr/bin/env python3
# 莆仙戏自动录制：盯莆田二套+仙游台，含莆仙戏关键词才录，30分钟切段双存(GitHub Release暂存播放+阿里云盘备份)。
# 环境变量：RECORD_TOKEN（Worker 口令）、GITHUB_TOKEN（Actions 自带，需 contents:write）、WORKER_URL
# 参数：--minutes 窗口分钟数（默认 240）
import argparse, json, os, queue, re, sys, threading, time, urllib.request
from datetime import datetime, timezone, timedelta

BJ = timezone(timedelta(hours=8))
API = "https://mapi.ptbtv.com/api/v1/channel.php"
UA = "node"
# record.750319.xyz 在 Cloudflare 后，默认 Python-urllib UA 被 1010 拦 403，
# 所有请求 Worker 必须带正常 UA（2026-12-16 实测：urllib UA 403 / 浏览器 UA 200）
WORKER_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 putian-record"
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
            headers={"Authorization": "Bearer " + RECORD_TOKEN, "User-Agent": WORKER_UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            j = json.loads(r.read().decode())
        return j.get("refresh_token")
    def _token_to_worker(self, rt):
        req = urllib.request.Request(WORKER_URL + "/token",
            data=json.dumps({"refresh_token": rt}).encode(),
            headers={"Authorization": "Bearer " + RECORD_TOKEN, "Content-Type": "application/json", "User-Agent": WORKER_UA},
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
        # aligo 6.x: Aligo(refresh_token=...)，旧版 Aligo(auth=Auth(...)) 已不接受 auth 参数。
        # re_login=False：令牌失效直接报错，绝不在 Actions 里弹二维码挂起等扫码。
        from aligo import Aligo
        rt = self._token_from_worker()
        if not rt:
            raise RuntimeError("Worker 里没有 refresh_token")
        self.ali = Aligo(refresh_token=rt, re_login=False)
        self._sync_back()
        for it in self.ali.get_file_list():
            if it.type == "folder" and it.name == FOLDER_NAME:
                self.folder_id = it.file_id
        if not self.folder_id:
            f = self.ali.create_folder(FOLDER_NAME)
            self.folder_id = f.file_id
        log("[阿里云] 已连接，录制文件夹 id 已就绪")
    def list_names(self):
        """阿里录制文件夹现有文件名集合（补传去重用）。"""
        with self.lock:
            if self.ali is None:
                self.connect()
            return {it.name for it in self.ali.get_file_list(parent_file_id=self.folder_id)}
    def preflight(self):
        """上传前校验令牌/账号/文件夹，403 时能分清是令牌、账号还是分片上传环节。"""
        user = self.ali.get_user()
        log("[阿里云] preflight user ok, drive_id=%s folder=%s" % (
            getattr(user, "default_drive_id", "?"), self.folder_id))
    # 并行分片：单连接传阿里只有约18KiB/s，32路并行实测约274KiB/s近线性(2026-12-18测速)。
    PART_SIZE = 10 * 1024 * 1024  # 与 aligo 默认片长一致(服务端已验证接受)
    PARALLEL = 32
    @staticmethod
    def plan_parts(size, part_size=None):
        """片计划 [(part_number, offset, part_len)]。整除时末片=整片长，
        绝不产生0字节末片；非整除末片=余数。"""
        ps = part_size or Aliyun.PART_SIZE
        if size <= 0:
            return []
        n = (size + ps - 1) // ps
        return [(i + 1, i * ps, min(ps, size - i * ps)) for i in range(n)]
    def _upload_parallel(self, path, name):
        """借 aligo create/complete，自己并行 PUT 分片。
        末片400 InvalidPartSize 根因：create 时 part_info_list 只填 part_number、
        不填 part_size，服务端按其默认片长推算末片期望大小，与实际末片长不符即拒。
        修法：create/get_upload_url/complete 三处 UploadPartInfo 都显式填真实 part_size
        (末片填余数/整除填整片)，PUT 字节数与声明严格一致并断言。"""
        import hashlib
        from concurrent.futures import ThreadPoolExecutor, as_completed
        import requests
        from aligo.request import CreateFileRequest, CompleteFileRequest, GetUploadUrlRequest
        from aligo.types import UploadPartInfo
        size = os.path.getsize(path)
        plan = self.plan_parts(size)
        assert sum(p[2] for p in plan) == size
        with open(path, "rb") as f:
            pre_hash = hashlib.sha1(f.read(1024)).hexdigest()
        body = CreateFileRequest(
            drive_id=self.ali.default_drive_id,
            part_info_list=[UploadPartInfo(part_number=n, part_size=ln) for n, _, ln in plan],
            parent_file_id=self.folder_id, name=name, type="file",
            check_name_mode="auto_rename", size=size, pre_hash=pre_hash)
        part_info = self.ali.create_file(body)
        if getattr(part_info, "code", None) == "PreHashMatched":
            # 前1KB撞哈希才走全文件哈希/秒传；其分片同为10MB，与本计划一致
            part_info = self.ali._content_hash(file_path=path, file_size=size, name=name,
                parent_file_id=self.folder_id, drive_id=self.ali.default_drive_id,
                check_name_mode="auto_rename")
            if getattr(part_info, "rapid_upload", False):
                log("[上传] 秒传成功", name)
                return
        urls = {p.part_number: p.upload_url for p in (part_info.part_info_list or [])}
        if len(urls) != len(plan) or not all(urls.values()):
            raise RuntimeError("create 返回分片数/URL不全 %d/%d" % (len(urls), len(plan)))
        refresh_lock = threading.Lock()
        done = {"n": 0, "bytes": 0}
        done_lock = threading.Lock()
        t0 = time.time()
        def refresh_url(part_number, part_len):
            with refresh_lock:
                r = self.ali.get_upload_url(GetUploadUrlRequest(
                    drive_id=part_info.drive_id, file_id=part_info.file_id,
                    upload_id=part_info.upload_id,
                    part_info_list=[UploadPartInfo(part_number=part_number, part_size=part_len)]))
                for p in r.part_info_list or []:
                    if p.part_number == part_number and p.upload_url:
                        return p.upload_url
            raise RuntimeError("刷新分片URL失败 part%d" % part_number)
        def put_one(item):
            part_number, offset, part_len = item
            with open(path, "rb") as f:
                f.seek(offset)
                data = f.read(part_len)
            if len(data) != part_len:
                raise RuntimeError("分片读短 part%d %d!=%d" % (part_number, len(data), part_len))
            url = urls[part_number]
            last = None
            for attempt in range(1, 6):
                try:
                    resp = requests.put(url, data=data, timeout=(30, 1800))
                    if resp.status_code in (200, 204):
                        with done_lock:
                            done["n"] += 1; done["bytes"] += part_len
                            if done["n"] % 10 == 0 or done["n"] == len(plan):
                                el = max(time.time() - t0, 1)
                                log("[上传] %s %d/%d片 %.0fKiB/s" % (
                                    name, done["n"], len(plan), done["bytes"] / 1024 / el))
                        return part_number, resp.headers.get("ETag", "").strip('"')
                    last = RuntimeError("part%d HTTP %s %s" % (
                        part_number, resp.status_code, resp.text[:300]))
                    if resp.status_code == 403:  # URL过期，刷新后重试本片
                        url = refresh_url(part_number, part_len)
                except Exception as e:
                    last = e
                if attempt < 5:
                    time.sleep(min(60, 5 * attempt))
            raise last
        etags = {}
        workers = min(self.PARALLEL, len(plan))
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = [ex.submit(put_one, item) for item in plan]
            for fut in as_completed(futs):
                n, etag = fut.result()  # 任一片最终失败整段抛错，外层重连重试
                etags[n] = etag
        complete = self.ali.complete_file(CompleteFileRequest(
            drive_id=part_info.drive_id, file_id=part_info.file_id,
            upload_id=part_info.upload_id,
            part_info_list=[UploadPartInfo(part_number=n, part_size=ln,
                                           etag=etags.get(n) or None)
                            for n, _, ln in plan]))
        log("[上传] complete ok", name, getattr(complete, "file_id", "?"),
            "%.0fKiB/s" % (size / 1024 / max(time.time() - t0, 1)))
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
                    self._upload_parallel(path, name)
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

# ---------- GitHub Release 暂存(播放源,固定tag recordings,留最近12段) ----------
import urllib.parse, urllib.error
GH_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GH_REPO = os.environ.get("GITHUB_REPOSITORY", "88168/daily-nodes")
GH_TAG = "recordings"
GH_MAX_ASSETS = 12
GH_MAX_TOTAL = 8 * 1024**3
def _gh_req(url, data=None, method="GET", ctype="application/json", timeout=120, raw_file=None, size=None):
    headers = {"Authorization": "Bearer " + GH_TOKEN,
               "Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "putian-record"}
    if ctype: headers["Content-Type"] = ctype
    if size is not None: headers["Content-Length"] = str(size)
    req = urllib.request.Request(url, data=raw_file if raw_file is not None else data,
                                 headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError("GitHub %s %s HTTP %s %s" % (method, url.split('?')[0], e.code,
                           e.read().decode('utf-8', 'ignore')[:300]))
def _gh_release():
    api = "https://api.github.com/repos/%s/releases" % GH_REPO
    try:
        return _gh_req(api + "/tags/" + GH_TAG)
    except RuntimeError as e:
        if "HTTP 404" not in str(e): raise
    return _gh_req(api, data=json.dumps({
        "tag_name": GH_TAG, "name": "莆仙戏录制暂存",
        "body": "自动录制暂存，只留最近%d段，勿手动删tag" % GH_MAX_ASSETS}).encode(), method="POST")
def asset_name(name):
    # GitHub 附件名会把中文改掉，用 ASCII 名；显示名存 Worker 清单
    stream = "pttv2" if "莆田二套" in name else ("xytv" if "仙游" in name else "tv")
    m = re.match(r"(\d{8}-\d{4})-.*-(\d+)\.ts$", name)
    if m: return "%s-%s-%s.ts" % (m.group(1), stream, m.group(2))
    return re.sub(r"[^A-Za-z0-9._-]", "-", name)
def _manifest_sync(assets, display):
    """把暂存清单写进 Worker KV，/list 不用调 GitHub API(未认证限流)。"""
    try:
        req = urllib.request.Request(WORKER_URL + "/manifest",
            headers={"Authorization": "Bearer " + RECORD_TOKEN, "User-Agent": WORKER_UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            old = {it.get("asset"): it.get("name") for it in json.loads(r.read().decode()).get("items", [])}
    except Exception:
        old = {}
    old.update(display)
    items = [{"name": old.get(a["name"], a["name"]), "asset": a["name"],
              "size": a["size"], "uploaded": a.get("created_at", "")} for a in assets]
    req = urllib.request.Request(WORKER_URL + "/manifest",
        data=json.dumps({"items": items}).encode(), method="PUT",
        headers={"Authorization": "Bearer " + RECORD_TOKEN, "Content-Type": "application/json", "User-Agent": WORKER_UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        r.read()
    log("[暂存] 清单已同步 Worker", len(items), "段")
def _gh_assets(rel):
    return _gh_req("https://api.github.com/repos/%s/releases/%d/assets?per_page=100"
                   % (GH_REPO, rel["id"]))
def _gh_cleanup(rel, display):
    assets = sorted(_gh_assets(rel), key=lambda a: a.get("created_at", ""), reverse=True)
    keep, total = [], 0
    for a in assets:
        if len(keep) < GH_MAX_ASSETS and total + a["size"] <= GH_MAX_TOTAL:
            keep.append(a); total += a["size"]
        else:
            _gh_req(a["url"], method="DELETE")
            log("[暂存] 删旧附件", a["name"], a["size"] // 1048576, "MB")
    _manifest_sync(keep, display)
    return keep
def upload_github(path, name):
    size = os.path.getsize(path)
    if size == 0:
        log("[暂存] 跳过0字节段", name); return
    if not GH_TOKEN:
        raise RuntimeError("没有 GITHUB_TOKEN，workflow 需 contents:write 并传 env")
    rel = _gh_release()
    asset = asset_name(name)
    for a in _gh_assets(rel):
        if a["name"] == asset:
            _gh_req(a["url"], method="DELETE")
            log("[暂存] 删同名旧附件", asset)
    url = "https://uploads.github.com/repos/%s/releases/%d/assets?name=%s" % (
        GH_REPO, rel["id"], urllib.parse.quote(asset))
    last = None
    for attempt in range(1, 4):
        try:
            log("[暂存] 上传", asset, size // 1048576, "MB 第%d次" % attempt)
            with open(path, "rb") as f:
                j = _gh_req(url, method="POST", ctype="video/mp2t",
                            raw_file=f, size=size, timeout=1800)
            log("[暂存] 上传完成", asset, j.get("size"))
            break
        except Exception as e:
            last = e; log("[暂存] 第%d次失败" % attempt, asset, e)
            if attempt < 3: time.sleep(20 * attempt)
    else:
        raise last
    _gh_cleanup(rel, {asset: name})
def cleanup_github():
    if not GH_TOKEN:
        log("[暂存] 无 GITHUB_TOKEN，跳过清理"); return
    try:
        _gh_cleanup(_gh_release(), {})
    except Exception as e:
        log("[暂存] 清理失败(不影响录制)", e)

def backfill_aliyun():
    """启动补传：GitHub暂存里阿里云盘还没有的段，下载后补传备份。
    按显示名去重；失败只记日志，不影响录制与暂存播放。"""
    if not GH_TOKEN:
        log("[补传] 无 GITHUB_TOKEN，跳过"); return
    try:
        assets = _gh_assets(_gh_release())
        if not assets:
            log("[补传] 暂存为空"); return
        display = {}
        try:
            req = urllib.request.Request(WORKER_URL + "/manifest",
                headers={"Authorization": "Bearer " + RECORD_TOKEN, "User-Agent": WORKER_UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                display = {it.get("asset"): it.get("name")
                           for it in json.loads(r.read().decode()).get("items", [])}
        except Exception as e:
            log("[补传] 清单读取失败，用附件名", e)
        existing = ALI.list_names()
        todo = [a for a in assets if display.get(a["name"], a["name"]) not in existing]
        log("[补传] 暂存", len(assets), "段，阿里已有", len(existing), "个文件，待补", len(todo), "段")
        for a in sorted(todo, key=lambda x: x.get("created_at", "")):
            name = display.get(a["name"], a["name"])
            tmp = os.path.join("/tmp/rec", "backfill-" + a["name"])
            try:
                log("[补传] 下载暂存段", name, a["size"] // 1048576, "MB")
                req = urllib.request.Request(a["browser_download_url"],
                                             headers={"User-Agent": "putian-record"})
                with urllib.request.urlopen(req, timeout=1800) as r, open(tmp, "wb") as f:
                    while True:
                        buf = r.read(1 << 20)
                        if not buf: break
                        f.write(buf)
                if os.path.getsize(tmp) != a["size"]:
                    raise RuntimeError("下载大小不一致 %d != %d" % (os.path.getsize(tmp), a["size"]))
                ALI.upload(tmp, name)
                log("[补传] 完成", name)
            except Exception as e:
                log("[补传] 失败(下轮再补)", name, e)
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
    except Exception as e:
        log("[补传] 整体失败(不影响录制)", e)

ALI = Aliyun()
state = {ch["stream"]: {"program": "", "url": "", "recording": False} for ch in CHANNELS}
stop_at = 0

# 双队列拆分：GitHub暂存优先且独立，阿里备份慢/失败绝不堵暂存队列。
# 段先入暂存队列，暂存处理完转阿里队列；本地文件等阿里处理完才删/保留兜底。
GH_Q = queue.Queue()
ALI_Q = queue.Queue()

def _gh_worker():
    while True:
        item = GH_Q.get()
        if item is None:
            GH_Q.task_done()
            return
        path, name = item
        gh_ok = False
        try:
            upload_github(path, name); gh_ok = True
        except Exception as e:
            log("[暂存] 上传失败(继续传阿里云盘备份)", name, e)
        ALI_Q.put((path, name, gh_ok))
        GH_Q.task_done()

def _ali_worker():
    while True:
        item = ALI_Q.get()
        if item is None:
            ALI_Q.task_done()
            return
        path, name, gh_ok = item
        ali_ok = False
        try:
            ALI.upload(path, name); ali_ok = True
        except Exception as e:
            log("[阿里云] 备份失败(暂存播放不受影响)" if gh_ok else "[阿里云] 备份失败", name, e)
        if gh_ok or ali_ok:
            if os.path.exists(path):
                os.remove(path)
            log("[双存]", name, "GitHub暂存=%s 阿里云=%s" % (gh_ok, ali_ok))
        else:
            # 两边都失败才保留本地，工作流 artifact 兜底存下来，不随 runner 销毁
            log("[双存] 两边都失败保留本地(等artifact兜底)", name)
        ALI_Q.task_done()

threading.Thread(target=_gh_worker, daemon=True).start()
threading.Thread(target=_ali_worker, daemon=True).start()

def upload_async(path, name):
    GH_Q.put((path, name))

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
    # 先补传阿里备份、再清理暂存旧段（清理在补传后，避免删掉未备份段）；后台跑不挡录制
    def _backfill_then_cleanup():
        backfill_aliyun()
        cleanup_github()
    threading.Thread(target=_backfill_then_cleanup, daemon=True).start()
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
    log("窗口结束，等上传队列清空(最多50分钟)，暂存待传约", GH_Q.qsize(), "阿里待传约", ALI_Q.qsize())
    deadline = time.time() + 50 * 60
    while (GH_Q.unfinished_tasks or ALI_Q.unfinished_tasks) and time.time() < deadline:
        time.sleep(10)
    if GH_Q.unfinished_tasks or ALI_Q.unfinished_tasks:
        log("[上传] 收尾超时，暂存剩", GH_Q.unfinished_tasks, "阿里剩", ALI_Q.unfinished_tasks, "段未完成，靠artifact兜底")
    else:
        log("[上传] 队列已清空")
    log("RECORD_DONE")

if __name__ == "__main__":
    main()
