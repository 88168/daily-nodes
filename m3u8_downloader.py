# -*- coding: utf-8 -*-
"""
chen168 m3u8 下载器
- 粘贴 m3u8 地址下载，自动合并分片
- 支持批量：导入 txt 清单（每行 剧名,地址 或纯地址）
- 只用 Python 自带库，不用装任何东西
- 电脑装了 ffmpeg 的话自动转 mp4，没装就出 .ts（播放器都能播）
运行：双击 启动.bat，或 python m3u8下载器.py
"""
import os, re, sys, threading, urllib.request, urllib.parse, subprocess, shutil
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

class App:
    def __init__(self, root):
        self.root = root
        root.title("chen168 下载器（m3u8+文件，多任务+断点续传）")
        root.geometry("720x520")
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
        fname = safe_name(urllib.parse.unquote(urllib.parse.urlparse(url).path.rsplit("/",1)[-1])) or name
        if "." not in fname:
            fname = name
        path = os.path.join(OUT_DIR, fname)
        if os.path.exists(path):
            self.log(f"跳过（已存在）：{fname}"); return
        tmp = path + ".part"
        pos = os.path.getsize(tmp) if os.path.exists(tmp) else 0
        for attempt in range(5):
            try:
                headers = {"User-Agent": UA}
                if pos: headers["Range"] = f"bytes={pos}-"
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=60) as r:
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
        self.log(f"✓ {fname} 完成（{pos/1048576:.1f} MB）")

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
