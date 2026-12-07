#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# v7.18 说明（2026-12-07）：华视界 51 台的解析预取脚本。
# 背景：华视界 51 台的播放地址是 live_resolve.php 解析地址，每次换台播放器
# 都要等 huashijie.tv 现解析 9-30 秒（2026-12-07 实测：Worker 侧 9.62 秒，
# 本机直测 30 秒超时），是全站最卡的一路。修法（同 v7.8 电影/稳定预取）：
# 本脚本在 GitHub Actions 里每 30 分钟跑一次，把 51 个 live_resolve.php
# 地址逐个跟跳转、记最终 CDN 主清单 URL，写进 hsj-prefetch.txt；
# Worker 不再让播放器等现解析，只按文件发 302 到最终地址（见 v7.18 Worker）。
# 最终地址约 4 小时有效，Actions 每 30 分钟刷新、文件最旧 35 分钟，余量充足。
# 输入：huashijie-china.m3u（工作流里 huashijie.py --dump 刚生成，
# 格式：#EXTINF:-1 ... ,频道名，下一行是 live_resolve.php 地址）。
# 输出：hsj-prefetch.txt，格式 hsj-<slug>,最终URL,到期epoch（秒）。
# slug 与 Worker 里 HSJ_SLUG_BY_NAME 必须一字相同（两边各一份表）。
# 解析方法：curl -L 跟跳转（30 秒上限），只拿最终 URL + 状态码，不下正文；
# 再对最终地址取前 2KB 验活——含 #EXTM3U 算 m3u8，含 ftyp 算 mp4（个别
# 台上游给渐进式 mp4，播放器也能播，照录），其余 200 也录但记一笔。
# 单台失败只跳过该台、保留文件里的旧行（旧地址没过期就能播）；全部失败
# 且没有可用旧行才退出 1（yml 里本步带 || echo 兜底，不会拖垮合并）。
# 并发：10 路（51 台 × 单台最慢 30 秒，串行要 25 分钟；10 路约 2-3 分钟）。
# 注意：本机直测 live_resolve.php 30 秒超时、p2.php 直连 302 到 .mp4，
# 未能在线下复核最终地址形态；部署后必须看第一次 Actions 日志确认
# 51 台解析成功、再抽测 /live/hsj-cctv1.m3u8 等 302 是否 <1 秒。
# 用法：python3 fetch_hsj_all.py [输出目录，默认当前目录]
#       依赖 huashijie-china.m3u 在输出目录（或当前目录）里。
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

TIMEOUT = 30          # 单次解析上限（秒）；huashijie.tv 很慢，30 秒是底线
VERIFY_TIMEOUT = 15   # 最终地址验活上限（秒）
WORKERS = 10          # 并发路数
VALIDITY_SEC = 4 * 3600   # 最终地址约 4 小时有效
HSJ_FILE = "huashijie-china.m3u"
OUT_FILE = "hsj-prefetch.txt"

# 频道名 → slug（与 Worker HSJ_SLUG_BY_NAME 一字相同；陕西卫视用 shanxi3，
# 与咪咕 'migu-shanxi3' 同款，避免与山西卫视 shanxi 撞名）
HSJ_SLUG = {
    "CCTV1": "cctv1", "CCTV2": "cctv2", "CCTV3": "cctv3", "CCTV4": "cctv4",
    "CCTV5": "cctv5", "CCTV5+": "cctv5p", "CCTV6": "cctv6", "CCTV7": "cctv7",
    "CCTV8": "cctv8", "CCTV9": "cctv9", "CCTV10": "cctv10", "CCTV11": "cctv11",
    "CCTV12": "cctv12", "CCTV13": "cctv13", "CCTV14": "cctv14", "CCTV15": "cctv15",
    "CCTV16": "cctv16", "CCTV17": "cctv17",
    "北京卫视": "beijing", "东方卫视": "dongfang", "江苏卫视": "jiangsu",
    "浙江卫视": "zhejiang", "广东卫视": "guangdong", "湖南卫视": "hunan",
    "天津卫视": "tianjin", "重庆卫视": "chongqing", "黑龙江卫视": "heilongjiang",
    "吉林卫视": "jilin", "辽宁卫视": "liaoning", "内蒙古卫视": "neimenggu",
    "宁夏卫视": "ningxia", "甘肃卫视": "gansu", "青海卫视": "qinghai",
    "陕西卫视": "shanxi3", "河北卫视": "hebei", "山西卫视": "shanxi",
    "山东卫视": "shandong", "安徽卫视": "anhui", "河南卫视": "henan",
    "湖北卫视": "hubei", "江西卫视": "jiangxi", "东南卫视": "dongnan",
    "深圳卫视": "shenzhen", "广西卫视": "guangxi", "云南卫视": "yunnan",
    "贵州卫视": "guizhou", "四川卫视": "sichuan", "新疆卫视": "xinjiang",
    "兵团卫视": "bingtuan", "西藏卫视": "xizang", "海南卫视": "hainan",
}


def load_hsj_m3u(path):
    """读 huashijie-china.m3u，返回 [(频道名, live_resolve.php 地址)]。"""
    out = []
    with open(path, encoding="utf-8") as f:
        lines = [l.rstrip("\n") for l in f]
    for i, line in enumerate(lines):
        s = line.strip()
        if not s.startswith("#EXTINF"):
            continue
        if "," not in s:
            continue
        name = s.rsplit(",", 1)[1].strip()
        if i + 1 >= len(lines):
            continue
        url = lines[i + 1].strip()
        if name and url.startswith("http") and "live_resolve.php" in url:
            out.append((name, url))
    return out


def resolve_one(args):
    """跟一个 live_resolve.php 的跳转。返回 (slug, name, final_url, kind)，
    kind: m3u8 / mp4 / other；失败返回 (slug, name, None, err)。"""
    slug, name, url = args
    try:
        # 只拿最终 URL + 状态码，不下正文（最终地址若是 mp4，下全文会很大）
        p = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-L", "--max-time", str(TIMEOUT),
             "-w", "%{http_code} %{url_effective}", url],
            capture_output=True, text=True, timeout=TIMEOUT + 10)
        parts = p.stdout.strip().rsplit(" ", 1)
        if len(parts) != 2:
            return slug, name, None, "curl 异常退出：%s" % p.stderr[:150]
        code, final = parts
        if code != "200":
            return slug, name, None, "最终地址 HTTP %s" % code
        if not final.startswith("http"):
            return slug, name, None, "最终地址不是 http(s)：%s" % final[:80]
        # 取最终地址前 2KB 验活
        fd, tmp = tempfile.mkstemp(prefix="hsj_verify_")
        os.close(fd)
        try:
            p2 = subprocess.run(
                ["curl", "-s", "-L", "--max-time", str(VERIFY_TIMEOUT),
                 "-r", "0-2047", "-o", tmp, "-w", "%{http_code}", final],
                capture_output=True, text=True, timeout=VERIFY_TIMEOUT + 10)
            if p2.stdout.strip() != "200":
                return slug, name, None, "验活 HTTP %s" % p2.stdout.strip()
            with open(tmp, "rb") as f:
                head = f.read(2048)
            if b"#EXTM3U" in head:
                return slug, name, final, "m3u8"
            if b"ftyp" in head[:32]:
                return slug, name, final, "mp4"
            if final.lower().endswith(".m3u8"):
                return slug, name, final, "m3u8?"
            return slug, name, final, "other"
        finally:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    except Exception as e:
        return slug, name, None, str(e)[:150]


def read_old(path):
    """读旧 hsj-prefetch.txt，返回 {hsj-<slug>: (url, exp)}，只留还没过期的行。"""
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
            sid, url, exp = parts[0].strip(), parts[1].strip(), parts[2].strip()
            if not sid.startswith("hsj-") or not url.startswith("http"):
                continue
            try:
                exp = int(exp)
            except ValueError:
                continue
            if exp > now:
                old[sid] = (url, exp)
    except Exception as e:
        print("  读旧文件失败（%s），当没有旧文件" % e, flush=True)
    return old


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    m3u_path = os.path.join(outdir, HSJ_FILE)
    if not os.path.exists(m3u_path):
        m3u_path = HSJ_FILE
    if not os.path.exists(m3u_path):
        print("[失败] 找不到 %s（huashijie.py --dump 还没跑吗）" % HSJ_FILE, flush=True)
        return 1
    channels = load_hsj_m3u(m3u_path)
    if not channels:
        print("[失败] %s 里没有解析出华视界频道" % HSJ_FILE, flush=True)
        return 1
    print("华视界预解析：%d 台（来自 %s）" % (len(channels), HSJ_FILE), flush=True)
    jobs = []
    for name, url in channels:
        slug = HSJ_SLUG.get(name)
        if not slug:
            print("  [警告] %s：没有 slug 映射，跳过（Worker 表里也没有它）" % name, flush=True)
            continue
        jobs.append(("hsj-" + slug, name, url))
    now = int(time.time())
    exp = now + VALIDITY_SEC
    fresh = {}
    kinds = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(resolve_one, j): j for j in jobs}
        for fut in as_completed(futs):
            slug, name, final, kind = fut.result()
            if final:
                fresh[slug] = (final, exp)
                kinds[slug] = kind
                print("  [OK] %s → %s（%s）" % (name, final[:70], kind), flush=True)
            else:
                print("  [警告] %s 解析失败：%s，跳过" % (name, kind), flush=True)
    path = os.path.join(outdir, OUT_FILE)
    old = read_old(path)
    merged = dict(old)
    merged.update(fresh)
    kept = len([k for k in merged if k not in fresh])
    print("华视界预解析：新解析 %d/%d 台，保留旧行 %d 台，共 %d 台" % (
        len(fresh), len(jobs), kept, len(merged)), flush=True)
    if not merged:
        print("[失败] 51 台全失败且没有可用旧行，不写文件", flush=True)
        return 1
    lines = [
        "# hsj-prefetch.txt — v7.18 Actions 预解析（UTC %s），格式：hsj-<slug>,最终CDN主清单URL,到期epoch（秒）"
        % datetime.fromtimestamp(now, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "# 最终地址约 4 小时有效；Actions 每 30 分钟刷新，Worker 只读本文件发 302，不再让播放器等现解析",
    ]
    for slug in sorted(merged):
        url, e = merged[slug]
        lines.append("%s,%s,%d" % (slug, url, e))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("已写 %s（%d 台）" % (path, len(merged)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
