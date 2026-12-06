#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# v7.8 说明（2026-12-06）：电影轮播 10 台的签名预取脚本。
# 背景：这 10 台的上游入口（107.150.60.122 / 63.141.230.178:82 /
# 38.64.72.148 等 zbdq/gslb 中继）从 Cloudflare Worker 去问直接回 403，
# v7.7 线上 10 台全 502；但从本机/Actions 机器去问是 302 通的。
# 所以和咪咕一样改走 Actions 预取：本脚本每 30 分钟跑一次，跟跳转拿
# 最终签名地址，写进 movie-prefetch.txt，Worker 不再碰入口，只按
# 预取文件给播放器发 302（见 Worker v7.8）。
# 为什么是 302 而不是 Worker 自己去拉变体清单（2026-12-06 实测决定）：
# - 最终地址本身就是媒体清单（没有 #EXT-X-STREAM-INF 变体层），分片是
#   相对地址 <id>/segment_N.ts；播放器跟 302 过去直接从上游拿清单、
#   分片按最终地址解析，全程不经过 Worker，签名的事一次解决。
# - 最终地址的 host 和入口 host 是同一家中继网络（107.150.42.114:82、
#   107.150.60.122:88、199.168.97.90:88、69.197.135.170:82、
#   173.208.187.18:82），Cloudflare 能不能拉到无法在本地证实，按“不能”
#   算才稳妥——302 让播放器自己的 IP 去拉，不赌 Cloudflare 出口。
# - 没有严格的 IP 绑定：2026-12-06 实测，把 03:36 取到的最终地址拿到
#   另一个出口（allorigins 代理）去拉，lbzxc/lbcl 都 200 且分片序号
#   在涨——Actions 预取的地址拿到电视上播是通的。u= 参数只是记录
#   签发时的客户端 IP，不强制校验。
# 签名有效期（2026-12-06 实测）：最终地址里的 jsbt=/t= 是生成时间
# （epoch 秒，取到的那一刻约等于当时时间），不是到期时间；到期时长
# 正在量（03:36 取的 10 条在 +15 分钟时全活，见 v7.8-说明.md）。
# 刷新节奏：Actions 每 30 分钟 + Worker 文件缓存 5 分钟，地址最旧
# 35 分钟；播放器每 ~10 秒回来要一次列表，每次 Worker 都按当前文件
# 重新发 302，所以只要有效期 > 35 分钟就不会断（若实测有效期更短，
# 见说明里的对策）。
# TVBS亚洲特殊：入口本身就是媒体清单（38.64.72.148/hls/modn/list/4005/
# chunklist0.m3u8，无跳转、无签名，分片 chunk*.ts），预取存的就是入口
# 地址，Worker 同样 302 过去，播放器直连。
# 单台失败只跳过该台、保留文件里的旧行（旧签名没过期就能播）；全部
# 失败且没有可用旧行才退出 1（yml 里本步带 || echo 兜底，不会拖垮合并）。
# v7.11（2026-12-06）：测速重试。周星驰最终地址分片速度只有 0.21–0.52 MB/s，
# 同网其它台 2.2–3.1 MB/s——最终地址 host 会轮换（105/byt/mkt，
# 204.12.234.154/107.150.35.234），慢 host 的地址写进预取文件，香色播起来
# 就卡/播不了。改动：解析出最终地址后下第一个分片测速，同一入口最多试 3 次
# 保留最快，>= 1 MB/s 立刻接受。测速从 Actions 机器量，只是快慢的代理指标。
# 用法：python3 fetch_movie_all.py [输出目录，默认当前目录]
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

UA = {"User-Agent": "Mozilla/5.0"}
TIMEOUT = 15
VERIFY_TIMEOUT = 10

# stable-id、显示名、入口（按 Worker v7.7 STABLE_CHANNELS 里的顺序；CHC
# 家庭/动作有多镜像，逐个试，第一个通的为准）
MOVIE_CHANNELS = [
    ("movie-lbcl", "成龙", ["http://63.141.230.178:82/gslb/zbdq5.m3u8?id=lbcl"]),
    ("movie-lbzrf", "周润发", ["http://107.150.60.122/live/lbzrf.m3u8"]),
    ("movie-lbzxc", "周星驰", ["http://107.150.60.122/live/lbzxc.m3u8"]),
    ("movie-lblzy", "林正英", ["http://107.150.60.122/live/lblzy.m3u8"]),
    ("movie-lbsswx", "邵氏1", ["http://63.141.230.178:82/gslb/zbdq5.m3u8?id=lbsswx"]),
    ("movie-lbssdz", "邵氏2", ["http://63.141.230.178:82/gslb/zbdq5.m3u8?id=lbssdz"]),
    ("movie-lbssxj", "邵氏3", ["http://63.141.230.178:82/gslb/zbdq5.m3u8?id=lbssxj"]),
    ("movie-tvbsya", "TVBS亚洲", ["http://38.64.72.148/hls/modn/list/4005/chunklist0.m3u8"]),
    ("movie-chcjt", "CHC家庭影院", [
        "http://192.151.150.154/live/chcjt.m3u8",
        "http://38.75.136.137:98/gslb/dsdqpub/chcjt.m3u8?auth=testpub",
        "http://198.204.228.26/live/chcjt.m3u8",
        "http://107.150.60.122/live/chcjt.m3u8"]),
    ("movie-chcdz", "CHC动作电影", [
        "http://198.204.228.26/live/chcdz.m3u8",
        "http://107.150.60.122/live/chcdz.m3u8"]),
]
ALL_IDS = [c[0] for c in MOVIE_CHANNELS]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def resolve_entry(entry):
    """跟最多 5 次跳转拿最终地址；200 且是清单的直接当最终地址。
    返回 (最终地址, 清单头 4096 字节文本)，失败返回 (None, None)。
    v7.11：调用方拿 body 找第一个分片测速。"""
    url = entry
    opener = urllib.request.build_opener(NoRedirect)
    for hop in range(5):
        req = urllib.request.Request(url, headers=UA)
        try:
            resp = opener.open(req, timeout=TIMEOUT)
            body = resp.read(4096).decode("utf-8", "replace")
            if "#EXTM3U" not in body:
                return None, None
            return url, body
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                loc = e.headers.get("Location")
                if not loc or not loc.startswith("http"):
                    return None, None
                url = urllib.parse.urljoin(url, loc)
                continue
            return None, None
        except Exception:
            return None, None
    return None, None


def measure_segment_speed(final_url, playlist_body):
    """下最终清单里的第一个分片测速（最多读 2MB、10 秒上限），返回 B/s；
    失败返回 0。分片地址是相对地址，按最终地址解析（不带 query 也能拉，
    2026-12-06 已验证有 query/无 query 都是 200）。"""
    seg = None
    for raw in (playlist_body or "").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            seg = line
            break
    if not seg:
        return 0
    seg_url = urllib.parse.urljoin(final_url, seg)
    t0 = time.time()
    try:
        req = urllib.request.Request(seg_url, headers=UA)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read(2 * 1024 * 1024)
        dt = time.time() - t0
        if dt <= 0:
            return 0
        return len(data) / dt
    except Exception:
        return 0


def verify_final(url):
    """GET 一下最终地址，有 #EXTM3U 且有分片行才算活。"""
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=VERIFY_TIMEOUT) as resp:
            body = resp.read(8192).decode("utf-8", "replace")
        if "#EXTM3U" not in body:
            return False
        lines = [l.strip() for l in body.splitlines() if l.strip() and not l.startswith("#")]
        return len(lines) > 0
    except Exception as e:
        print("    验活失败（%s）" % e, flush=True)
        return False


def gen_epoch(url):
    """jsbt=/t= 是生成时间（epoch 秒）；没有就用现在。"""
    import re
    m = re.search(r"[?&](?:jsbt|t)=(\d{10})", url or "")
    return int(m.group(1)) if m else int(time.time())


def resolve_channel(name, entries):
    """v7.11：逐个镜像试，每个镜像最多解析 3 次，保留测速最快的一条；
    速度 >= 1 MB/s 立刻接受。镜像本身不通（解析失败）换下一个镜像。
    全失败返回 None（调用方保留旧行）。"""
    best = None  # (final_url, speed_Bps)
    for entry in entries:
        for attempt in range(3):
            final, body = resolve_entry(entry)
            if not final:
                break  # 入口本身不通，换镜像
            if not verify_final(final):
                break  # 最终地址验活失败，换镜像
            speed = measure_segment_speed(final, body)
            print("    [测速] %s %s %.0f KB/s（第 %d 次）"
                  % (name, final[:72], speed / 1024, attempt + 1), flush=True)
            if best is None or speed > best[1]:
                best = (final, speed)
            if speed >= 1_000_000:
                return best[0]
            time.sleep(1)
        if best is not None:
            break  # 第一个通的镜像为准（原逻辑），只在它内部比速度
    if best is not None:
        print("    [测速] %s 取最快 %.0f KB/s" % (name, best[1] / 1024), flush=True)
        return best[0]
    return None


def read_old(path):
    """读旧文件，返回 {stable-id: (url, gen)}；gen 超过 1 小时的旧行不要。"""
    old = {}
    if not os.path.exists(path):
        return old
    now = int(time.time())
    try:
        for raw in open(path, encoding="utf-8"):
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split(",", 2)
            if len(parts) != 3:
                continue
            sid, url, gen = parts[0].strip(), parts[1].strip(), parts[2].strip()
            if sid not in ALL_IDS or not url.startswith("http"):
                continue
            try:
                gen = int(gen)
            except ValueError:
                continue
            if now - gen < 3600:
                old[sid] = (url, gen)
    except Exception as e:
        print("  读旧文件失败（%s），当没有旧文件" % e, flush=True)
    return old


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    now = int(time.time())
    fresh = {}
    for sid, name, entries in MOVIE_CHANNELS:
        final = resolve_channel(name, entries)
        if not final:
            print("  [警告] %s：入口全失败，跳过" % name, flush=True)
            continue
        print("  [OK] %s %s" % (name, final), flush=True)
        fresh[sid] = (final, gen_epoch(final))
    path = os.path.join(outdir, "movie-prefetch.txt")
    old = read_old(path)
    merged = dict(old)
    merged.update(fresh)
    ok = len(fresh)
    kept = len([k for k in merged if k not in fresh])
    print("电影预取：新取 %d/10 台，保留旧行 %d 台，共 %d 台" % (ok, kept, len(merged)), flush=True)
    if not merged:
        print("[失败] 10 台全失败且没有可用旧行，不写文件", flush=True)
        return 1
    lines = [
        "# movie-prefetch.txt — v7.8 Actions 预取（UTC %s），格式：stable-id,最终签名地址,生成epoch（秒）"
        % datetime.fromtimestamp(now, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "# Worker 按本文件给播放器发 302（不自己拉变体）；TVBS亚洲那行无签名，存的是入口地址本身",
    ]
    for sid in ALL_IDS:
        if sid in merged:
            url, gen = merged[sid]
            lines.append("%s,%s,%d" % (sid, url, gen))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("已写 %s（%d 台）" % (path, len(merged)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
