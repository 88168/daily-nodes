#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并 IPTV 播放列表：静态 live.txt + 动态莆田台（官方直连）+ 华视界中国组 + 凤凰台
- 莆田台从官方接口 mapi.ptbtv.com/api/v1/channel.php 实时取签名 HLS 地址
  （约 2 小时 45 分过期，须定时刷新；必须用 UA='node'，浏览器 UA 会被网宿拦截）
- 华视界中国组（51 台，CCTV1–17 + 33 个卫视）从 huashijie-china.m3u 读入
  （huashijie.py --dump 生成，地址是 live_resolve.php 解析地址，稳定不过期；
  文件不存在时跳过该分组，不影响合并）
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
- v7.11（2026-12-06）：两处修法。① 咪咕-卫视湖南/浙江只有声音：已证实
  HEVC 4K，原上游无 H.264 版；换网络频道组同款 H.264 直连（湖南 720p、
  浙江 1080p），只动咪咕-卫视分组。② 电影 10 台（周星驰等）香色播不了：
  302 链本机通，严格播放器模拟证实直连新路对“不跟 302 / 不更新 base”
  两种模型免疫；列表里 10 台改写成预取最终地址直连（读 movie-prefetch.txt），
  其余 11 台电影不动；Worker 侧 /live/movie-*.m3u8 另有改写直出（见 Worker）。
  分组与组名不变，.xbs 不用重导。
- v7.10（2026-12-06）：港澳台与港澳台电影合并成一组。用户 13:24 报香色里
  两组“重了”、港澳台电影分类显示“没有相关内容”、港澳台不能播。查实两点：
  ① v7.7 的 .xbs 里港澳台电影分类的 JSParser 是恒真式
  （group.indexOf('港澳台电影') < 0 || group.indexOf('港澳台电影') >= 0，
  永远 continue），该分类在香色里永远是空的——这是电影组“没有相关内容”
  的直接原因；② 港澳台 18 台的 hktw.php?id= 入口没有 .m3u8 后缀，
  香色/IJK 很可能不认（上游清单本身是好的，rthk31 实测 200/0.97s）。
  修法：merged.txt 与 live.txt 只留一个“💝🇨🇳 iptv港澳台”组，
  18 台直播 + 21 台电影 = 39 台；18 台直播改走稳定地址
  /live/hktw-<id>.m3u8（/港澳台/hktw.php 老路由保留作兜底）；
  合并脚本与 Worker 的自愈逻辑都按新结构来（港澳台组少于 39 台就补回
  并警告）。分组 11 组变 10 组，.xbs 必须重做重导（见 v7.10-说明.md）。
- v7.9（2026-12-06）：港澳台直播 18 台自愈——2026-12-05 13:14 live.txt
  提交 214b449b（"Update live.txt"）把该组 18 台删了（组内只剩凤凰 3 行 +
  电影 14 行），之后每次 Merge（含 #49）都从损坏的 live.txt 重建出空组。
  本版内置 18 台原样表（2026-12-05 11:28 版 live.txt，提交 cc6f53f1），
  合并时该组缺失/不全就自动补回并大声警告，不再静默丢台；同时交付
  live-v7.9-restored.txt（已补回 18 台的 live.txt），上传覆盖仓库 live.txt
  可把源头也修好。Worker 侧同款补回见 putian-worker-v7.9-stable.js。
- 输出 merged.txt（TXT 格式，与 live.txt 相同，电视直接用这一个地址）：
  开头是“福建台”分组（3 路官方直连 + 福建 PHP 能播的台，排最前面），接着是
  “央视-咪咕”分组（17 路），再接着是“央视卫视-华视界”分组（51 路），
  再接着是“凤凰台”分组（3 路），后面是 live.txt 的其余频道。
  其中旧的莆田条目（第三方中转 / 网页链接）和旧凤凰条目
  （过期签名 / fhx.php）已去掉，避免重复。
  v7.10：港澳台组与港澳台电影组合并为一个“💝🇨🇳 iptv港澳台”组（39 台），
  输出共 10 组（福建台、央视-咪咕、咪咕-卫视、咪咕-影视、央视卫视-华视界、
  凤凰台、港澳台、网络频道、福建移动频道、历年春晚）。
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
PUTIAN_GROUP = "💝🇨🇳 iptv福建台"  # v7.7：与 Worker 的 PUTIAN_GROUP 一致（用户 2026-12-06 08:30 要求改名，一个逗号；用户原消息里的 ,, 是笔误）
HSJ_FILE = "huashijie-china.m3u"
HSJ_GROUP = "央视卫视-华视界"
MIGU_FILE = "cctv-migu.txt"
MIGU_GROUP = "央视-咪咕"
MIGU_WEISHI_FILE = "migu-weishi.txt"  # v7.7 新增
MIGU_WEISHI_GROUP = "💝🇨🇳 iptv咪咕-卫视"  # v7.7 新增
MIGU_YINGSHI_FILE = "migu-yingshi.txt"  # v7.7 新增
MIGU_YINGSHI_GROUP = "💝🇨🇳 iptv咪咕-影视"  # v7.7 新增
# v7.7：39 台可播的稳定地址（CCTV2 除外）。列表里写稳定地址，不写直连签名
# 地址；签名由 Worker 每次播放现取（持久缓存 + 5 秒上限），地址永不过期，
# 老人连续看 3 小时以上也不会断。频道名 -> /live/<id>.m3u8 的 id。
STABLE_BASE = "https://putian.750319.xyz/live/"
STABLE_ID_BY_NAME = {
    "莆田一套": "pttv1", "莆田二套": "pttv2", "仙游电视台": "xytv",
    "海峡卫视": "haixia", "福建新闻": "fjxw", "福建旅游": "fjly",
    "凤凰资讯": "fhzx", "凤凰中文": "fhzw", "凤凰香港": "fhhk",
    "CCTV1": "migu-cctv1", "CCTV3": "migu-cctv3", "CCTV4": "migu-cctv4",
    "CCTV5": "migu-cctv5", "CCTV5+": "migu-cctv5p", "CCTV6": "migu-cctv6",
    "CCTV7": "migu-cctv7", "CCTV8": "migu-cctv8", "CCTV9": "migu-cctv9",
    "CCTV10": "migu-cctv10", "CCTV11": "migu-cctv11", "CCTV12": "migu-cctv12",
    "CCTV13": "migu-cctv13", "CCTV14": "migu-cctv14", "CCTV15": "migu-cctv15",
    "CCTV17": "migu-cctv17",
    "湖南卫视": "migu-hunan", "浙江卫视": "migu-zhejiang", "江苏卫视": "migu-jiangsu",
    "东方卫视": "migu-dongfang", "广东卫视": "migu-guangdong", "湖北卫视": "migu-hubei",
    "重庆卫视": "migu-chongqing", "天津卫视": "migu-tianjin", "陕西卫视": "migu-shanxi3",
    "西藏卫视": "migu-xizang", "贵州卫视": "migu-guizhou", "深圳卫视": "migu-shenzhen",
    "江西卫视": "migu-jiangxi", "CHC影迷电影": "migu-chcym",
}

# v7.11：咪咕-卫视里湖南/浙江是 HEVC 4K（3840x2160，2026-12-06 ffprobe
# 两次确认），香色播不出视频只有声音；原上游（芒果 hlsal-ldvt.qing.mgtv.com /
# 浙视 ali-xwl.cztv.com）没有 H.264 版（channel1080p/720p 均 404），必须换源。
# 换网络频道组同款 H.264 直连：湖南 720p、浙江 1080p（2026-12-06 实测：
# ffprobe H.264、ffmpeg -t 10 exit 0、跟跳转全程 10 次 0.43–0.64 秒全 200）。
# 入口本身无签名（302 到中继现签，最终地址 30 分钟一换），不会过期。
# 备选都验过不合适：华视界 resolve 要 9–11.5 秒（香色等不起），且解析出的
# ysp 地址 20 分钟内就 403；福建移动 ott 本机 20 秒连不上（可能仅限移动网内）。
# 只在咪咕-卫视分组里换（见 main 里 migu_weishi 的处理），华视界/网络频道/
# 福建移动里的同名台不动。4K HEVC 原地址见 v7.11-说明.md，不删上游信息。
WEISHI_H264_DIRECT = {
    "湖南卫视": "http://173.208.212.130:8181/720p/hnws.m3u8",
    "浙江卫视": "http://173.208.212.130:8181/720p/zjws.m3u8",
}
# v7.11：电影 10 台直连最终地址（见 apply_movie_direct）。预取文件
# movie-prefetch.txt 由 fetch_movie_all.py 每 30 分钟刷新，且 yml 里预取步
# 在合并步之前跑，所以合并时文件是最新的（同一次 workflow 内生成）。
MOVIE_PREFETCH_FILE = "movie-prefetch.txt"
MOVIE_PREFETCH_IDS = ("movie-lbcl", "movie-lbzrf", "movie-lbzxc", "movie-lblzy",
                      "movie-lbsswx", "movie-lbssdz", "movie-lbssxj", "movie-tvbsya",
                      "movie-chcjt", "movie-chcdz")


# v7.7 电影组（21 台；CHC影迷电影已在咪咕-影视组，天映 typd 已死，均不进组）
# v7.10：21 台电影不再单独成组，并进“💝🇨🇳 iptv港澳台”组（见 ensure_hktw_group），
# MOVIE_GROUP 常量删除；MOVIE_LIST 仍是电影 21 台的表。
MOVIE_LIST = [
    ("成龙", "movie-lbcl"), ("周润发", "movie-lbzrf"), ("周星驰", "movie-lbzxc"),
    ("林正英", "movie-lblzy"), ("邵氏1", "movie-lbsswx"), ("邵氏2", "movie-lbssdz"),
    ("邵氏3", "movie-lbssxj"), ("TVBS亚洲", "movie-tvbsya"),
    ("CHC家庭影院", "movie-chcjt"), ("CHC动作电影", "movie-chcdz"),
    ("龙华电影", "movie-lhdy"), ("龙华经典", "movie-lhjd"), ("龙华洋片", "movie-lhyp"),
    ("龙华戏剧", "movie-lhxj"), ("龙华日韩", "movie-lhrh"), ("龙华偶像", "movie-lhox"),
    ("龙华卡通", "movie-lhkt"), ("靖天映画", "movie-gtv-jtmovie"),
    ("靖天电影", "movie-gtv-jtfilm"), ("amc电影", "movie-gtv-amc"), ("经典电影", "movie-gtv-classic"),
]
OLD_MOVIE_NAMES = {"成龙", "周润发", "周星驰", "林正英", "邵氏1", "邵氏2", "邵氏3",
                   "TVBS亚洲", "CHC家庭影院", "CHC动作电影"}
OLD_MOVIE_URL_RE = re.compile(r"zbdq5|gslb/dsdqpub|107\.150\.60\.122/live/lb", re.I)


# v7.10：港澳台直播 18 台原样表（2026-12-05 11:28 版 live.txt，提交 cc6f53f1；
# 台名/id 与 v7.9 一字不差）。v7.9 时地址是 Worker 的 /港澳台/hktw.php 中继
# （v7.3 分片 302 做法，不走 InfinityFree）；v7.10 起改走稳定地址
# /live/hktw-<id>.m3u8（与其它 60 台稳定地址同一路由，分片 .ts 302，
# 入口带 .m3u8 后缀，香色/IJK 才认）。/港澳台/hktw.php 老路由在 Worker
# 里保留作兜底，不删。2026-12-05 13:14 live.txt 提交 214b449b 把这 18 行
# 删了，此后每次 Merge（含 #49）都从损坏的 live.txt 重建出空的港澳台组；
# 本表只在该组缺失/不全时补回，已有 18 台时一字不动。
# goodtv/goodtv2 不在表里（从未进过合并列表）。
# v7.10：18 台直播与 21 台电影并成一个“💝🇨🇳 iptv港澳台”组（39 台），
# 见 ensure_hktw_group；单独的“港澳台电影”分组不再输出。
HKTW_STABLE_BASE = "https://putian.750319.xyz/live/hktw-"
HKTW_LIVE_18 = [
    ("港台电视31", "rthk31"), ("港台电视32", "rthk32"),
    ("HOY TV", "hoy"), ("HOY资讯台", "hoy78"), ("NOW新闻台", "now"),
    ("TVB无线新闻", "wxxw"), ("无线新闻台", "wxxwt"), ("TVB娱乐新闻", "ylxw"),
    ("TVB1", "tvb1"), ("TVBPlus", "tvbp"), ("TVB星河", "tvbxh"), ("TVB亚洲武侠", "yzwx"),
    ("公视", "pts"), ("民视", "ftv"), ("台视", "ttv"), ("台视新闻", "ttvnews"),
    ("客家电视", "hakka"), ("美好生活电视", "bltv"),
]
HKTW_PHOENIX_IDS = {"fhzx", "fhzw", "fhhk"}


def _norm_group_name(header):
    """分组头归一化（与 insert_movie_group 同款去前缀）。"""
    g = header.split(",#genre#")[0].strip()
    for p in ("💝🇨🇳 iptv", "💝 ", "💝"):
        if g.startswith(p):
            g = g[len(p):]
            break
    return g.strip()


def is_old_movie(line):
    """旧的电影直连行（港澳台组里的 14 行）：按台名或 URL 特征认。
    注意：v7.10 的新电影行（稳定地址 /live/movie-*.m3u8）台名也在
    OLD_MOVIE_NAMES 里，调用方必须先排除稳定地址行再调本函数。"""
    s = line.strip()
    if not s or s.startswith("#") or ",#genre#" in s or "," not in s:
        return False
    name, url = s.split(",", 1)
    if name.strip() in OLD_MOVIE_NAMES:
        return True
    return bool(OLD_MOVIE_URL_RE.search(url))


def ensure_hktw_group(lines):
    """港澳台组自愈 + 电影并组（v7.10）：只留一个“💝🇨🇳 iptv港澳台”组，
    含 18 台直播（稳定 /live/hktw-<id>.m3u8）+ 21 台电影（稳定
    /live/movie-<id>.m3u8）= 39 台。做四件事：
    ① 旧的“港澳台电影”分组整段去掉，行按 MOVIE_LIST 并进港澳台组；
    ② 组里旧的 14 行电影直连地址去掉（is_old_movie；已是稳定地址的
       21 台电影行不受影响）；
    ③ 组里旧的 hktw.php?id= 地址改写成稳定地址；组里凤凰行去掉
       （凤凰台分组另有 3 台）；
    ④ 缺的直播/电影按内置表补回并打印警告；已有 39 台时一字不动。
    返回 (新列表, 动了几台, 组里原有直播几台, 组里原有电影几台)。"""
    # --- 第 1 步：去掉旧电影分组整段、旧电影直连行、港澳台组里的凤凰行 ---
    cleaned = []
    group = None
    folded_movie_group = False
    dropped_old_movie = 0
    dropped_phoenix = 0
    for line in lines:
        s = line.strip()
        if ",#genre#" in s:
            g = _norm_group_name(line)
            if g == "港澳台电影":
                folded_movie_group = True
                group = g
                continue
            group = g
            cleaned.append(line)
            continue
        if group == "港澳台电影":
            continue  # 旧电影组里的行整段去掉，后面按 MOVIE_LIST 重插
        if group == "港澳台" and is_old_phoenix(line):
            dropped_phoenix += 1
            continue
        if is_old_movie(line) and not re.search(r"/live/movie-[A-Za-z0-9-]+\.m3u8", line):
            dropped_old_movie += 1
            continue
        cleaned.append(line)
    lines = cleaned
    # --- 第 2 步：定位港澳台组，数现有的直播 id 与电影 sid ---
    hdr_idx = None
    end_idx = len(lines)
    for i, line in enumerate(lines):
        if ",#genre#" in line:
            if _norm_group_name(line) == "港澳台":
                hdr_idx = i
            elif hdr_idx is not None:
                end_idx = i
                break
    present_live = set()
    present_movie = set()
    unknown_rows = []
    if hdr_idx is not None:
        for line in lines[hdr_idx + 1:end_idx]:
            s = line.strip()
            if not s:
                continue
            m = re.search(r"/live/hktw-([A-Za-z0-9]+)\.m3u8", line)
            if m:
                present_live.add(m.group(1))
                continue
            m = re.search(r"hktw\.php\?id=([A-Za-z0-9]+)", line)
            if m and m.group(1) not in HKTW_PHOENIX_IDS:
                present_live.add(m.group(1))
                continue
            m = re.search(r"/live/(movie-[A-Za-z0-9-]+)\.m3u8", line)
            if m:
                present_movie.add(m.group(1))
                continue
            if ",#genre#" in line:
                continue
            unknown_rows.append(line)
    missing_live = [(n, i) for n, i in HKTW_LIVE_18 if i not in present_live]
    missing_movie = [(n, i) for n, i in MOVIE_LIST if i not in present_movie]
    fixed = len(missing_live) + len(missing_movie)
    # 旧 hktw.php 行要改写成稳定地址的台数（已在组里的 legacy 行）
    legacy_rows = 0
    if hdr_idx is not None:
        for line in lines[hdr_idx + 1:end_idx]:
            if re.search(r"hktw\.php\?id=([A-Za-z0-9]+)", line):
                legacy_rows += 1
    # --- 第 3 步：重建港澳台组内容（直播 18 表序 + 电影 21 表序 + 未知行原样保留） ---
    group_rows = ["%s,%s%s.m3u8" % (n, HKTW_STABLE_BASE, i) for n, i in HKTW_LIVE_18]
    group_rows += ["%s,%s%s.m3u8" % (n, STABLE_BASE, i) for n, i in MOVIE_LIST]
    group_rows += unknown_rows
    if hdr_idx is None:
        # 整组都没了：插到“网络频道”组前面，没有就追加到末尾
        at = None
        for i, line in enumerate(lines):
            if ",#genre#" in line and _norm_group_name(line) == "网络频道":
                at = i
                break
        if at is None:
            at = len(lines)
        group = ["%s,#genre#" % "💝🇨🇳 iptv港澳台", ""] + group_rows + [""]
        print("[警告] live.txt 里港澳台组整个缺失，已按 v7.10 内置表补回 39 台"
              "（18 直播 + 21 电影）；请检查 live.txt 是否又被覆盖"
              "（2026-12-05 13:14 那次就是这样丢的）", flush=True)
        return lines[:at] + group + lines[at:], len(missing_live) + len(missing_movie), 0, 0
    new_lines = lines[:hdr_idx + 1] + [""] + group_rows + [""] + lines[end_idx:]
    if fixed or legacy_rows or folded_movie_group or dropped_old_movie or dropped_phoenix:
        parts = []
        if folded_movie_group:
            parts.append("旧电影组已并入")
        if dropped_old_movie:
            parts.append("去掉 %d 行旧电影直连地址" % dropped_old_movie)
        if dropped_phoenix:
            parts.append("去掉 %d 行凤凰行（凤凰台分组另有 3 台）" % dropped_phoenix)
        if legacy_rows:
            parts.append("改写 %d 行 hktw.php 为稳定地址" % legacy_rows)
        print("[警告] 港澳台组已按 v7.10 合并：直播 %d/18、电影 %d/21"
              "（补回 %d 台直播、%d 台电影%s）"
              % (len(present_live), len(present_movie),
                 len(missing_live), len(missing_movie),
                 "；" + "；".join(parts) if parts else ""),
              flush=True)
    return new_lines, fixed, len(present_live), len(present_movie)


def stable_url(name, url):
    """在稳定表里的台，改写成 Worker 稳定地址；不在表里的原样返回。"""
    sid = STABLE_ID_BY_NAME.get(name)
    return STABLE_BASE + sid + ".m3u8" if sid else url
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


def load_migu(path):
    """读咪咕列表（fetch_migu_all.py 生成），返回 [(频道名, 稳定地址)]。
    v7.7：CCTV2 过滤掉（中继给的 wsTime 出生即过期，现取现 403）；在稳定
    表里的台改写成 Worker 稳定地址，不在表里的原样返回。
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
            if name == "CCTV2":
                continue  # v7.7：CCTV2 出生即过期，列表里排除
            if name and url.startswith("http"):
                out.append((name, stable_url(name, url)))
    print("[OK] 咪咕：%d 台（%s）" % (len(out), path), flush=True)
    return out


def load_movie_prefetch(path=MOVIE_PREFETCH_FILE):
    """读电影预取文件，返回 {stable-id: 最终签名地址}。文件缺失、行太旧
    （生成超过 1 小时）时返回 {}（调用方保留稳定地址，不报错，合并继续）。
    注意：Worker 的 fetchMoviePrefetchUrl 另有 40 分钟上限；这里放宽到
    1 小时——超过 1 小时的旧行宁可不要，也别把死地址写进列表。"""
    out = {}
    if not os.path.exists(path):
        print("[提示] 没有 %s，电影 10 台保留稳定地址" % path, flush=True)
        return out
    now = int(time.time())
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for raw in f:
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(",", 2)
                if len(parts) != 3:
                    continue
                sid, url, gen = parts[0].strip(), parts[1].strip(), parts[2].strip()
                if sid not in MOVIE_PREFETCH_IDS or not url.startswith("http"):
                    continue
                try:
                    gen = int(gen)
                except ValueError:
                    continue
                if now - gen > 3600:
                    continue
                out[sid] = url
    except OSError as e:
        print("[提示] 读 %s 失败（%s），电影 10 台保留稳定地址" % (path, e), flush=True)
        return {}
    print("[OK] 电影预取：%d/10 台可用（%s）" % (len(out), path), flush=True)
    return out


def apply_movie_direct(lines, prefetch):
    """v7.11：电影 10 台在列表里改写成直连最终地址（去掉 Worker 302 这一跳）。
    严格播放器模拟（v7.11-work/strict-player.mjs）证实：不跟 302、或跳转后
    不更新 base URL 的模型在 302 旧路下失败，在直连新路下通过；对照组
    （咪咕湖南 302）在同样严格的模型下也失败，说明模型比香色严格——
    直连的意义是“对这两种故障模式免疫”，不是断言香色就是这么坏的。
    只换 /live/movie-<id>.m3u8 形式的行（10 台预取电影），其余 11 台电影
    （龙华/靖天系）仍走稳定地址；预取里没有的行保留稳定地址。
    返回 (新行, 换了几台)。"""
    if not prefetch:
        return lines, 0
    swapped = 0
    out = []
    for line in lines:
        m = re.search(r"/live/(movie-[A-Za-z0-9-]+)\.m3u8", line)
        if m and m.group(1) in prefetch and "," in line:
            name = line.split(",", 1)[0]
            out.append("%s,%s" % (name, prefetch[m.group(1)]))
            swapped += 1
        else:
            out.append(line)
    return out, swapped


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
    # 咪咕 16 台可播（CCTV2 除外；有文件才加，没有就跳过，不影响合并）
    migu = load_migu(MIGU_FILE)
    # v7.7 新增：咪咕-卫视 13 台、咪咕-影视 1 台
    migu_weishi = load_migu(MIGU_WEISHI_FILE)
    # v7.11：湖南/浙江 HEVC 4K 换 H.264 直连（只动咪咕-卫视分组）
    migu_weishi = [(n, WEISHI_H264_DIRECT.get(n, u)) for n, u in migu_weishi]
    migu_yingshi = load_migu(MIGU_YINGSHI_FILE)
    # 华视界 51 台（有文件才加，没有就跳过，不影响合并）
    hsj = load_huashijie(HSJ_FILE)
    # 凤凰 3 台（实时签名，失败就跳过，不影响合并）
    phoenix = fresh_phoenix()
    # 福建 3 台实时（fjxl.php，海峡/旅游/新闻，失败就跳过）
    fujian_live = fresh_fujian_live()
    # v7.7：莆田 3 台、福建能播台、凤凰 3 台也改写成稳定地址（签名由 Worker
    # 每次播放现取，列表里的地址永不过期）；forbid 垫片的台本来就没进列表。
    putian = [(n, stable_url(n, u)) for n, u in putian]
    fujian_live = [(n, stable_url(n, u)) for n, u in fujian_live]
    phoenix = [(n, stable_url(n, u)) for n, u in phoenix]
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
    # v7.7 拼接：福建台（含福建能播台） → 央视-咪咕 → 咪咕-卫视 → 咪咕-影视 → 华视界 → 凤凰台 → 原 live.txt 其余内容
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
    # v7.10：港澳台组自愈 + 电影并组（一次调用）：只留一个港澳台组 39 台
    # （18 直播稳定地址 + 21 电影稳定地址）；旧电影分组、旧直连地址、
    # hktw.php 旧地址都在这里一次归一化
    lines, _hktw_fixed, _hktw_had_live, _hktw_had_movie = ensure_hktw_group(lines)
    # v7.11：电影 10 台改直连最终地址（预取文件是同一次 workflow 刚刷新的）
    _movie_prefetch = load_movie_prefetch()
    lines, _movie_swapped = apply_movie_direct(lines, _movie_prefetch)
    if _movie_swapped:
        print("[OK] 电影直连：%d/10 台改写成最终地址" % _movie_swapped, flush=True)
    merged = "\n".join(lines) + "\n"
    print("[OK] 静态源：%d 行；去掉旧莆田/凤凰条目 %d 条；新加福建台 %d 路（%s）；新加咪咕 %d 路（%s）；新加咪咕-卫视 %d 路（%s）；新加咪咕-影视 %d 路（%s）；新加凤凰 %d 路（%s）；福建能播 %d 路并入福建台（%s）；丢掉不能播的福建 OTT 备用地址；港澳台组 39 台（18 直播 + 21 电影，稳定地址，v7.10 合并）"
          % (len(text.splitlines()), removed, len(putian), "、".join(n for n, _ in putian),
             len(migu), "、".join(n for n, _ in migu) or "无",
             len(migu_weishi), "、".join(n for n, _ in migu_weishi) or "无",
             len(migu_yingshi), "、".join(n for n, _ in migu_yingshi) or "无",
             len(phoenix), "、".join(n for n, _ in phoenix) or "无",
             len(fujian_live), "、".join(n for n, _ in fujian_live) or "无"), flush=True)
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
