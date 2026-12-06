#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# fetch_migu_all.py — v7.14（2026-12-06）
# 改动相对 v7.8（fetch_migu_all.py）只有两处，其余逻辑、输出格式一字不动：
# ① 并发：30 台 resolve+verify 改 ThreadPoolExecutor（8 worker），
#    正常跑 105 秒 → 约 20–30 秒；中继变慢时也不再 30 台串行烧超时。
# ② 全局时限 240 秒：超时后不再启动新任务，等在跑的任务收尾（每任务
#    本身最多 55 秒：resolve 3 跳×15 秒 + verify 10 秒），
#    全程最长约 295 秒；写文件规则不变（某组 ok>0 才覆盖，全部失败不覆盖）。
# 另见 merge-iptv-v7.14.yml：咪咕步加了 timeout-minutes: 6 兜底，
# 超时会被 GitHub 杀掉，|| echo 让后面的预取+合并照常跑，
# 凤凰/电影不再被咪咕一步拖死（2026-12-06 run 47624496462 教训：
#  step 5 串行烧超时跑了 717 秒，基线才 68 秒，凤凰签名在 stall 里过期）。
# v7.7 说明（2026-12-06）：这个脚本是咪咕签名的唯一来源。Worker 不再直连
# aptv 中继（Cloudflare 出口 IP 被中继回 403，2026-12-06 线上实测，咪咕
# 31 台全 502），改由 GitHub Actions 每 30 分钟跑本脚本刷新三个 txt 文件，
# Worker 只读 GitHub 文件。脚本本身在 Actions 机器上跑，中继能连上（和本机
# 一样），所以脚本里的中继调用不受影响，不用改。
# 签名约 3 小时过期，Actions 每 30 分钟刷一次，Worker 文件缓存 5 分钟，
# 签名剩 < 30 分钟时 Worker 会强制重拉 GitHub，所以连续看 3 小时以上也不会断。
"""
咪咕全量签名地址解析：走 aptv 中继 live.php，拿新鲜咪咕签名地址。
- 中继只认 UA='AptvPlayer-UA'（错了就 404），返回 302，Location 是签名地址。
- 中文 id 必须 URL 编码，否则 ascii 报错；跟最多 3 次跳转（有的台要跟两次，
  如 CCTV2、北京/安徽那种先跳到 xx.php 再跳到最终地址）。
- 咪咕签名约 3 小时过期（2026-12-06 实测：生成后 172 分钟还活、203 分钟
  已死，回 660）；GitHub Actions 每 30 分钟跑一次，地址最多 30 分钟旧，够用。
- 输出 3 个文件（TXT 格式：频道名,URL，每行一个），供 Worker / merge_iptv.py 用：
    cctv-migu.txt    央视 17 台（CCTV1-15、5+、17；没有 CCTV16）
    migu-weishi.txt  卫视 13 台（湖南、浙江、江苏、东方、广东、湖北、重庆、
                     天津、陕西、西藏、贵州、深圳、江西）
    migu-yingshi.txt 影视 1 台（CHC影迷电影）
- 2026-12-06 系统探中继（107 个候选 id + 第二轮 40 个变体 id）只活了这 31 台：
  山东/河南/四川等 14 台 Location 回 "1"，宁夏/云南/厦门/兵团 4 台 Location
  为空，新疆第二跳 Location 为空，北京卫视第二跳 brtn.php 404，安徽卫视
  中继给了地址但 live1.ahtv.cn 连不上（未验证），影视类 60 个候选名只活了
  CHC影迷电影 1 个，拼音/英文 id（HunanTV、ZJTV 等 31 个）全灭。
  中继以后修好了某台，把 id 加进下面对应表里就行，不用改逻辑。
- 单台失败跳过那台，不影响其他台；某组全部失败则不覆盖该组旧文件
  （旧地址过期前仍可用），全部失败退出 1。
- 拿到最终地址后会顺手 GET 一下主清单验活（10 秒超时，看有没有 #EXTM3U）：
  主清单都拉不到的地址不写进文件（比如上游当时连不上）。
用法：python3 fetch_migu_all.py [输出目录，默认当前目录]
"""
import os
import sys
import time
import urllib.request
import urllib.error
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

RELAY = "http://101.35.240.114:88/live.php?id="
UA = "AptvPlayer-UA"
TIMEOUT = 15
VERIFY_TIMEOUT = 10
# v7.14：并发与全局时限
MAX_WORKERS = 8
DEADLINE_SEC = 240  # 超时后不再启动新任务；在跑的任务自行收尾（单任务最多约 55 秒）

CCTV_CHANNELS = [
    ("CCTV1", "CCTV1"), ("CCTV2", "CCTV2"), ("CCTV3", "CCTV3"),
    # CCTV5+ 在中继里的 id 是 CCTV5p；CCTV5plus 回 302 但 Location 为空
    ("CCTV4", "CCTV4"), ("CCTV5", "CCTV5"), ("CCTV5+", "CCTV5p"),
    ("CCTV6", "CCTV6"), ("CCTV7", "CCTV7"), ("CCTV8", "CCTV8"),
    ("CCTV9", "CCTV9"), ("CCTV10", "CCTV10"), ("CCTV11", "CCTV11"),
    ("CCTV12", "CCTV12"), ("CCTV13", "CCTV13"), ("CCTV14", "CCTV14"),
    ("CCTV15", "CCTV15"), ("CCTV17", "CCTV17"),
]

# 卫视 13 台：中继 id 是中文全名。最终上游不止 miguvideo 一家
# （湖南走芒果 mgtv、浙江走浙视 CDN、西藏走 vtibet、贵州走 gzstv、
# 重庆/天津/深圳走 38.75.136.137:98 直连），解析时通用处理，不要只认 miguvideo。
WEISHI_CHANNELS = [
    ("湖南卫视", "湖南卫视"), ("浙江卫视", "浙江卫视"),
    ("江苏卫视", "江苏卫视"), ("东方卫视", "东方卫视"),
    ("广东卫视", "广东卫视"), ("湖北卫视", "湖北卫视"),
    ("重庆卫视", "重庆卫视"), ("天津卫视", "天津卫视"),
    ("陕西卫视", "陕西卫视"), ("西藏卫视", "西藏卫视"),
    ("贵州卫视", "贵州卫视"), ("深圳卫视", "深圳卫视"),
    ("江西卫视", "江西卫视"),
]

# 影视：2026-12-06 探了 60 个候选名，只活了这 1 台。
YINGSHI_CHANNELS = [
    ("CHC影迷电影", "CHC影迷电影"),
]

GROUPS = [
    ("央视-咪咕", "cctv-migu.txt", CCTV_CHANNELS),
    ("咪咕-卫视", "migu-weishi.txt", WEISHI_CHANNELS),
    ("咪咕-影视", "migu-yingshi.txt", YINGSHI_CHANNELS),
]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def resolve(cid):
    """跟最多 3 次跳转，拿最终签名地址；失败返回 None。
    （CCTV2 要跟两次：live.php -> cctv2.php -> 央视 CDN 签名地址。）"""
    url = RELAY + urllib.parse.quote(cid, safe='')
    opener = urllib.request.build_opener(NoRedirect)
    for hop in range(3):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            resp = opener.open(req, timeout=TIMEOUT)
            # 200 且没跳转：中继直接返回了内容而不是地址，拿不到，跳过
            print(f"  {cid}: 第 {hop+1} 跳返回 {resp.status} 且无 Location，跳过")
            return None
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                loc = e.headers.get("Location")
                if not loc or not loc.startswith("http"):
                    print(f"  {cid}: 第 {hop+1} 跳 {e.code} 但无有效 Location"
                          f"（{loc!r}），跳过")
                    return None
                # 最终地址是 m3u8（咪咕/央视 CDN/芒果/浙视等）就停；还是中继 php 就继续跟
                if loc.endswith(".m3u8") or "m3u8" in loc:
                    return loc
                url = loc
                continue
            print(f"  {cid}: HTTP {e.code}，跳过")
            return None
        except Exception as e:
            print(f"  {cid}: {e}，跳过")
            return None
    print(f"  {cid}: 跳转超过 3 次，跳过")
    return None


def verify(url):
    """GET 一下最终地址（跟跳转），主清单里有 #EXTM3U 才算活。"""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=VERIFY_TIMEOUT) as resp:
            head = resp.read(4096).decode("utf-8", "replace")
        return "#EXTM3U" in head
    except Exception as e:
        print(f"    验活失败（{e}），跳过")
        return False


def _one(name, cid, t0):
    """单台任务：resolve + verify，返回 (name, url or None)。
    超过全局时限才启动的任务直接跳过（不烧超时），由 main 的 deadline 判断。"""
    if time.monotonic() - t0 > DEADLINE_SEC:
        print(f"  {name}：超全局时限 {DEADLINE_SEC}s，跳过")
        return (name, None)
    t1 = time.monotonic()
    u = resolve(cid)
    if not u:
        return (name, None)
    if not verify(u):
        print(f"  {name}：地址拿到了但主清单拉不到，跳过")
        return (name, None)
    print(f"  {name}：OK（{time.monotonic() - t1:.1f}s）")
    return (name, u)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    t0 = time.monotonic()
    # 扁平任务表（保留组归属与原顺序，输出时按原顺序写回）
    tasks = []
    for gi, (gname, fname, channels) in enumerate(GROUPS):
        for name, cid in channels:
            tasks.append((gi, name, cid))
    results = {}
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(_one, name, cid, t0): (gi, name)
                for gi, name, cid in tasks}
        for fut in as_completed(futs):
            gi, name = futs[fut]
            try:
                n, u = fut.result()
                if u:
                    results[(gi, n)] = u
            except Exception as e:
                print(f"  {name}：任务异常（{e}），跳过")
    total_ok = 0
    total = len(tasks)
    for gi, (gname, fname, channels) in enumerate(GROUPS):
        lines = []
        ok = 0
        for name, cid in channels:
            u = results.get((gi, name))
            if u:
                lines.append(f"{name},{u}")
                ok += 1
        print(f"{gname}：{ok}/{len(channels)} 台拿到签名地址")
        total_ok += ok
        if ok == 0:
            print(f"  {gname} 全部失败，不覆盖旧 {fname}")
            continue
        path = os.path.join(outdir, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print(f"  已写 {path}（{ok} 台）")
    print(f"咪咕全量：{total_ok}/{total} 台，用时 {time.monotonic() - t0:.1f} 秒")
    return 0 if total_ok > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
