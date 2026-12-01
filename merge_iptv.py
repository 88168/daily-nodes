#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并 IPTV 播放列表：静态 live.txt + 动态莆田台（官方直连）+ 华视界中国组 + 凤凰台
- 莆田台从官方接口 mapi.ptbtv.com/api/v1/channel.php 实时取签名 HLS 地址
  （约 2 小时 45 分过期，须定时刷新；必须用 UA='node'，浏览器 UA 会被网宿拦截）
- 华视界中国组（51 台，CCTV1–17 + 33 个卫视）从 huashijie-china.m3u 读入
  （huashijie.py --dump 生成，地址是 live_resolve.php 解析地址，稳定不过期；
  文件不存在时跳过该分组，不影响合并）
- 凤凰台（资讯/中文/香港，3 台）从凤凰官方 API
  m.fengshows.com/api/v3/hub/live/auth-url 实时取签名地址（几小时过期，
  每次合并都取新的；海外生成的地址国内能播，不认 IP；取不到时跳过该分组）
- 福建台（12 台）从静态 live.txt 里“福建移动频道”分组抽出，放到凤凰后面：
  福建综合、东南卫视、福建公共、福建新闻、福建电视剧、福建旅游、
  福建经济、福建文体、福建少儿、海峡卫视、福建教育、厦门卫视，
  地址是福建移动 OTT（ott.fj.chinamobile.com），和 InfinityFree 的
  福建 PHP 门户（fjxl.php，live.fjtv.net）是同一批台、不同源。
  InfinityFree 的 PHP 地址不能放进电视播放列表（APTV 过不了
  InfinityFree 的 JS 验证），所以用静态列表里已有的福建移动 OTT 地址。
- 静态源是用户 IPTV 仓库里的 live.txt（TXT 格式：频道名,URL，每行一个）。
  用 live.txt 而不用 webview.txt，是为了让 webview 播放器独立：
  webview.txt 留给 webview 播放器专用，合并后的 merged.txt 给普通播放器用。
- 输出 merged.txt（TXT 格式，与 live.txt 相同，电视直接用这一个地址）：
  开头是“莆田台”分组（3 路官方直连），接着是“央视卫视-华视界”分组（51 路），
  再接着是“凤凰台”分组（3 路），再接着是“福建台”分组（12 路），
  后面是 live.txt 的其余频道，其中旧的莆田条目（第三方中转 xiaogui 等）
  和旧凤凰条目（过期签名 / fhx.php）已去掉，避免重复。
  福建台的 12 路已从 live.txt 里抽出，不会在后面重复出现。
- 莆田接口失败时不覆盖旧的 merged.txt（旧地址在过期前仍可用），退出 1。
  凤凰接口失败时只跳过凤凰分组，不影响合并。
- 用法：python3 merge_iptv.py [live.txt 路径或 URL，默认本地 live.txt，
  本地没有则抓 https://raw.githubusercontent.com/88168/IPTV/main/live.txt]
  [输出文件，默认 merged.txt]
"""
import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone, timedelta

CHANNEL_API = "https://mapi.ptbtv.com/api/v1/channel.php"
CHANNELS = [
    {"id": 4, "stream": "pttv1", "name": "莆田一套"},
    {"id": 5, "stream": "pttv2", "name": "莆田二套"},
    {"id": 6, "stream": "xytv", "name": "仙游电视台"},
]
UA = "node"
TIMEOUT = 15
MAX_RETRIES = 3
URL_RE = re.compile(r"^https://live\d\.ptbtv\.com/([a-z0-9]+)/playlist\.m3u8\?_upt=([0-9a-f]{8})(\d{10})$", re.I)
LIVE_RAW = "https://raw.githubusercontent.com/88168/IPTV/main/live.txt"
PUTIAN_GROUP = "莆田台"
HSJ_FILE = "huashijie-china.m3u"
HSJ_GROUP = "央视卫视-华视界"
PHOENIX_API = "https://m.fengshows.com/api/v3/hub/live/auth-url?stream_type=hls&live_qa=HD&live_id=%s"
PHOENIX_CHANNELS = [
    {"id": "7c96b084-60e1-40a9-89c5-682b994fb680", "name": "凤凰资讯"},
    {"id": "f7f48462-9b13-485b-8101-7b54716411ec", "name": "凤凰中文"},
    {"id": "15e02d92-1698-416c-af2f-3e9a872b4d78", "name": "凤凰香港"},
]
PHOENIX_GROUP = "凤凰台"
FUJIAN_GROUP = "福建台"
FUJIAN_NAME_KWS = ("福建", "东南卫视", "海峡卫视", "厦门卫视")
# 旧莆田条目：名字含这些词，或 URL 含这些特征（第三方中转 / 网页链接，均去掉）
OLD_NAME_KWS = ("莆田", "仙游电视")
OLD_URL_KWS = ("fujianputian", "ptbtv.com/live/", "xiaogui.yeyuaihao.club")
# 旧凤凰条目：静态列表里的旧凤凰地址（过期签名 / fhx.php），去掉后由新鲜凤凰组替代
OLD_PHOENIX_NAME_KWS = ("凤凰",)
OLD_PHOENIX_URL_KWS = ("fengshows", "fhx.php")


def fetch_api():
    last_err = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            req = urllib.request.Request(
                CHANNEL_API,
                headers={"User-Agent": UA, "Accept": "application/json, text/plain, */*"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                if resp.status != 200:
                    raise RuntimeError("HTTP %s" % resp.status)
                raw = resp.read()
                if len(raw) > 512 * 1024:
                    raise RuntimeError("响应过大")
                return json.loads(raw.decode("utf-8"))
        except Exception as e:
            last_err = e
            print("[尝试 %d/%d] 取莆田频道表失败: %s" % (attempt, MAX_RETRIES, e), flush=True)
            if attempt < MAX_RETRIES:
                time.sleep(5)
    raise RuntimeError("取莆田频道表失败（已重试 %d 次）: %s" % (MAX_RETRIES, last_err))


def pick_url(row, stream):
    candidates = []
    if isinstance(row.get("m3u8"), str):
        candidates.append(row["m3u8"])
    streams = row.get("channel_stream")
    if isinstance(streams, list):
        for s in streams:
            if isinstance(s, dict):
                if isinstance(s.get("m3u8"), str):
                    candidates.append(s["m3u8"])
                if isinstance(s.get("url"), str):
                    candidates.append(s["url"])
    for raw in candidates:
        m = URL_RE.match((raw or "").strip())
        if m and m.group(1) == stream:
            return raw.strip(), int(m.group(3))
    return None, None


def fresh_putian(payload):
    """返回 [(显示名, 签名地址)]。"""
    if not isinstance(payload, list):
        raise RuntimeError("莆田频道表结构不符合预期（不是 JSON 数组）")
    now = int(time.time())
    bj = timezone(timedelta(hours=8))
    out = []
    for ch in CHANNELS:
        row = None
        for item in payload:
            if isinstance(item, dict) and item.get("id") == ch["id"]:
                row = item
                break
        if row is None:
            print("[警告] 频道表里没有 id=%s（%s），跳过" % (ch["id"], ch["name"]), flush=True)
            continue
        url, exp = pick_url(row, ch["stream"])
        if not url:
            print("[警告] %s 没有可用的签名地址，跳过" % ch["name"], flush=True)
            continue
        exp_str = datetime.fromtimestamp(exp, tz=bj).strftime("%H:%M")
        left = (exp - now) // 60
        prog = ""
        cp = row.get("cur_program")
        if isinstance(cp, dict) and cp.get("program"):
            prog = cp["program"]
        print("[OK] %s 当前节目：%s，地址过期 %s（剩余约 %d 分钟）" % (ch["name"], prog or "—", exp_str, left), flush=True)
        out.append((ch["name"], url))
    if not out:
        raise RuntimeError("频道表里没有可用的莆田电视直播地址")
    return out


def load_static(src):
    """src 是本地路径或 http(s) URL。返回文本。"""
    if src.startswith("http://") or src.startswith("https://"):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status != 200:
                raise RuntimeError("取静态源失败：HTTP %s" % resp.status)
            return resp.read().decode("utf-8", errors="ignore")
    with open(src, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def is_old_putian(line):
    """判断一行是不是旧的莆田条目（第三方中转或 webview 网页链接）。"""
    s = line.strip()
    if not s or s.startswith("#"):
        return False
    # TXT 格式：频道名,URL（名字里可能有逗号，只按第一个逗号分）
    if "," not in s:
        return False
    name, url = s.split(",", 1)
    name = name.strip()
    url = url.strip()
    if any(kw in name for kw in OLD_NAME_KWS):
        return True
    if any(kw in url for kw in OLD_URL_KWS):
        return True
    return False


def is_old_phoenix(line):
    """判断一行是不是旧的凤凰条目（过期签名地址 / fhx.php）。"""
    s = line.strip()
    if not s or s.startswith("#"):
        return False
    if "," not in s:
        return False
    name, url = s.split(",", 1)
    name = name.strip()
    url = url.strip()
    if any(kw in name for kw in OLD_PHOENIX_NAME_KWS):
        return True
    if any(kw in url for kw in OLD_PHOENIX_URL_KWS):
        return True
    return False


def is_fujian_channel(line):
    """判断一行是不是福建本地台（频道名含 福建 / 东南卫视 / 海峡卫视 / 厦门卫视）。
    分组头（,#genre#）不是频道，不算。"""
    s = line.strip()
    if not s or s.startswith("#"):
        return False
    if "," not in s:
        return False
    if ",#genre#" in s:
        return False
    name = s.split(",", 1)[0].strip()
    return any(kw in name for kw in FUJIAN_NAME_KWS)


def fresh_phoenix():
    """返回 [(显示名, 签名地址)]。失败返回 []（不报错，合并继续）。"""
    out = []
    for ch in PHOENIX_CHANNELS:
        try:
            req = urllib.request.Request(
                PHOENIX_API % ch["id"],
                headers={"User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                if resp.status != 200:
                    raise RuntimeError("HTTP %s" % resp.status)
                data = json.loads(resp.read().decode("utf-8"))
            live = None
            if isinstance(data, dict):
                d = data.get("data")
                if isinstance(d, dict):
                    live = d.get("live_url")
            if not live:
                raise RuntimeError("no live_url")
            # 跟一次 302 拿最终 ilive 地址；失败就用 dispatch 地址
            final = live
            try:
                req2 = urllib.request.Request(live, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req2, timeout=TIMEOUT) as resp2:
                    final = resp2.geturl()
            except Exception:
                pass
            print("[OK] %s %s" % (ch["name"], final), flush=True)
            out.append((ch["name"], final))
        except Exception as e:
            print("[警告] %s 取流失败：%s，跳过" % (ch["name"], e), flush=True)
    return out


def load_huashijie(path):
    """读华视界 m3u（huashijie.py --dump 生成），返回 [(频道名, 解析地址)]。
    m3u 格式：#EXTINF:-1 ... ,频道名，下一行是 live_resolve.php 地址。
    文件不存在时返回 []（不报错，合并继续，只缺华视界分组）。"""
    if not os.path.exists(path):
        print("[提示] 没有 %s，跳过华视界分组" % path, flush=True)
        return []
    out = []
    name = None
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.strip()
            if line.startswith("#EXTINF:"):
                # 逗号后是频道名
                name = line.rsplit(",", 1)[1].strip() if "," in line else None
            elif line.startswith("http") and name:
                out.append((name, line))
                name = None
    print("[OK] 华视界：%d 台（%s）" % (len(out), path), flush=True)
    return out


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "live.txt"
    out = sys.argv[2] if len(sys.argv) > 2 else "merged.txt"
    # 本地没有 live.txt 时，改抓 IPTV 仓库的 raw 地址
    if not src.startswith("http") and not os.path.exists(src):
        print("[提示] 本地没有 %s，改抓 %s" % (src, LIVE_RAW), flush=True)
        src = LIVE_RAW
    try:
        payload = fetch_api()
        putian = fresh_putian(payload)
    except Exception as e:
        print("[失败] %s" % e, flush=True)
        print("[失败] 保留旧的 %s，不覆盖（旧地址在过期前仍可用）" % out, flush=True)
        return 1
    try:
        text = load_static(src)
    except Exception as e:
        print("[失败] 取 live.txt 失败：%s" % e, flush=True)
        return 1
    kept = []
    removed = 0
    for line in text.splitlines():
        if is_old_putian(line) or is_old_phoenix(line):
            removed += 1
            continue
        kept.append(line.rstrip())
    # 去掉末尾多余空行
    while kept and not kept[-1].strip():
        kept.pop()
    # 华视界 51 台（有文件才加，没有就跳过，不影响合并）
    hsj = load_huashijie(HSJ_FILE)
    # 凤凰 3 台（实时签名，失败就跳过，不影响合并）
    phoenix = fresh_phoenix()
    # 福建本地台从静态列表里抽出来，单独成组放凤凰后面；其余留在原处
    # 去重：同名只留最后一条（福建移动频道在后，是官方源；网络频道里
    # 有一条第三方 IP 的东南卫视会被去掉）
    fujian_raw = []
    rest = []
    for line in kept:
        if is_fujian_channel(line):
            fujian_raw.append(line)
        else:
            rest.append(line)
    seen_fj = set()
    fujian = []
    for l in reversed(fujian_raw):
        nm = l.split(",", 1)[0].strip()
        if nm not in seen_fj:
            seen_fj.add(nm)
            fujian.insert(0, l)
    # 拼接：莆田台 → 华视界 → 凤凰台 → 福建台 → 原 live.txt 其余内容
    lines = ["%s,#genre#" % PUTIAN_GROUP, ""]
    for name, url in putian:
        lines.append("%s,%s" % (name, url))
    lines.append("")
    if hsj:
        lines.append("%s,#genre#" % HSJ_GROUP)
        lines.append("")
        for name, url in hsj:
            lines.append("%s,%s" % (name, url))
        lines.append("")
    if phoenix:
        lines.append("%s,#genre#" % PHOENIX_GROUP)
        lines.append("")
        for name, url in phoenix:
            lines.append("%s,%s" % (name, url))
        lines.append("")
    if fujian:
        lines.append("%s,#genre#" % FUJIAN_GROUP)
        lines.append("")
        for l in fujian:
            lines.append(l)
        lines.append("")
    lines.extend(rest)
    merged = "\n".join(lines) + "\n"
    print("[OK] 静态源：%d 行；去掉旧莆田/凤凰条目 %d 条；新加莆田 %d 路（%s）；新加凤凰 %d 路（%s）；福建台 %d 路（抽出）"
          % (len(text.splitlines()), removed, len(putian), "、".join(n for n, _ in putian),
             len(phoenix), "、".join(n for n, _ in phoenix) or "无", len(fujian)), flush=True)
    if os.path.exists(out):
        try:
            with open(out, "r", encoding="utf-8") as f:
                if f.read() == merged:
                    print("[OK] 内容无变化，%s 不用更新" % out, flush=True)
                    return 0
        except OSError:
            pass
    with open(out, "w", encoding="utf-8") as f:
        f.write(merged)
    print("[OK] 已写入 %s（共 %d 行）" % (out, len(lines)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
