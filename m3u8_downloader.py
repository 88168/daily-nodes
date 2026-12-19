# -*- coding: utf-8 -*-
"""
chen168 m3u8 下载器
- 粘贴 m3u8 地址下载，自动合并分片
- 普通文件直链（GitHub Release 等）16 连接分段并行下载，不走代理直连，断点续传
- 合并 TS 分卷：多选本地 .ts（如戏曲 -1/-2 两卷）按文件名排序二进制拼接成一整部
- 支持批量：导入 txt 清单（每行 剧名,地址 或纯地址）
- 只用 Python 自带库，不用装任何东西
- 电脑装了 ffmpeg 的话自动转 mp4，没装就出 .ts（播放器都能播）
运行：双击 启动.bat，或 python m3u8下载器.py
"""
import os, re, sys, json, time, threading, urllib.request, urllib.parse, subprocess, shutil
import tkinter as tk
from concurrent.futures import ThreadPoolExecutor
from tkinter import ttk, filedialog, messagebox

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
def _default_out():
    cfg = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "m3u8下载器设置.txt")
    try:
        saved = open(cfg, encoding="utf-8").read().strip()
        if saved:
            return saved
    except Exception:
        pass
    return os.path.join(os.path.expanduser("~"), "Downloads", "m3u8下载")

OUT_DIR = _default_out()

def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def parse_m3u8(url, depth=0):
    """返回分片地址列表；主清单自动选最高码率子清单"""
    text = fetch(url).decode("utf-8", "ignore")
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if "#EXT-X-STREAM-INF" in text and depth < 3:
        best, best_bw = None, -1
        for i, l in enumerate(lines):
            if l.startswith("#EXT-X-STREAM-INF"):
                m = re.search(r"BANDWIDTH=(\d+)", l)
                bw = int(m.group(1)) if m else 0
                if bw > best_bw and i + 1 < len(lines):
                    best_bw, best = bw, urllib.parse.urljoin(url, lines[i + 1])
        if best:
            return parse_m3u8(best, depth + 1)
    segs = [urllib.parse.urljoin(url, l) for l in lines if not l.startswith("#")]
    return segs

def safe_name(name):
    return re.sub(r'[\\/:*?"<>|]', "_", name).strip() or "视频"

# ---------- 普通文件多连接分段并行下载（GitHub Release 等直链） ----------
FILE_CONNS = 16                 # 并行连接数
MIN_SEG = 4 * 1024 * 1024       # 每段至少 4MB，小文件自动少开连接

class RangeNotSupported(Exception):
    pass

def _direct_opener():
    """不走代理直连：空 ProxyHandler 屏蔽系统/环境代理设置"""
    return urllib.request.build_opener(urllib.request.ProxyHandler({}))

def plan_segments(size, conns=FILE_CONNS, min_seg=MIN_SEG):
    """把 size 字节切成至多 conns 段，返回 [(start, end_inclusive), ...]"""
    if size <= 0:
        return []
    n = max(1, min(conns, -(-size // min_seg)))
    seg = -(-size // n)
    parts = []
    start = 0
    while start < size:
        end = min(size, start + seg) - 1
        parts.append((start, end))
        start = end + 1
    return parts

def probe_range(url, opener, timeout=30):
    """Range 探测：支持且能拿到总大小返回 total，否则返回 None（回落单连接）"""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Range": "bytes=0-0"})
    try:
        with opener.open(req, timeout=timeout) as r:
            if r.status != 206:
                return None
            m = re.match(r"bytes\s+0-0/(\d+)", r.headers.get("Content-Range", ""))
            r.read()
            return int(m.group(1)) if m else None
    except Exception:
        return None

def _state_path(tmp):
    return tmp + ".state.json"

def _save_state(tmp, state):
    try:
        with open(_state_path(tmp), "w", encoding="utf-8") as f:
            json.dump(state, f)
    except Exception:
        pass

def _load_state(tmp, url, size, parts):
    """读续传状态；url/大小/分段计划对不上就作废重下"""
    try:
        st = json.load(open(_state_path(tmp), encoding="utf-8"))
        if st["url"] != url or st["size"] != size:
            return None
        if [tuple(p) for p in st["parts"]] != parts:
            return None
        done = [max(0, min(int(d), e - s + 1)) for d, (s, e) in zip(st["done"], parts)]
        if len(done) != len(parts):
            return None
        return done
    except Exception:
        return None

def download_parallel(url, path, progress_cb=None, conns=FILE_CONNS, opener=None):
    """16 连接分段并行下载到 path（经 path.part 中转，状态存 path.part.state.json）。
    服务器不支持 Range 时抛 RangeNotSupported，由调用方回落单连接。返回文件大小。"""
    opener = opener or _direct_opener()
    size = probe_range(url, opener)
    if not size:
        raise RangeNotSupported(url)
    parts = plan_segments(size, conns)
    tmp = path + ".part"
    done = _load_state(tmp, url, size, parts) if os.path.exists(tmp) else None
    if done is None:
        done = [0] * len(parts)
        with open(tmp, "wb") as f:
            f.truncate(size)  # 预分配，各段按偏移写入
    elif os.path.getsize(tmp) != size:
        with open(tmp, "r+b") as f:
            f.truncate(size)
    state = {"url": url, "size": size, "parts": parts, "done": done}
    lock = threading.Lock()
    last_save = [0.0]
    total_done = [sum(done)]

    def report():
        if progress_cb:
            progress_cb(total_done[0], size)

    def save(force=False):
        now = time.time()
        if force or now - last_save[0] >= 2:
            last_save[0] = now
            state["done"] = list(done)
            _save_state(tmp, state)

    def worker(i):
        start, end = parts[i]
        seg_len = end - start + 1
        for attempt in range(5):
            if done[i] >= seg_len:
                return
            cur = start + done[i]
            headers = {"User-Agent": UA, "Range": f"bytes={cur}-{end}"}
            req = urllib.request.Request(url, headers=headers)
            try:
                with opener.open(req, timeout=60) as r:
                    if r.status != 206:
                        raise RangeNotSupported(url)
                    m = re.match(r"bytes\s+(\d+)-(\d+)/(\d+)",
                                 r.headers.get("Content-Range", ""))
                    if not m or int(m.group(1)) != cur or int(m.group(3)) != size:
                        raise IOError("Content-Range 对不上")
                    with open(tmp, "r+b") as f:
                        f.seek(cur)
                        while done[i] < seg_len:
                            chunk = r.read(min(1024 * 256, seg_len - done[i]))
                            if not chunk:
                                break
                            f.write(chunk)
                            with lock:
                                done[i] += len(chunk)
                                total_done[0] += len(chunk)
                                save()
                            report()
                if done[i] >= seg_len:
                    with lock:
                        save(force=True)
                    return
                raise IOError("连接提前结束")
            except RangeNotSupported:
                raise
            except Exception:
                with lock:
                    save(force=True)
                if attempt == 4:
                    raise
                time.sleep(2 * (attempt + 1))

    report()
    try:
        with ThreadPoolExecutor(max_workers=len(parts)) as ex:
            list(ex.map(worker, range(len(parts))))
    except BaseException:
        with lock:
            save(force=True)
        raise
    if sum(done) != size or os.path.getsize(tmp) != size:
        with lock:
            save(force=True)
        raise IOError("下载不完整，.part 已保留可续传")
    os.replace(tmp, path)
    try:
        os.remove(_state_path(tmp))
    except Exception:
        pass
    return size

# ---------- 合并 TS 分卷（戏曲 -1/-2 两卷拼回一整部） ----------
def _natural_key(path):
    """文件名自然排序：-2 排在 -10 前面"""
    name = os.path.basename(path)
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", name)]

def merge_output_name(first_path):
    """输出名去掉分卷后缀：20261218-牧郎情怨-1.ts -> 20261218-牧郎情怨.ts"""
    stem, ext = os.path.splitext(os.path.basename(first_path))
    stem = re.sub(r"-\d+$", "", stem) or stem
    return stem + (ext or ".ts")

def merge_ts_files(paths, out_path, progress_cb=None):
    """按文件名排序把多个 .ts 二进制拼接成一卷，流式拷贝不占内存。
    经 out_path.merge.part 中转，成功才落正式名。返回总字节数。"""
    paths = sorted(paths, key=_natural_key)
    if len(paths) < 2:
        raise ValueError("至少选两个分卷文件")
    out_abs = os.path.abspath(out_path)
    if out_abs in [os.path.abspath(p) for p in paths]:
        raise ValueError("输出文件不能和分卷同名")
    total = sum(os.path.getsize(p) for p in paths)
    tmp = out_path + ".merge.part"
    done = 0
    try:
        with open(tmp, "wb") as out:
            for p in paths:
                with open(p, "rb") as f:
                    while True:
                        chunk = f.read(1024 * 1024)
                        if not chunk:
                            break
                        out.write(chunk)
                        done += len(chunk)
                        if progress_cb:
                            progress_cb(done, total)
        if done != total:
            raise IOError("合并大小对不上")
        os.replace(tmp, out_path)
    except BaseException:
        try:
            os.remove(tmp)
        except Exception:
            pass
        raise
    return total

class App:
    def __init__(self, root):
        self.root = root
        root.title("chen168 下载器（m3u8+文件，多任务+断点续传）")
        root.geometry("780x520")
        self.tasks = []  # (name, url)
        self.running = False

        top = ttk.Frame(root, padding=10); top.pack(fill="x")
        ttk.Label(top, text="下载地址：").pack(side="left")
        self.url_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.url_var).pack(side="left", fill="x", expand=True, padx=5)
        ttk.Button(top, text="添加", command=self.add_one).pack(side="left")
        ttk.Button(top, text="粘贴链接", command=self.paste_link).pack(side="left", padx=5)

        mid = ttk.Frame(root, padding=(10, 0)); mid.pack(fill="x")
        ttk.Button(mid, text="导入 txt 清单（剧名,地址）", command=self.import_txt).pack(side="left")
        ttk.Button(mid, text="清空列表", command=self.clear).pack(side="left", padx=5)
        ttk.Button(mid, text="打开下载文件夹", command=self.open_dir).pack(side="left")
        ttk.Button(mid, text="选择保存位置", command=self.choose_dir).pack(side="left", padx=5)
        self.merge_btn = ttk.Button(mid, text="合并TS分卷", command=self.merge_ts)
        self.merge_btn.pack(side="left")
        self.start_btn = ttk.Button(mid, text="▶ 开始下载", command=self.start)
        self.start_btn.pack(side="right")

        drop = ttk.Label(root, text="把链接拖到这里放开即可添加（或点“粘贴链接”）", padding=8, relief="groove")
        drop.pack(fill="x", padx=10, pady=(10,0))
        self.drop_label = drop
        try:
            from tkinterdnd2 import DND_TEXT, DND_FILES
            drop.drop_target_register(DND_TEXT, DND_FILES)
            drop.dnd_bind("<<Drop>>", lambda e: self.add_text(e.data))
            root.drop_target_register(DND_TEXT, DND_FILES)
            root.dnd_bind("<<Drop>>", lambda e: self.add_text(e.data))
        except Exception:
            pass
        self.listbox = tk.Listbox(root, font=("Consolas", 10))
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

        self.status = tk.StringVar(value=f"保存到：{OUT_DIR}")
        ttk.Label(root, textvariable=self.status, padding=(10, 0, 10, 10)).pack(fill="x")

    def log(self, msg):
        self.root.after(0, lambda: (self.listbox.insert("end", msg), self.listbox.see("end")))

    def add_one(self):
        url = self.url_var.get().strip()
        if not url:
            return
        name = safe_name(urllib.parse.urlparse(url).path.rsplit("/", 1)[-1].replace(".m3u8", ""))
        self.tasks.append((name, url))
        self.log(f"待下载：{name}  {url}")
        self.url_var.set("")

    def paste_link(self):
        try:
            self.add_text(self.root.clipboard_get())
        except Exception:
            messagebox.showinfo("提示", "剪贴板里没有链接")

    def add_text(self, text):
        urls = re.findall(r"https?://[^\s<>\"']+", str(text))
        for url in urls:
            name = safe_name(urllib.parse.unquote(urllib.parse.urlparse(url).path.rsplit("/",1)[-1].replace(".m3u8",""))) or "文件"
            self.tasks.append((name, url))
            self.log(f"待下载：{name}  {url}")
        if urls:
            self.status.set(f"已添加 {len(urls)} 条，队列共 {len(self.tasks)} 条，保存到：{OUT_DIR}")

    def import_txt(self):
        path = filedialog.askopenfilename(filetypes=[("文本清单", "*.txt"), ("所有文件", "*.*")])
        if not path:
            return
        n = 0
        for line in open(path, encoding="utf-8", errors="ignore"):
            line = line.strip()
            if not line or line.endswith("#genre#"):
                continue
            if "," in line and "http" in line:
                name, url = line.split(",", 1)
            elif line.startswith("http"):
                name, url = "视频", line
            else:
                continue
            self.tasks.append((safe_name(name), url.strip()))
            n += 1
        self.log(f"导入 {n} 条，队列共 {len(self.tasks)} 条")

    def clear(self):
        self.tasks.clear()
        self.listbox.delete(0, "end")

    def choose_dir(self):
        global OUT_DIR
        path = filedialog.askdirectory(initialdir=OUT_DIR, title="选择下载保存位置")
        if not path:
            return
        OUT_DIR = path
        cfg = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "m3u8下载器设置.txt")
        try:
            open(cfg, "w", encoding="utf-8").write(path)
        except Exception:
            pass
        self.status.set(f"保存到：{OUT_DIR}")
        self.log(f"保存位置已改为：{OUT_DIR}")

    def open_dir(self):
        os.makedirs(OUT_DIR, exist_ok=True)
        if sys.platform.startswith("win"):
            os.startfile(OUT_DIR)
        else:
            subprocess.Popen(["xdg-open", OUT_DIR])

    def merge_ts(self):
        paths = filedialog.askopenfilenames(
            title="多选要合并的 TS 分卷（-1、-2…，按住 Ctrl 多选）",
            initialdir=OUT_DIR if os.path.isdir(OUT_DIR) else None,
            filetypes=[("TS 分卷", "*.ts"), ("所有文件", "*.*")])
        if not paths:
            return
        if len(paths) < 2:
            messagebox.showinfo("提示", "至少选两个分卷文件（按住 Ctrl 多选）")
            return
        paths = sorted(paths, key=_natural_key)
        out_name = merge_output_name(paths[0])
        out_path = os.path.join(os.path.dirname(paths[0]), out_name)
        if os.path.abspath(out_path) in [os.path.abspath(p) for p in paths]:
            messagebox.showinfo("提示", "输出文件会和分卷同名，先把分卷改名再合并")
            return
        if os.path.exists(out_path) and not messagebox.askyesno(
                "提示", f"{out_name} 已存在，覆盖吗？"):
            return
        self.merge_btn.config(state="disabled")
        self.log("合并分卷：" + " + ".join(os.path.basename(p) for p in paths)
                 + f" -> {out_name}")
        threading.Thread(target=self._merge_worker, args=(paths, out_path),
                         daemon=True).start()

    def _merge_worker(self, paths, out_path):
        out_name = os.path.basename(out_path)
        def progress(done_b, total_b):
            self.root.after(0, lambda d=done_b, t=total_b: self.status.set(
                f"合并 {out_name}：{d/1048576:.0f}/{t/1048576:.0f} MB（{d*100//max(t,1)}%）"))
        try:
            size = merge_ts_files(paths, out_path, progress_cb=progress)
            self.log(f"✓ 合并完成：{out_name}（{size/1048576:.1f} MB，{len(paths)} 卷拼一整部）")
            self.root.after(0, lambda: (
                self.status.set(f"合并完成：{out_path}"),
                messagebox.showinfo("合并完成",
                    f"{out_name}（{size/1048576:.1f} MB）\n已保存到：{os.path.dirname(out_path)}")))
        except Exception as e:
            self.log(f"✗ 合并失败：{e}")
            self.root.after(0, lambda e=e: messagebox.showinfo("合并失败", str(e)))
        finally:
            self.root.after(0, lambda: self.merge_btn.config(state="normal"))

    def start(self):
        if self.running or not self.tasks:
            if not self.tasks:
                messagebox.showinfo("提示", "先添加地址或导入清单")
            return
        self.running = True
        self.start_btn.config(state="disabled")
        threading.Thread(target=self.worker, daemon=True).start()

    def worker(self):
        os.makedirs(OUT_DIR, exist_ok=True)
        tasks, self.tasks = self.tasks, []
        def run(t):
            name, url = t
            try:
                if ".m3u8" in urllib.parse.urlparse(url).path.lower():
                    self.download(name, url)
                else:
                    self.download_file(name, url)
            except Exception as e:
                self.log(f"✗ {name} 失败：{e}（.part 已保留，再下可断点续传）")
        with ThreadPoolExecutor(max_workers=3) as ex:
            list(ex.map(run, tasks))
        self.log("全部完成")
        self.running = False
        self.root.after(0, lambda: self.start_btn.config(state="normal"))

    def download_file(self, name, url):
        # 清单标签带剧名（如 20261219-深宫连环案-1），优先用标签命名本地文件；
        # Release资产名是纯ASCII（20261219-opera-1.ts），直接用会丢剧名。
        url_name = safe_name(urllib.parse.unquote(urllib.parse.urlparse(url).path.rsplit("/",1)[-1]))
        ext = os.path.splitext(url_name)[1] or ".ts"
        label = safe_name(name) if name and name != url else ""
        if label and not label.lower().endswith(ext.lower()):
            label += ext
        fname = label or url_name or name
        if "." not in fname:
            fname = name
        path = os.path.join(OUT_DIR, fname)
        if os.path.exists(path):
            self.log(f"跳过（已存在）：{fname}"); return
        tmp = path + ".part"
        # 旧版单连接留下的 .part（无状态文件）走单连接续传，不丢已下部分
        if os.path.exists(tmp) and not os.path.exists(_state_path(tmp)) \
                and os.path.getsize(tmp) > 0:
            size = self._download_file_single(fname, url, path)
            self.log(f"✓ {fname} 完成（{size/1048576:.1f} MB）")
            return
        def progress(done_b, total_b):
            self.root.after(0, lambda n=fname, d=done_b, t=total_b: self.status.set(
                f"{n}：{d/1048576:.1f}/{t/1048576:.1f} MB（{d*100//max(t,1)}%）"))
        try:
            size = download_parallel(url, path, progress_cb=progress)
            self.log(f"✓ {fname} 完成（{size/1048576:.1f} MB，{FILE_CONNS}连接并行）")
        except RangeNotSupported:
            self.log(f"{fname} 服务器不支持分段，回落单连接下载")
            size = self._download_file_single(fname, url, path)
            self.log(f"✓ {fname} 完成（{size/1048576:.1f} MB）")

    def _download_file_single(self, fname, url, path):
        """单连接下载（不走代理直连），保留 .part 断点续传。返回文件大小。"""
        opener = _direct_opener()
        tmp = path + ".part"
        pos = os.path.getsize(tmp) if os.path.exists(tmp) else 0
        for attempt in range(5):
            try:
                headers = {"User-Agent": UA}
                if pos: headers["Range"] = f"bytes={pos}-"
                req = urllib.request.Request(url, headers=headers)
                with opener.open(req, timeout=60) as r:
                    if pos and r.status != 206:
                        pos = 0  # 服务器不支持续传，从头下
                    mode = "ab" if pos else "wb"
                    with open(tmp, mode) as f:
                        while True:
                            chunk = r.read(1024*256)
                            if not chunk: break
                            f.write(chunk); pos += len(chunk)
                            self.root.after(0, lambda n=fname,p=pos: self.status.set(f"{n}：{p/1048576:.1f} MB"))
                break
            except Exception:
                if attempt == 4: raise
                pos = os.path.getsize(tmp) if os.path.exists(tmp) else 0
        os.replace(tmp, path)
        return pos

    def download(self, name, url):
        self.log(f"解析 {name} …")
        segs = parse_m3u8(url)
        if not segs:
            raise RuntimeError("没解析到分片")
        ts_path = os.path.join(OUT_DIR, name + ".ts")
        if os.path.exists(ts_path) or os.path.exists(os.path.join(OUT_DIR, name + ".mp4")):
            self.log(f"跳过（已存在）：{name}")
            return
        tmp = ts_path + ".part"
        def get(seg):
            for attempt in range(3):
                try:
                    return fetch(seg, timeout=60)
                except Exception:
                    if attempt == 2:
                        raise
        done = 0
        with open(tmp, "wb") as f, ThreadPoolExecutor(max_workers=16) as ex:
            for data in ex.map(get, segs):
                f.write(data)
                done += 1
                if done % 20 == 0 or done == len(segs):
                    self.root.after(0, lambda d=done, t=len(segs), n=name:
                        self.status.set(f"{n}：{d}/{t} 分片"))
        os.replace(tmp, ts_path)
        ffmpeg = shutil.which("ffmpeg")
        if ffmpeg:
            mp4 = os.path.join(OUT_DIR, name + ".mp4")
            r = subprocess.run([ffmpeg, "-y", "-i", ts_path, "-c", "copy", mp4],
                               capture_output=True)
            if r.returncode == 0 and os.path.exists(mp4):
                os.remove(ts_path)
                self.log(f"✓ {name}.mp4 完成（{len(segs)} 分片）")
                return
        self.log(f"✓ {name}.ts 完成（{len(segs)} 分片）")

if __name__ == "__main__":
    try:
        from tkinterdnd2 import TkinterDnD
        root = TkinterDnD.Tk()
    except Exception:
        root = tk.Tk()
    App(root)
    root.mainloop()
