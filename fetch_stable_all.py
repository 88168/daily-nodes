#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# v7.19 说明（2026-12-07）：在 v7.18 基础上只改莆田 3 台的预取目标。
# 问题：v7.18 的 Worker 302 已很快（0.4-0.6 秒），但莆田换台还是卡。
# 实测链路（本机）：Worker 302（0.41 秒）→ 上游主清单（1.55 秒）
# → 变体清单 hd/live.m3u8（1.11 秒）→ 分片。主清单是多码率主清单，
# 里面只有一条变体（HD，3.1Mbps），播放器白跑一趟主清单。
# v7.19 改动：预取时直接把变体清单 URL（hd/live.m3u8 + 它自己的
# _upt 签名）写进 stable-prefetch.txt，Worker 302 直达变体清单，
# 省掉主清单这一跳（约 1.1-1.5 秒）。福建/凤凰的主清单本身就是
# 媒体清单（没有主→变体这一跳），不动。Worker 不用改：它只读文件
# 里的 URL 发 302，文件里是变体它就 302 到变体。
# 注意：变体 _upt 的到期时间比主清单早约 30 分钟（实测主 1796649131、
# 变体 1796647167），存变体到期时间才准；Actions 每 30 分钟刷新，
# 变体签名最旧 35 分钟，仍够。变体解析失败时回落到主清单（v7.18 行为）。
# 背景：v7.7 的 Worker 播放路径里每次都要现问签名 API（莆田 mapi.ptbtv.com
# 15 秒超时/403 抖动、从 Worker 去问要 3-5 秒，5 秒上限一到就 502；凤凰
# 1 小时过期、福建/莆田 2 小时 45 分过期），缓存冷的那一下必卡，用户
# 2026-12-06 11:35 说“卡得不能播放”。v7.8 把签名彻底移出播放路径：
# 本脚本在 GitHub Actions 里每 30 分钟跑一次，把 9 台的签名主清单 URL +
# 到期时间写进 stable-prefetch.txt，Worker 播放路径只读 GitHub 文件
# （主 raw、备 jsDelivr、缓存 5 分钟），再直接找上游 CDN 要变体列表、
# 分片 302——播放路径里不再调任何签名 API。
# 逻辑从 putian-worker-v7.7-stable.js 里原样搬过来（UA、参数、解析没重发明）：
# - 莆田：GET https://mapi.ptbtv.com/api/v1/channel.php（UA node + Accept，
#   一次请求拿 15 台的表，id 4/5/6 是莆田一套/二套/仙游，取 stream
#   pttv1/pttv2/xytv 的 m3u8）。_upt 尾部 10 位数字是到期 epoch，
#   2026-12-06 实测有效期 165.9 分钟（约 2 小时 45 分）。
# - 福建：GET https://live.fjtv.net/m2o/channel/channel_info.php?channel_id=<id>
#   （UA Mozilla/5.0），取 [0].m3u8；_upt 同上，实测有效期 165.8 分钟。
# - 凤凰：GET https://m.fengshows.com/api/v3/hub/live/auth-url?stream_type=hls
#   &live_qa=HD&live_id=<id>，取 data.live_url，再跟一次 302/301 拿最终
#   ilive 地址；txTime= 是十六进制到期时间，2026-12-06 实测正好 60.0 分钟。
# 刷新节奏对得上：Actions 每 30 分钟 + Worker 文件缓存 5 分钟，签名最旧
# 35 分钟；凤凰剩 25 分钟、莆田/福建剩约 130 分钟，都够。凤凰最紧，
# 若 Actions 停跑超过 25 分钟，凤凰会过期——Worker 有兜底（文件过期时
# 再去现问 API，失败报明原因），见 Worker v7.8。
# Actions 机器能不能连这三家接口，本地无法证实（本机 2026-12-06 实测：
# 莆田 API 在同一出口 IP 下 3 次 403、2 次 200（2.5/4.2 秒）、1 次 20 秒
# 超时，非常抖；福建/凤凰本机都通）。但有间接证据：Merge IPTV #49
# （2026-12-06 11:25）在 Actions 里成功跑过 merge_iptv.py，而 merge
# 拿不到莆田频道表是直接失败退出的，所以 Actions 当时连上过莆田 API。
# 部署后验证法见 v7.8-说明.md：看 Actions 日志里本步是否写出新文件、
# 看 GitHub 上 stable-prefetch.txt 的时间戳是否每 30 分钟更新。
# 单台失败只跳过该台、保留文件里的旧行（旧签名没过期就能播）；全部
# 失败且没有可用旧行才退出 1（yml 里本步带 || echo 兜底，不会拖垮合并）。
# 用法：python3 fetch_stable_all.py [输出目录，默认当前目录]
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

PUTIAN_API = "https://mapi.ptbtv.com/api/v1/channel.php"
PUTIAN_HEADERS = {"User-Agent": "node", "Accept": "application/json, text/plain, */*"}
FJTV_API = "https://live.fjtv.net/m2o/channel/channel_info.php?channel_id="
PHOENIX_API = ("https://m.fengshows.com/api/v3/hub/live/auth-url"
               "?stream_type=hls&live_qa=HD&live_id=")
UA_MOZILLA = {"User-Agent": "Mozilla/5.0"}
TIMEOUT = 20
VERIFY_TIMEOUT = 10
BJ = timezone(timedelta(hours=8))

# stable-id、显示名、三家各自的取数 key
PUTIAN_CHANNELS = [
    ("pttv1", "莆田一套", 4, "pttv1"),
    ("pttv2", "莆田二套", 5, "pttv2"),
    ("xytv", "仙游电视台", 6, "xytv"),
]
FUJIAN_CHANNELS = [
    ("haixia", "海峡卫视", "665248523855695872"),
    ("fjxw", "福建新闻", "665248914378952704"),
    ("fjly", "福建旅游", "665248752898248704"),
]
PHOENIX_CHANNELS = [
    ("fhzx", "凤凰资讯", "7c96b084-60e1-40a9-89c5-682b994fb680"),
    ("fhzw", "凤凰中文", "f7f48462-9b13-485b-8101-7b54716411ec"),
    ("fhhk", "凤凰香港", "15e02d92-1698-416c-af2f-3e9a872b4d78"),
]
ALL_IDS = [c[0] for c in PUTIAN_CHANNELS + FUJIAN_CHANNELS + PHOENIX_CHANNELS]


def upt_expiry(url):
    """_upt=<8 位 hex><10 位到期 epoch>，取到期时间（秒）。"""
    import re
    m = re.search(r"[?&]_upt=[0-9a-f]{8}(\d{10})", url or "", re.I)
    return int(m.group(1)) if m else None


def tx_time_expiry(url):
    """txTime=<十六进制到期 epoch>。"""
    import re
    m = re.search(r"[?&]txTime=([0-9a-f]+)", url or "", re.I)
    return int(m.group(1), 16) if m else None


def _curl_get(url, headers, timeout):
    """curl 子进程（Putian API 会按 TLS 指纹拦 Python urllib，curl 能过，
    见 v7.8-说明.md；Actions 的 ubuntu 机器自带 curl）。"""
    import subprocess
    import tempfile
    fd, tmp = tempfile.mkstemp(prefix="prefetch_body_")
    os.close(fd)
    try:
        cmd = ["curl", "-s", "-L", "--max-time", str(timeout), "-o", tmp,
               "-w", "%{http_code} %{url_effective}"]
        for k, v in headers.items():
            cmd += ["-H", "%s: %s" % (k, v)]
        cmd.append(url)
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10)
        out = p.stdout.strip().rsplit(" ", 1)
        if len(out) != 2:
            raise RuntimeError("curl 异常退出：%s" % p.stderr[:200])
        code, final = out
        with open(tmp, "rb") as f:
            body = f.read()
        return int(code), final, body
    finally:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def http_get(url, headers, timeout=TIMEOUT):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.geturl(), resp.read()


def fetch_url(url, headers, timeout=TIMEOUT, tries=3):
    """拿 URL 内容（urllib 与 curl 交替试：2026-12-06 实测，莆田 API 对
    Python urllib 次次 403、curl 一半 200 一半超时，两边都试才稳；
    福建接口偶发连接被重置，重试能过）。返回 (status, final_url, body)。
    全部失败抛最后一次的错。"""
    last = None
    for i in range(tries):
        use_curl = (i % 2 == 1)  # 第 1 次 urllib，第 2 次 curl，第 3 次 urllib……
        # 莆田 API 例外：第 1 次就用 curl（实测 urllib 在这台机器上 100% 403）
        if "mapi.ptbtv.com" in url:
            use_curl = (i % 2 == 0)
        try:
            if use_curl:
                status, final, body = _curl_get(url, headers, timeout)
            else:
                status, final, body = http_get(url, headers, timeout)
            if status == 200:
                return status, final, body
            last = RuntimeError("HTTP %s" % status)
        except Exception as e:
            last = e
        if i < tries - 1:
            time.sleep(3)
    raise last


def verify_master(url):
    """GET 一下主清单（跟跳转），有 #EXTM3U 才算活。"""
    try:
        status, final, body = http_get(url, UA_MOZILLA, VERIFY_TIMEOUT)
        return "#EXTM3U" in body.decode("utf-8", "replace")
    except Exception as e:
        print("    验活失败（%s），跳过" % e, flush=True)
        return False


def check_forbid(master_url, headers=None):
    """v7.18：判定当前节目是不是全 /forbid/ 垫片（无网播权）。
    拉主清单；是主清单（有 #EXT-X-STREAM-INF）就跟第一条变体再拉一层；
    看分片行是否全含 /forbid/。全是返回 1，否则 0。
    拉不到 / 没分片返回 0（无法判定当有网播权；Worker 侧仍有 rewrite
    兜底实判，不会因此错 502）。莆田清单用 UA node（浏览器 UA 会被
    网宿人机验证拦，见 Worker v7.5 注释），福建/凤凰用 Mozilla/5.0。
    v7.19：同时返回变体清单的绝对 URL（主清单才有，媒体清单返回 None），
    莆田段用它直达变体、省掉主清单一跳。返回 (forbid, variant_url)。"""
    hdrs = headers or UA_MOZILLA
    try:
        status, final, body = http_get(master_url, hdrs, VERIFY_TIMEOUT)
        text = body.decode("utf-8", "replace")
        if "#EXTM3U" not in text:
            return 0, None
        lines = text.split("\n")
        variant_url = None
        if "#EXT-X-STREAM-INF" in text:
            var_rel = None
            for i, l in enumerate(lines):
                if "#EXT-X-STREAM-INF" in l and i + 1 < len(lines):
                    nxt = lines[i + 1].strip()
                    if nxt and not nxt.startswith("#"):
                        var_rel = nxt
                        break
            if not var_rel:
                return 0, None
            var_url = urllib.parse.urljoin(final, var_rel)
            variant_url = var_url
            status, _f2, body2 = http_get(var_url, hdrs, VERIFY_TIMEOUT)
            text = body2.decode("utf-8", "replace")
            if "#EXTM3U" not in text:
                return 0, variant_url
        segs = [l.strip() for l in text.split("\n")
                if l.strip() and not l.strip().startswith("#")]
        if not segs:
            return 0, variant_url
        return (1 if all("/forbid/" in s for s in segs) else 0), variant_url
    except Exception as e:
        print("    /forbid/ 判定失败（%s），当有网播权" % e, flush=True)
        return 0, None


def fetch_putian():
    """一次请求拿频道表（fetch_url 里 urllib/curl 交替试，API 很抖：
    403/超时/慢都见过，2026-12-06 本机实测 11 次里 4 次 403、4 次 200
    （2.3-4.2 秒）、3 次 15-20 秒超时；成功的 200 都在 5 秒内回来，
    所以单次超时压到 12 秒、多试几次比一次等 20 秒划算）。"""
    status, _, body = fetch_url(PUTIAN_API, PUTIAN_HEADERS, 12, tries=6)
    payload = json.loads(body.decode("utf-8"))
    if not isinstance(payload, list):
        raise RuntimeError("频道表不是 JSON 数组")
    return payload


def pick_stream_url(row, stream):
    """按 stream 名（pttv1/pttv2/xytv）从行里挑 m3u8（同 merge_iptv.py）。"""
    import re
    cands = []
    if isinstance(row.get("m3u8"), str):
        cands.append(row["m3u8"])
    streams = row.get("channel_stream")
    if isinstance(streams, list):
        for s in streams:
            if isinstance(s, dict):
                if isinstance(s.get("m3u8"), str):
                    cands.append(s["m3u8"])
                if isinstance(s.get("url"), str):
                    cands.append(s["url"])
    for raw in cands:
        m = re.match(r"https?://[^/]+/([^/]+)/playlist\.m3u8", (raw or "").strip())
        if m and m.group(1) == stream:
            return raw.strip()
    return None


def fetch_phoenix_final(live):
    """跟一次跳转拿最终 ilive 地址；跟不到就用 dispatch 地址（Worker 也会跟）。"""
    try:
        status, final, _ = http_get(live, UA_MOZILLA, TIMEOUT)
        if "/download.html" in final or "share.fengshows.com" in final or ".m3u8" not in final:
            raise RuntimeError("dispatch 跳转到了下载页")
        return final
    except Exception as e:
        print("    跟 dispatch 跳转失败（%s），用 dispatch 地址" % e, flush=True)
        return live


def resolve_all():
    """返回 {stable-id: (url, expiry_epoch)}，单台失败跳过。"""
    out = {}
    now = int(time.time())
    # 莆田 3 台：一次 API 全拿
    try:
        payload = fetch_putian()
        for sid, name, pid, stream in PUTIAN_CHANNELS:
            row = next((it for it in payload if isinstance(it, dict) and it.get("id") == pid), None)
            if row is None:
                print("  [警告] %s：频道表里没有 id=%s，跳过" % (name, pid), flush=True)
                continue
            url = pick_stream_url(row, stream)
            if not url:
                print("  [警告] %s：没有可用的签名地址，跳过" % name, flush=True)
                continue
            exp = upt_expiry(url)
            if not exp:
                print("  [警告] %s：解析不到 _upt 到期时间，跳过" % name, flush=True)
                continue
            print("  [OK] %s 过期 %s（剩余约 %d 分钟）" % (
                name, datetime.fromtimestamp(exp, tz=BJ).strftime("%H:%M"),
                (exp - now) // 60), flush=True)
            # v7.18：预取时多做一步 /forbid/ 判定（莆田清单用 UA node）
            # v7.19：check_forbid 顺带返回变体清单 URL；有变体就存变体
            # （直达 hd/live.m3u8，省主清单一跳），到期时间用变体的
            # _upt（比主清单早约 30 分钟）；变体拿不到就回落主清单。
            forbid, variant_url = check_forbid(url, PUTIAN_HEADERS)
            if forbid:
                print("  [注意] %s 当前节目无网播权（全是 /forbid/ 垫片），写 forbid=1" % name, flush=True)
            store_url, store_exp = url, exp
            if variant_url:
                var_exp = upt_expiry(variant_url)
                if var_exp:
                    store_url, store_exp = variant_url, var_exp
                    print("  [v7.19] %s 直达变体 %s" % (
                        name, variant_url.split("?")[0]), flush=True)
                else:
                    print("  [警告] %s 变体解析不到 _upt，用主清单" % name, flush=True)
            out[sid] = (store_url, store_exp, forbid)
    except Exception as e:
        print("  [警告] 莆田 3 台全跳过：%s" % e, flush=True)
    # 福建 3 台：各调一次接口（接口偶发连接被重置，fetch_url 会重试）
    for sid, name, cid in FUJIAN_CHANNELS:
        try:
            status, _, body = fetch_url(FJTV_API + cid, UA_MOZILLA, TIMEOUT, tries=3)
            data = json.loads(body.decode("utf-8"))
            url = data[0].get("m3u8") if isinstance(data, list) and data and isinstance(data[0], dict) else None
            if not url:
                print("  [警告] %s：接口没给 m3u8，跳过" % name, flush=True)
                continue
            exp = upt_expiry(url)
            if not exp:
                print("  [警告] %s：解析不到 _upt 到期时间，跳过" % name, flush=True)
                continue
            if not verify_master(url):
                print("  [警告] %s：主清单拉不到，跳过" % name, flush=True)
                continue
            print("  [OK] %s 过期 %s（剩余约 %d 分钟）" % (
                name, datetime.fromtimestamp(exp, tz=BJ).strftime("%H:%M"),
                (exp - now) // 60), flush=True)
            # v7.18：预取时多做一步 /forbid/ 判定（福建主清单就是媒体清单）
            forbid, _variant = check_forbid(url)
            if forbid:
                print("  [注意] %s 当前节目无网播权（全是 /forbid/ 垫片），写 forbid=1" % name, flush=True)
            out[sid] = (url, exp, forbid)
        except Exception as e:
            print("  [警告] %s 取流失败：%s，跳过" % (name, e), flush=True)
    # 凤凰 3 台：各调一次接口 + 跟跳转（本机 3/3 通，留一次重试以防抖动）
    for sid, name, lid in PHOENIX_CHANNELS:
        try:
            status, _, body = fetch_url(PHOENIX_API + lid, UA_MOZILLA, TIMEOUT, tries=2)
            data = json.loads(body.decode("utf-8"))
            live = (data.get("data") or {}).get("live_url") if isinstance(data, dict) else None
            if not live:
                print("  [警告] %s：接口没给 live_url，跳过" % name, flush=True)
                continue
            final = fetch_phoenix_final(live)
            exp = tx_time_expiry(final) or tx_time_expiry(live)
            if not exp:
                print("  [警告] %s：解析不到 txTime 到期时间，跳过" % name, flush=True)
                continue
            if not verify_master(final):
                print("  [警告] %s：最终地址主清单拉不到，跳过" % name, flush=True)
                continue
            print("  [OK] %s 过期 %s（剩余约 %d 分钟）" % (
                name, datetime.fromtimestamp(exp, tz=BJ).strftime("%H:%M"),
                (exp - now) // 60), flush=True)
            # v7.18：预取时多做一步 /forbid/ 判定（凤凰主清单就是媒体清单）
            forbid, _variant = check_forbid(final)
            if forbid:
                print("  [注意] %s 当前节目无网播权（全是 /forbid/ 垫片），写 forbid=1" % name, flush=True)
            out[sid] = (final, exp, forbid)
        except Exception as e:
            print("  [警告] %s 取流失败：%s，跳过" % (name, e), flush=True)
    return out


def read_old(path):
    """读旧文件，返回 {stable-id: (url, exp, forbid)}，只留还没过期的行。
    v7.18：兼容旧版 3 列（无 forbid 列）与新版 4 列；旧版行 forbid 记 None，
    Worker 读到 None 会回落 rewrite 路径，不会盲目 302。"""
    old = {}
    if not os.path.exists(path):
        return old
    now = int(time.time())
    try:
        for raw in open(path, encoding="utf-8"):
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split(",", 3)
            if len(parts) < 3:
                continue
            sid, url, exp = parts[0].strip(), parts[1].strip(), parts[2].strip()
            if sid not in ALL_IDS or not url.startswith("http"):
                continue
            try:
                exp = int(exp)
            except ValueError:
                continue
            forbid = None
            if len(parts) == 4:
                try:
                    forbid = int(parts[3].strip())
                except ValueError:
                    forbid = None
            if exp > now:
                old[sid] = (url, exp, forbid)
    except Exception as e:
        print("  读旧文件失败（%s），当没有旧文件" % e, flush=True)
    return old


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    now = int(time.time())
    fresh = resolve_all()
    path = os.path.join(outdir, "stable-prefetch.txt")
    old = read_old(path)
    merged = dict(old)
    merged.update(fresh)
    ok = len(fresh)
    kept = len([k for k in merged if k not in fresh])
    print("莆田/福建/凤凰预取：新取 %d/9 台，保留旧行 %d 台，共 %d 台" % (ok, kept, len(merged)), flush=True)
    if not merged:
        print("[失败] 9 台全失败且没有可用旧行，不写文件", flush=True)
        return 1
    lines = [
        "# stable-prefetch.txt — v7.19 Actions 预取（UTC %s），格式：stable-id,签名清单URL,到期epoch（秒）,forbid（0=有网播权，1=全是 /forbid/ 垫片）"
        % datetime.fromtimestamp(now, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "# 莆田/福建有效期约 165 分钟，凤凰 60 分钟；Actions 每 30 分钟刷新，Worker 只读本文件发 302，不再现问签名 API；v7.19 莆田存变体清单直达 hd/live.m3u8",
    ]
    for sid in ALL_IDS:
        if sid in merged:
            url, exp, forbid = merged[sid]
            # 旧行没 forbid 列（None，来自 v7.18 之前的 3 列文件）时原样写回
            # 3 列：Worker 读到 forbid 为空会回落 rewrite 路径实判，不会盲目 302。
            # 新行一定带 forbid（0/1），写 4 列。
            if forbid is None:
                lines.append("%s,%s,%d" % (sid, url, exp))
            else:
                lines.append("%s,%s,%d,%d" % (sid, url, exp, forbid))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("已写 %s（%d 台）" % (path, len(merged)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
