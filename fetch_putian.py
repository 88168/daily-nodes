#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
莆田台 IPTV 直播源自动刷新
- 从莆田TV 官方接口 mapi.ptbtv.com/api/v1/channel.php 取三路电视频道的签名 HLS 地址
- 生成 putian.m3u 播放列表（供 IPTV / VLC 使用）
- 关键：必须用 UA='node'（或不带 UA）请求；浏览器 UA 和 curl 默认 UA 会被网宿人机验证 403/302 拦截
- 签名地址约 2 小时 45 分过期，GitHub Actions 每 30 分钟跑一次刷新
- 用法：python3 fetch_putian.py [输出文件，默认 putian.m3u]
"""
import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone, timedelta

CHANNEL_API = "https://mapi.ptbtv.com/api/v1/channel.php"
# 三路电视频道：id 是接口的 channel_id，stream 是 live1.ptbtv.com 上的路径名
CHANNELS = [
    {"id": 4, "stream": "pttv1", "name": "莆田一套"},
    {"id": 5, "stream": "pttv2", "name": "莆田二套"},
    {"id": 6, "stream": "xytv", "name": "仙游电视台"},
]
# 网宿人机验证只拦浏览器 UA；程序化客户端用 'node' 可直接拿到 JSON
UA = "node"
TIMEOUT = 15
MAX_RETRIES = 3
# 签名地址格式：https://live1.ptbtv.com/<stream>/playlist.m3u8?_upt=<8位十六进制><10位过期秒>
URL_RE = re.compile(r"^https://live\d\.ptbtv\.com/([a-z0-9]+)/playlist\.m3u8\?_upt=([0-9a-f]{8})(\d{10})$", re.I)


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
            print("[尝试 %d/%d] 取频道表失败: %s" % (attempt, MAX_RETRIES, e), flush=True)
            if attempt < MAX_RETRIES:
                time.sleep(5)
    raise RuntimeError("取频道表失败（已重试 %d 次）: %s" % (MAX_RETRIES, last_err))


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


def build_m3u(payload):
    if not isinstance(payload, list):
        raise RuntimeError("频道表结构不符合预期（不是 JSON 数组）")
    lines = ["#EXTM3U"]
    found = []
    now = int(time.time())
    bj = timezone(timedelta(hours=8))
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
        lines.append('#EXTINF:-1 tvg-name="%s" group-title="莆田台",%s' % (ch["name"], ch["name"]))
        lines.append(url)
        found.append(ch["name"])
    if not found:
        raise RuntimeError("频道表里没有可用的电视直播地址")
    return "\n".join(lines) + "\n", found


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "putian.m3u"
    try:
        payload = fetch_api()
        m3u, found = build_m3u(payload)
    except Exception as e:
        print("[失败] %s" % e, flush=True)
        print("[失败] 保留旧的 putian.m3u，不覆盖（旧地址在过期前仍可用）", flush=True)
        return 1
    # 内容没变就不重写（避免无意义的提交）
    if os.path.exists(out):
        try:
            with open(out, "r", encoding="utf-8") as f:
                if f.read() == m3u:
                    print("[OK] 内容无变化，%s 不用更新（%s）" % (out, "、".join(found)), flush=True)
                    return 0
        except OSError:
            pass
    with open(out, "w", encoding="utf-8") as f:
        f.write(m3u)
    print("[OK] 已写入 %s（%s）" % (out, "、".join(found)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
