#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# fetch_migu_all.py — v7.16（2026-12-06）
# 改动相对 v7.14（fetch_migu_all-v7.14.py）只有一处，其余逻辑、并发与
# 240 秒时限一字不动：
# ③ 单台探失败保留上次好地址（防中继抽风直接掉台，2026-12-06 广东教训：
#    15:59 那次跑慢的 Merge（run 47624496462，咪咕步 717 秒）里广东探失败
#    被跳过，migu-weishi.txt 从 13 台掉到 12 台，之后几次运行都没捡回来，
#    /live/migu-guangdong.m3u8 直接 502。中继当时给广东的就是个死地址
#    （跟过去验回 660），但 14:56 的旧地址到 16:42 才 1 小时 46 分，签名
#    寿命约 3 小时，本来还能播。规则见下面 RETAIN_MAX_AGE_SEC 与 docstring。
#    文件头加两行：# generated=<epoch>（本次写文件时间）与 # retained:
#    台名=epoch,...（被保留条目最初生成时间，跨轮保留时不重置、不刷年轻，
#    到 2.5 小时就丢弃）。# 开头的行 Worker（fetchMiguGroups）与
#    merge_iptv.py 解析时都跳过（2026-12-06 核过），加头不影响两边读文件。
#    另：保留只能保住“旧文件里已有”的台——广东掉出文件时旧文件里已没有它，
#    光靠保留捡不回来。所以再加 DIRECT_FALLBACK（见下面）：中继给死地址、
#    但有不过期直连入口的台，探失败且无旧地址可保留时写直连入口兜底，
#    保证列表里不断台；中继哪天修好了，新探到的地址自动盖掉兜底。
# v7.14 改动（2026-12-06）：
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
- 输出 3 个文件（TXT 格式：频道名,URL，每行一个；文件头两行是注释），供
  Worker / merge_iptv.py 用：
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
- 单台探失败（resolve/verify 任一失败）：先看旧文件里该台有没有地址，
  有且旧地址年龄 < 2.5 小时就保留（沿用旧地址，日志里大声写出来）；
  旧地址 ≥ 2.5 小时、或旧文件没有 # generated 头（v7.16 之前的旧文件，
  年龄未知）就不保留，宁可掉台也不给过期地址。再不行看 DIRECT_FALLBACK：
  有不过期直连入口的台（如广东卫视）就写直连入口兜底，保证列表不断台；
  中继修好后新探到的地址自动盖掉兜底。某组新地址+保留+兜底全是 0
  才不覆盖该组旧文件；全部失败退出 1。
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
# v7.16：单台保留旧地址的年龄上限。签名寿命约 3 小时，留 30 分钟余量，
# 与 Worker“签名剩 < 30 分钟强制重拉 GitHub”的口径一致。
RETAIN_MAX_AGE_SEC = 9000  # 2.5 小时

# v7.16：直连兜底（中继给死地址、但有不过期直连入口的台）。
# 广东卫视：中继 live.php 给的 gdws 签名地址跟过去验回 660（已死），
# 但直连入口 http://173.208.212.130:8181/720p/gdws.m3u8 每次 GET 重新签，
# 不过期（湖南/浙江同款，2026-12-06 抓帧验过：广东卫视台标，H.264 + AAC）。
# 只有本轮探失败、且旧文件里也没有可保留地址时才用兜底；中继修好后，
# 新探到的地址自动盖掉兜底。Worker 侧 WEISHI_H264_DIRECT 也有同一入口，
# 两边一致，列表里写的是稳定 Worker 地址，不受影响。
DIRECT_FALLBACK = {
    "广东卫视": "http://173.208.212.130:8181/720p/gdws.m3u8",
}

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


def _parse_old_file(path):
    """读旧 txt：返回 (file_gen_epoch 或 None, retained{台名: epoch}, rows{台名: url})。
    file_gen 取自文件头 '# generated=<epoch>'；v7.16 之前的旧文件没有这行，
    file_gen 为 None。retained 取自 '# retained: 台名=epoch,...'，
    是各保留条目最初生成的时间（跨轮保留时不重置）。"""
    file_gen = None
    retained = {}
    rows = {}
    try:
        with open(path, encoding="utf-8") as f:
            for raw in f:
                s = raw.strip()
                if not s:
                    continue
                if s.startswith("# generated="):
                    try:
                        file_gen = int(s.split("=", 1)[1].strip())
                    except ValueError:
                        pass
                    continue
                if s.startswith("# retained:"):
                    for part in s[len("# retained:"):].split(","):
                        part = part.strip()
                        if "=" in part:
                            k, v = part.split("=", 1)
                            try:
                                retained[k.strip()] = int(v.strip())
                            except ValueError:
                                pass
                    continue
                if s.startswith("#"):
                    continue
                if "," not in s:
                    continue
                name, url = s.split(",", 1)
                name = name.strip()
                url = url.strip()
                if name and url.startswith("http"):
                    rows[name] = url
    except FileNotFoundError:
        return None, {}, {}
    return file_gen, retained, rows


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
    now_epoch = int(time.time())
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
    total_fresh = 0
    total_kept = 0
    total = len(tasks)
    for gi, (gname, fname, channels) in enumerate(GROUPS):
        lines = []
        ok = 0
        kept = []  # (name, url, orig_epoch)：本轮保留的旧地址
        fb = []    # 本轮用直连兜底的台名
        path = os.path.join(outdir, fname)
        old_gen, old_retained, old_rows = _parse_old_file(path)
        for name, cid in channels:
            u = results.get((gi, name))
            if u:
                lines.append(f"{name},{u}")
                ok += 1
                continue
            # v7.16：本轮探失败，试保留旧文件里该台的地址
            kept_this = False
            if name in old_rows:
                if old_gen is None:
                    print(f"  ⚠ {name}：本轮探失败，旧文件无 # generated 头，"
                          f"无法判断旧地址年龄，不保留")
                else:
                    orig = old_retained.get(name, old_gen)
                    age = now_epoch - orig
                    if age > RETAIN_MAX_AGE_SEC:
                        print(f"  ⚠ {name}：本轮探失败，旧地址已 {age / 3600:.1f} 小时，"
                              f"超 {RETAIN_MAX_AGE_SEC / 3600} 小时上限，丢弃")
                    else:
                        print(f"  ⚠ {name}：本轮探失败，保留旧地址"
                              f"（旧地址 {age / 60:.0f} 分钟前生成）")
                        lines.append(f"{name},{old_rows[name]}")
                        kept.append((name, old_rows[name], orig))
                        kept_this = True
            # v7.16：保留也不成（旧文件里没这台，或旧地址太旧/无时间戳），
            # 看有没有直连兜底（不过期入口）；有就写兜底，保证列表不断台
            if not kept_this and name in DIRECT_FALLBACK:
                print(f"  ⚠ {name}：本轮探失败且无旧地址可保留，"
                      f"用直连兜底 {DIRECT_FALLBACK[name]}")
                lines.append(f"{name},{DIRECT_FALLBACK[name]}")
                fb.append(name)
        print(f"{gname}：{ok}/{len(channels)} 台拿到新签名地址"
              + (f"，保留 {len(kept)} 台旧地址" if kept else "")
              + (f"，直连兜底 {len(fb)} 台" if fb else ""))
        total_fresh += ok
        total_kept += len(kept) + len(fb)
        if ok == 0 and not kept and not fb:
            print(f"  {gname} 全部失败且无旧地址/兜底可写，不覆盖旧 {fname}")
            continue
        out_lines = [f"# generated={now_epoch}"]
        if kept:
            out_lines.append("# retained: " + ",".join(
                f"{n}={e}" for n, _, e in kept))
        out_lines.extend(lines)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(out_lines) + "\n")
        print(f"  已写 {path}（新 {ok} 台 + 保留 {len(kept)} 台"
              + (f" + 直连兜底 {len(fb)} 台" if fb else "") + "）")
    print(f"咪咕全量：{total_fresh + total_kept}/{total} 台"
          f"（新签名 {total_fresh} 台 + 保留/兜底 {total_kept} 台），"
          f"用时 {time.monotonic() - t0:.1f} 秒")
    return 0 if (total_fresh + total_kept) > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
