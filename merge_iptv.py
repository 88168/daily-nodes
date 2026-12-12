#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并 IPTV 播放列表：静态 live.txt + 动态莆田台（官方直连）+ 华视界中国组 + 凤凰台
- 莆田台从官方接口 mapi.ptbtv.com/api/v1/channel.php 实时取签名 HLS 地址
  （约 2 小时 45 分过期，须定时刷新；必须用 UA='node'，浏览器 UA 会被网宿拦截）
- 华视界中国组（51 台，CCTV1–17 + 33 个卫视）从 huashijie-china.m3u 读入
  （huashijie.py --dump 生成，地址是 live_resolve.php 解析地址，稳定不过期；
  文件不存在时跳过该分组，不影响合并）
  v7.18：写入 merged.txt 时 51 个直链按台名改写成 Worker 稳定地址
  /live/hsj-<slug>.m3u8（hsj_stable_url）；Worker 按 hsj-prefetch.txt
  （fetch_hsj_all.py 每 30 分钟预解析）发 302 到最终 CDN 地址，
  换台不再等 huashijie.tv 现解析 9-30 秒。没 slug 映射的台用直链并打警告。
- 央视-咪咕（17 台，CCTV1–17）从 cctv-migu.txt 读入
  （fetch_cctv_migu.py 生成，每次合并前在 workflow 里先刷新；签名几小时过期；
  文件不存在时跳过该分组，不影响合并）
- 凤凰台（资讯/中文/香港，3 台）从凤凰官方 API
  m.fengshows.com/api/v3/hub/live/auth-url 实时取签名地址（几小时过期，
  每次合并都取新的；海外生成的地址国内能播，不认 IP；取不到时跳过该分组）
- 福建能播的台并到“福建台”分组下面：
  fjxl.php 的 10 台（live.fjtv.net）每次合并都实时取流，逐台看分片，
  有地址且分片不是全 /forbid/ 版权垫片的才进福建台分组
  （2026-12-01 白天实测：海峡/旅游/新闻能播；20:25 再测：只有福建新闻
  能播，海峡/旅游当时播的节目没网播权；节目换了下次合并会自动再进）。
  其余不能播的 9 台（福建综合、东南卫视、福建公共、福建电视剧、福建经济、
  福建文体、福建少儿、福建教育、厦门卫视）是静态 live.txt 里的
  福建移动 OTT 地址（ott.fj.chinamobile.com，内网源），直接丢掉，
  不再另设“福建移动备用”分组。
  InfinityFree 的 PHP 地址不能放进电视播放列表（APTV 过不了
  InfinityFree 的 JS 验证），所以直接调官方 API。
  ptxl.php 的莆田台已在“福建台”分组；qztv.php（泉州）的 m3u8 是
  UA 黑名单 403，要走 .ts 中转代理，这次没做；ndxl.php（宁德）的
  mapi.nddst.com 已死，加不了；kxm.php（厦门）走第三方 nettvpro.xyz，
  厦门卫视已在移动备用组。
- 静态源是用户 IPTV 仓库里的 live.txt（TXT 格式：频道名,URL，每行一个）。
  用 live.txt 而不用 webview.txt，是为了让 webview 播放器独立：
  webview.txt 留给 webview 播放器专用，合并后的 merged.txt 给普通播放器用。
- 输出 merged.txt（TXT 格式，与 live.txt 相同，电视直接用这一个地址）：
  开头是“💝🇨🇳 iptv福建台”分组（3 路官方直连 + 福建 PHP 能播的台，排最前面），接着是
  “央视-咪咕”分组（17 路），再接着是“咪咕-卫视”分组（13 路）、“咪咕-影视”分组（1 路），
  再接着是“央视卫视-华视界”分组（51 路），再接着是“凤凰台”分组（3 路），
  后面是 live.txt 的其余频道。
  v7.18.1（2026-12-07）：v7.18 版漏了咪咕-卫视/影视两组（香色里这两个分类变空，
  CHC影迷电影直接没了），且把福建台组名错写成“福建台”；本版补回两组并改回组名。
  湖南/浙江在咪咕-卫视分组里换 H.264 直连（v7.11，HEVC 4K 香色只有声音）。
  其中旧的莆田条目（第三方中转 / 网页链接）和旧凤凰条目
  （过期签名 / fhx.php）已去掉，避免重复。
  福建的 9 路 OTT 备用地址已从 live.txt 里去掉，不会出现在列表里。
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
import urllib.parse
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
PUTIAN_GROUP = "💝🇨🇳 iptv福建台"  # v7.18.1：v7.18 错写成“福建台”，改回 v7.7 名（与 Worker 一致）
HSJ_FILE = "huashijie-china.m3u"
HSJ_GROUP = "央视卫视-华视界"
WORKER_BASE = "https://putian.750319.xyz"
# v7.18：华视界 51 台的频道名 → slug（与 Worker HSJ_SLUG_BY_NAME、
# fetch_hsj_all.py 的 HSJ_SLUG 一字相同；陕西卫视用 shanxi3，与
# 咪咕 'migu-shanxi3' 同款，避免与山西卫视 shanxi 撞名）。
# merged.txt 里 51 个 live_resolve.php 直链改写成 Worker 稳定地址
# /live/hsj-<slug>.m3u8；Worker 按 hsj-prefetch.txt 发 302 到预解析
# 的最终 CDN 地址，换台不再等 huashijie.tv 现解析 9-30 秒。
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


def hsj_stable_url(name, url):
    """v7.18：把华视界 live_resolve.php 直链改写成 Worker 稳定地址。
    有 slug 映射就返回 https://putian.750319.xyz/live/hsj-<slug>.m3u8；
    没映射（新台/改名）就原样返回直链（慢但能播，Worker 侧也没有它），
    并打一条警告，提醒把 slug 补进三处表（Worker / 本文件 / fetch_hsj_all.py）。"""
    slug = HSJ_SLUG.get(name)
    if slug:
        return "%s/live/hsj-%s.m3u8" % (WORKER_BASE, slug)
    print("[警告] 华视界 %s：没有 slug 映射，用直链（慢），请补 slug 表" % name, flush=True)
    return url
MIGU_FILE = "cctv-migu.txt"
MIGU_GROUP = "央视-咪咕"
MIGU_WEISHI_FILE = "migu-weishi.txt"  # v7.18.1：v7.18 漏了这组，补回
MIGU_WEISHI_GROUP = "💝🇨🇳 iptv咪咕-卫视"
MIGU_YINGSHI_FILE = "migu-yingshi.txt"  # v7.18.1：v7.18 漏了这组，补回
MIGU_YINGSHI_GROUP = "💝🇨🇳 iptv咪咕-影视"
CHEN168_MIGU_FILE = "chen168-migu.txt"
CHEN168_MIGU_H265_FILE = "chen168-migu-h265.txt"  # 电视版 H.265 高清，香色版用上面的 H.264  # 2026-12-09：手机 JSBox 大陆 IP 直连咪咕官方取源
CHEN168_MIGU_GROUP = "💝🇨🇳 chen168咪咕"
# v7.11：咪咕-卫视里湖南/浙江是 HEVC 4K（3840x2160，2026-12-06 ffprobe
# 两次确认），香色播不出视频只有声音；原上游没有 H.264 版，必须换源。
# 换网络频道组同款 H.264 直连：湖南 720p、浙江 1080p（2026-12-06 实测：
# ffprobe H.264、ffmpeg -t 10 exit 0、跟跳转全程 10 次 0.43–0.64 秒全 200）。
# 只在咪咕-卫视分组里换（见 main 里 migu_weishi 的处理），华视界/网络频道/
# 福建移动里的同名台不动。
WEISHI_H264_DIRECT = {
    "湖南卫视": "http://173.208.212.130:8181/720p/hnws.m3u8",
    "浙江卫视": "http://173.208.212.130:8181/720p/zjws.m3u8",
}
# 2026-12-09：CHC动作/家庭咪咕中继不给、咪咕官方接口海外 IP 被版权地区
# 限制（实测 COPYRIGHT_AREA_INVALID），改用不过期直连入口（302 现签，
# 和莆田台同原理）：2026-12-09 抓帧验过是真台（动作《残缺》、家庭
# 《陌路狂刀》），H.264 1080p。排进咪咕-影视分组与影迷电影一起。
YINGSHI_EXTRA_DIRECT = [
    ("CHC动作电影", "http://107.150.60.122/live/chcdz.m3u8"),
    ("CHC家庭影院", "http://107.150.60.122/live/chcjt.m3u8"),
]
PHOENIX_API = "https://m.fengshows.com/api/v3/hub/live/auth-url?stream_type=hls&live_qa=HD&live_id=%s"
PHOENIX_CHANNELS = [
    {"id": "7c96b084-60e1-40a9-89c5-682b994fb680", "name": "凤凰资讯"},
    {"id": "f7f48462-9b13-485b-8101-7b54716411ec", "name": "凤凰中文"},
    {"id": "15e02d92-1698-416c-af2f-3e9a872b4d78", "name": "凤凰香港"},
]
PHOENIX_GROUP = "凤凰台"
FJTV_API = "https://live.fjtv.net/m2o/channel/channel_info.php?channel_id=%s"
FJTV_CHANNELS = [
    {"id": "665248966136664064", "name": "东南卫视"},
    {"id": "665248523855695872", "name": "海峡卫视"},
    {"id": "665248990102917120", "name": "福建综合"},
    {"id": "665248940467523584", "name": "福建公共"},
    {"id": "665248914378952704", "name": "福建新闻"},
    {"id": "665248891478052864", "name": "福建电视剧"},
    {"id": "665248752898248704", "name": "福建旅游"},
    {"id": "665248614498799616", "name": "福建经济"},
    {"id": "665248584991870976", "name": "福建文体"},
    {"id": "665248553475870720", "name": "福建少儿"},
]
FUJIAN_NAME_KWS = ("福建", "东南卫视", "海峡卫视", "厦门卫视")
# 旧莆田条目：名字含这些词，或 URL 含这些特征（第三方中转 / 网页链接，均去掉）
OLD_NAME_KWS = ("莆田", "仙游电视")
OLD_URL_KWS = ("fujianputian", "ptbtv.com/live/")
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


def _fjtv_playable(m3u8):
    """取主清单看分片：有真实分片（非 /forbid/）才算能播。
    主清单本身就是分片清单；若是变体清单（.m3u8 行），跟进去再看一层。"""
    req = urllib.request.Request(m3u8, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        if resp.status != 200:
            return False
        text = resp.read().decode("utf-8", errors="ignore")
    seg_lines = [l.strip() for l in text.splitlines() if l.strip()]
    segs = [l for l in seg_lines if ".ts" in l]
    if segs:
        return any("/forbid/" not in s for s in segs)
    variant = next((l for l in seg_lines if ".m3u8" in l and not l.startswith("#")), None)
    if not variant:
        return False
    if not variant.startswith("http"):
        variant = urllib.parse.urljoin(m3u8, variant)
    req2 = urllib.request.Request(variant, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req2, timeout=TIMEOUT) as resp2:
        if resp2.status != 200:
            return False
        text2 = resp2.read().decode("utf-8", errors="ignore")
    segs2 = [l.strip() for l in text2.splitlines() if ".ts" in l.strip()]
    return bool(segs2) and any("/forbid/" not in s for s in segs2)


def fresh_fujian_live():
    """fjxl.php 的 10 台从 live.fjtv.net 实时取流，逐台看分片，
    有地址且分片不是全 /forbid/ 版权垫片的才算能播。
    返回 [(显示名, 签名地址)]。失败返回 []（不报错，合并继续）。"""
    out = []
    for ch in FJTV_CHANNELS:
        try:
            req = urllib.request.Request(
                FJTV_API % ch["id"],
                headers={"User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                if resp.status != 200:
                    raise RuntimeError("HTTP %s" % resp.status)
                data = json.loads(resp.read().decode("utf-8"))
            m3u8 = None
            if isinstance(data, list) and data and isinstance(data[0], dict):
                m3u8 = data[0].get("m3u8")
            if not m3u8:
                print("[提示] %s 没地址，跳过" % ch["name"], flush=True)
                continue
            if not _fjtv_playable(m3u8):
                print("[提示] %s 是 /forbid/ 垫片或无分片，跳过" % ch["name"], flush=True)
                continue
            print("[OK] %s %s" % (ch["name"], m3u8), flush=True)
            out.append((ch["name"], m3u8))
        except Exception as e:
            print("[警告] %s 取流失败：%s，跳过" % (ch["name"], e), flush=True)
    return out


def load_huashijie(path):
    """读华视界 m3u（huashijie.py --dump 生成），返回 [(频道名, 地址)]。
    m3u 格式：#EXTINF:-1 ... ,频道名，下一行是 live_resolve.php 地址。
    v7.18：返回的地址已是 Worker 稳定地址 /live/hsj-<slug>.m3u8
    （hsj_stable_url 改写；没 slug 映射的台原样返回直链并打警告）。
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
                out.append((name, hsj_stable_url(name, line)))
                name = None
    print("[OK] 华视界：%d 台（%s）" % (len(out), path), flush=True)
    return out


def load_migu(path):
    """读咪咕央视列表（fetch_cctv_migu.py 生成，17 台），返回 [(频道名, 地址)]。
    文件不存在或为空时返回 []（不报错，合并继续，只缺咪咕分组）。"""
    if not os.path.exists(path):
        print("[提示] 没有 %s，跳过咪咕分组" % path, flush=True)
        return []
    out = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if ",#genre#" in line:
                continue
            if "," not in line:
                continue
            name, url = line.split(",", 1)
            name = name.strip()
            url = url.strip()
            if name and url.startswith("http"):
                out.append((name, url))
    print("[OK] 咪咕：%d 台（%s）" % (len(out), path), flush=True)
    return out


def load_chen168_migu(path):
    """读手机 JSBox 推上来的 chen168-migu.txt（咪咕官方签名，约 3 小时过期）。
    文件头有取源时间；超过 3 小时视为过期，整组跳过（宁可没这组，
    也不给过期地址）。文件不存在同样跳过，不影响合并。"""
    if not os.path.exists(path):
        print("[提示] 没有 %s，跳过 chen168咪咕 分组" % path, flush=True)
        return []
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            head = f.readline()
        m = re.search(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})", head)
        if m:
            import datetime
            ts = datetime.datetime.fromisoformat(m.group(1))
            age_h = (datetime.datetime.utcnow() - ts).total_seconds() / 3600
            if age_h > 3:
                print("[提示] chen168-migu.txt 已 %.1f 小时，签名过期，跳过" % age_h, flush=True)
                return []
    except Exception as e:
        print("[提示] chen168-migu.txt 时间检查失败：%s，继续读" % e, flush=True)
    out = load_migu(path)
    print("[OK] chen168咪咕：%d 台" % len(out), flush=True)
    return out


# ---- chen168咪咕 回看订阅（m3u + EPG，2026-12-09 用户实测 playbackbegin 可用）----
CHEN168_PID = {
    "CCTV1综合": "608807420",
    "CCTV2财经": "631780532",
    "CCTV3综艺": "624878271",
    "CCTV4中文国际": "631780421",
    "CCTV5体育": "641886683",
    "CCTV5+体育赛事": "641886773",
    "CCTV6电影": "624878396",
    "CCTV7国防军事": "673168121",
    "CCTV8电视剧": "624878356",
    "CCTV9纪录": "673168140",
    "CCTV10科教": "624878405",
    "CCTV11戏曲": "667987558",
    "CCTV12社会与法": "673168185",
    "CCTV13新闻": "608807423",
    "CCTV14少儿": "624878440",
    "CCTV15音乐": "673168223",
    "CCTV17农业农村": "673168256",
    "CCTV4欧洲": "608807419",
    "CCTV4美洲": "608807416",
    "CGTN外语纪录": "609006487",
    "CGTN阿拉伯语": "609154345",
    "CGTN西班牙语": "609006450",
    "CGTN法语": "609006476",
    "CGTN俄语": "609006446",
    "老故事": "884121956",
    "发现之旅": "624878970",
    "CGTN": "609017205",
    "东方卫视": "651632648",
    "江苏卫视": "623899368",
    "广东卫视": "608831231",
    "北京卫视": "630287636",
    "辽宁卫视": "630291707",
    "河北卫视": "962042070",
    "江西卫视": "783847495",
    "河南卫视": "790187291",
    "陕西卫视": "738910838",
    "大湾区卫视": "608917627",
    "湖北卫视": "947472496",
    "吉林卫视": "947472500",
    "青海卫视": "947472506",
    "东南卫视": "849116810",
    "海南卫视": "947472502",
    "海峡卫视": "849119120",
    "中国农林卫视": "956904896",
    "兵团卫视": "956923145",
    "宁夏卫视": "738910535",
    "重庆卫视": "738910914",
    "三沙卫视": "961023778",
    "黑龙江卫视": "738906901",
    "CHC影迷电影": "952383261",
    "CHC动作电影": "644368714",
    "CHC家庭影院": "644368373",
    "经典香港电影": "625703337",
    "新片放映厅": "619495952",
}
CHEN168_M3U = "chen168-migu.m3u"
CHEN168_EPG = "chen168-epg.xml"
CHEN168_EPG_URL = "https://raw.githubusercontent.com/88168/daily-nodes/main/chen168-epg.xml"

def write_chen168_m3u(channels, path=None):
    """带回看的 m3u：咪咕官方台加 catchup 属性（TVBox 点节目单回看），
    其余台（莆田/凤凰/CHC直连）只直播。"""
    out = ['#EXTM3U x-tvg-url="%s"' % CHEN168_EPG_URL]
    for name, url in channels:
        if name in CHEN168_PID and "miguvideo.com" in url:
            out.append('#EXTINF:-1 tvg-id="%s" tvg-name="%s" group-title="chen168咪咕" '
                       'catchup="append" catchup-days="7" '
                       'catchup-source="&playbackbegin=${(b)yyyyMMddHHmmss}&playbackend=${(e)yyyyMMddHHmmss}",%s'
                       % (name, name, name))
        else:
            out.append('#EXTINF:-1 tvg-id="%s" tvg-name="%s" group-title="chen168咪咕",%s'
                       % (name, name, name))
        out.append(url)
    path = path or CHEN168_M3U
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("[OK] 已写入 %s（%d 台）" % (path, len(channels)), flush=True)

def write_chen168_epg(channels):
    """咪咕节目单（昨天+今天+明天）写 XMLTV，供回看选节目。失败不影响合并。"""
    import datetime, json as _json
    from concurrent.futures import ThreadPoolExecutor
    cst = datetime.timezone(datetime.timedelta(hours=8))
    today = datetime.datetime.now(cst).date()
    dates = [(today + datetime.timedelta(days=d)).strftime("%Y%m%d") for d in (-1, 0, 1)]
    names = [n for n, u in channels if n in CHEN168_PID and "miguvideo.com" in u]
    def fetch(item):
        name, date = item
        url = "https://program-sc.miguvideo.com/live/v2/tv-programs-data/%s/%s" % (CHEN168_PID[name], date)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                d = _json.loads(r.read().decode("utf-8", "ignore"))
            return name, d["body"]["program"][0]["content"]
        except Exception:
            return name, []
    jobs = [(n, d) for n in names for d in dates]
    progs = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        for name, content in ex.map(fetch, jobs):
            progs.setdefault(name, []).extend(content)
    def esc(t):
        return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                 .replace('"', "&quot;"))
    def fmt(ms):
        return datetime.datetime.fromtimestamp(ms / 1000, cst).strftime("%Y%m%d%H%M%S +0800")
    out = ['<?xml version="1.0" encoding="UTF-8"?>', "<tv>"]
    for name in names:
        out.append('  <channel id="%s"><display-name lang="zh">%s</display-name></channel>'
                   % (esc(name), esc(name)))
    total = 0
    for name in names:
        seen = set()
        for p in sorted(progs.get(name, []), key=lambda x: x.get("startTime", 0)):
            key = (p.get("startTime"), p.get("endTime"))
            if key in seen or not p.get("startTime") or not p.get("endTime"):
                continue
            seen.add(key); total += 1
            out.append('  <programme channel="%s" start="%s" stop="%s">'
                       '<title lang="zh">%s</title></programme>'
                       % (esc(name), fmt(p["startTime"]), fmt(p["endTime"]),
                          esc(p.get("contName", ""))))
    out.append("</tv>")
    with open(CHEN168_EPG, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("[OK] 已写入 %s（%d 台 %d 条节目）" % (CHEN168_EPG, len(names), total), flush=True)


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
    # 咪咕 17 台（有文件才加，没有就跳过，不影响合并）
    migu = load_migu(MIGU_FILE)
    # v7.18.1：咪咕-卫视 13 台、咪咕-影视 1 台（v7.18 漏了，补回）
    migu_weishi = load_migu(MIGU_WEISHI_FILE)
    # v7.11：湖南/浙江 HEVC 4K 换 H.264 直连（只动咪咕-卫视分组）
    migu_weishi = [(n, WEISHI_H264_DIRECT.get(n, u)) for n, u in migu_weishi]
    migu_yingshi = load_migu(MIGU_YINGSHI_FILE)
    # 2026-12-09：补 CHC动作/家庭直连入口（见 YINGSHI_EXTRA_DIRECT 说明）
    _yingshi_names = {n for n, _ in migu_yingshi}
    migu_yingshi = migu_yingshi + [(n, u) for n, u in YINGSHI_EXTRA_DIRECT
                                   if n not in _yingshi_names]
    chen168_migu = load_chen168_migu(CHEN168_MIGU_FILE)
    # 2026-12-12：cctv-migu.txt 是 fetch_migu_all 经 aptv 中继每 30 分钟生成的，
    # 单台解析失败就跳过那台——最近一班只有 16 台，丢了 CCTV2，导致央视-咪咕组
    # CCTV1 后直接 CCTV3。注意：不要用 chen168 的 CCTV2财经地址来补——它和
    # chen168 组的 CCTV2财经是同一条签名地址（字节完全相同），香色列表按播放
    # 地址去重，第二条会被直接隐藏，补了也看不见。Worker 的 /live/migu-cctv2
    # 也不能用：aptv 中继给的 CCTV2 签名出生即过期，直接 502。改用华视界的
    # /live/hsj-cctv2.m3u8（已实测 302 正常，地址稳定不过期），这样央视-咪咕
    # 组的 CCTV2 地址唯一，香色不会去重掉。
    _migu_names = {n for n, _ in migu}
    if "CCTV2" not in _migu_names:
        _pos = next((i for i, (n, _) in enumerate(migu) if n == "CCTV1"), -1)
        migu.insert(_pos + 1, ("CCTV2", "https://putian.750319.xyz/live/hsj-cctv2.m3u8"))
        print("[补] 央视-咪咕缺 CCTV2，已用华视界地址补进 CCTV1 之后", flush=True)
    # CHC动作/家庭咪咕官方取不到（409，需会员/登录），补直连源进 chen168咪咕 分组，
    # 与 CHC影迷排一起（国内候选源 2026-12-09 用户实测不能用，已删；明早 Worker 代理治卡顿）
    _c168_names = {n for n, _ in chen168_migu}
    for _n, _u in [
        ("CHC动作电影", "http://107.150.60.122/live/chcdz.m3u8"),
        ("CHC家庭影院", "http://107.150.60.122/live/chcjt.m3u8"),
    ]:
        if _n not in _c168_names:
            chen168_migu.append((_n, _u))
    # 华视界 51 台（有文件才加，没有就跳过，不影响合并）
    hsj = load_huashijie(HSJ_FILE)
    # 凤凰 3 台（实时签名，失败就跳过，不影响合并）
    phoenix = fresh_phoenix()
    # 凤凰 3 台同时复制进 chen168咪咕 分组（用户要求归类一起，原凤凰台分组保留）
    # 2026-12-12：chen168 组里不要用 fengshows 直连签名地址（http 明文、约 1 小时
    # 过期，香色里播不了），改用 Worker 稳定地址 /live/fhzx|fhzw|fhhk.m3u8，
    # 点开时 Worker 302 现取新鲜签名，与凤凰台分组一致。
    _PHOENIX_STABLE = {
        "凤凰资讯": "https://putian.750319.xyz/live/fhzx.m3u8",
        "凤凰中文": "https://putian.750319.xyz/live/fhzw.m3u8",
        "凤凰香港": "https://putian.750319.xyz/live/fhhk.m3u8",
    }
    for _n, _u in phoenix:
        if _n not in {n for n, _ in chen168_migu}:
            chen168_migu.append((_n, _PHOENIX_STABLE.get(_n, _u)))
    # 莆田台同时复制进 chen168咪咕 分组并放最前面（原莆田分组保留）
    _putian_names = {n for n, _ in putian}
    chen168_migu = list(putian) + [(n, u) for n, u in chen168_migu
                                   if n not in _putian_names]
    # 福建 3 台实时（fjxl.php，海峡/旅游/新闻，失败就跳过）
    fujian_live = fresh_fujian_live()
    # 福建本地台：静态列表里的福建台（OTT 内网源 + 第三方 IP 的东南卫视）
    # 从其余内容里去掉——能播的已在 fujian_live 里（进福建台分组），
    # 不能播的直接丢掉，不再保留备用分组。
    rest = []
    for line in kept:
        if is_fujian_channel(line):
            # 福建本地台：能播的已在 fujian_live 里（进福建台分组）；
            # 不能播的 OTT 备用地址直接丢掉，不再另设“福建移动备用”分组。
            continue
        rest.append(line)
    # 福建能播的（fjxl.php 实时检测）放在福建台下面，不另设分组；
    # 不能播的 OTT 备用地址直接丢掉，不再保留“福建移动备用”分组。
    fujian = ["%s,%s" % (n, u) for n, u in fujian_live]
    # 拼接：福建台（含福建能播台） → 央视-咪咕 → 咪咕-卫视 → 咪咕-影视 → 华视界 → 凤凰台 → 原 live.txt 其余内容
    lines = ["%s,#genre#" % PUTIAN_GROUP, ""]
    for name, url in putian:
        lines.append("%s,%s" % (name, url))
    # 福建能播的（fjxl.php 实时检测）放在福建台下面，不另设分组
    for l in fujian:
        lines.append(l)
    lines.append("")
    if migu:
        lines.append("%s,#genre#" % MIGU_GROUP)
        lines.append("")
        for name, url in migu:
            lines.append("%s,%s" % (name, url))
        lines.append("")
    if migu_weishi:
        lines.append("%s,#genre#" % MIGU_WEISHI_GROUP)
        lines.append("")
        for name, url in migu_weishi:
            lines.append("%s,%s" % (name, url))
        lines.append("")
    if migu_yingshi:
        lines.append("%s,#genre#" % MIGU_YINGSHI_GROUP)
        lines.append("")
        for name, url in migu_yingshi:
            lines.append("%s,%s" % (name, url))
        lines.append("")
    if chen168_migu:
        lines.append("%s,#genre#" % CHEN168_MIGU_GROUP)
        lines.append("")
        for name, url in chen168_migu:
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
    lines.extend(rest)
    merged = "\n".join(lines) + "\n"
    print("[OK] 静态源：%d 行；去掉旧莆田/凤凰条目 %d 条；新加福建台 %d 路（%s）；新加咪咕 %d 路（%s）；新加咪咕-卫视 %d 路（%s）；新加咪咕-影视 %d 路（%s）；新加凤凰 %d 路（%s）；福建能播 %d 路并入福建台（%s）；丢掉不能播的福建 OTT 备用地址"
          % (len(text.splitlines()), removed, len(putian), "、".join(n for n, _ in putian),
             len(migu), "、".join(n for n, _ in migu) or "无",
             len(migu_weishi), "、".join(n for n, _ in migu_weishi) or "无",
             len(migu_yingshi), "、".join(n for n, _ in migu_yingshi) or "无",
             len(phoenix), "、".join(n for n, _ in phoenix) or "无",
             len(fujian_live), "、".join(n for n, _ in fujian_live) or "无"), flush=True)
    # chen168咪咕 回看订阅 + 节目单（失败不影响 merged.txt）
    try:
        # 电视回看订阅用 H.265 高清版地址（有新鲜文件才换，没有回落 H.264）
        _h265 = dict(load_chen168_migu(CHEN168_MIGU_H265_FILE))
        _m3u_channels = [(n, _h265.get(n, u)) for n, u in chen168_migu]
        write_chen168_m3u(_m3u_channels)
        # 香色回看版 H.264（香色播放器解不了 H.265）
        write_chen168_m3u(chen168_migu, "chen168-migu-h264.m3u")
        write_chen168_epg(chen168_migu)
    except Exception as e:
        print("[提示] chen168 m3u/EPG 生成失败：%s" % e, flush=True)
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
