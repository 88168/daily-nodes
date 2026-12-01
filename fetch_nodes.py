#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日低延迟节点订阅抓取 + 真实代理实测 + Base64 + QQ 邮箱发送  (v5)
====================================================================
v2 相对 v1 的关键改动:
  v1 只测 TCP 连接是否通, 结果是 Cloudflare 前置的 vmess 节点
  (add 是 104.16/172.67 等 Cloudflare IP, 端口 443) 全部“通过”,
  因为 Cloudflare 边缘永远接受 TCP, 但背后的 Worker/UUID 早已失效,
  所以发出的 100 个节点没有一个能真正代理。
  v2 改为用 sing-box 做端到端实测: 把每个候选节点配成 sing-box
  的 outbound, 真正经它去抓 https://www.google.com/generate_204,
  拿到 HTTP 响应才算有效, 并按实测耗时排序取前 100 个。
  TCP 测速只保留为廉价预筛 (筛掉服务器根本不通的)。
  v3 相对 v2 的关键改动 (2026-11-29 用户反馈: 100 个里只有 4 个真正能用,
  v2nodes.com 的 23 个基本全死):
  (a) 只抓一个空 204 响应太容易通过 —— 慢/假节点也能在 6 秒内拿到 204,
      但实际用 (Telegram/看视频) 根本跑不动。v3 在 204 通过后再经同一节点
      下一个 1MB 文件 (Cloudflare 测速地址), 要求速度 >= 100 KB/s 才算有效,
      并按下载耗时排序 (越快越靠前)。
  (b) 名字里含 v2nodes 的节点直接跳过 (用户实测基本全死, 占 100 个里的 23 个)。
      关键词可用环境变量 BLOCKED_NAME_KEYWORDS 改, 逗号分隔。
  v5 相对 v4.1 的关键改动 (2026-11-29 用户反馈: 100 个里只有 1 个真正能用):
  诊断当前订阅: 100 个里 94 个在美国/英国 (US 41 + GB 38 + CA 8 + FR 6),
  亚太 (香港/日本/新加坡/台湾/韩国) 0 个。节点从 GitHub 测着快 (GitHub 在美国),
  但从国内用全被墙/绕路, 所以只有 1 个能用。根因不是源不好, 是排序只看
  GitHub 测速、没看地区。
  (a) 地区优先: 从节点名字解析地区 (旗帜/国家代码/中文名), 亚太节点
      (HK/JP/SG/TW/KR/MO/MY/TH/VN/ID/PH/IN) 优先测试、优先入选, 排序按
      (地区层级, 下载耗时) 而非只按耗时。亚太不够时再补其他地区。
  (b) 测试地址加入 Telegram (api.telegram.org): 节点须能连 Telegram +
      Gemini + Grok + ChatGPT 四个服务才算有效。
  v4.1 相对 v4 的小改动 (2026-11-29 用户说明常用 AI: Gemini 最多, Grok 其次,
  ChatGPT 偶尔): AI 测试地址加入 Grok (xAI api.x.ai/v1/models)。
  v4 相对 v3 的关键改动 (2026-11-29 用户要求: 再加一层 AI 可达性):
  在 204 + 1MB 下载测速都通过后, 再经同一节点去连 AI 服务
  (默认 Gemini API + OpenAI API, 无 key 时返回 4xx 即算通;
  响应里含地区不支持字样则视为被挡)。只有三步全过才算有效,
  这样出来的节点既能跑数据、又能连 Gemini/ChatGPT 等 AI。

流程:
  1. 从多个公开免费节点订阅源抓取节点链接
     (vmess / vless / trojan / ss / hysteria2 / tuic;
      ssr / hysteria v1 sing-box 不支持, 跳过)
  2. 去重 (按链接全文, 再按 host:port)
  3. TCP 预筛 (快速去掉服务器不通的)
  4. sing-box 端到端实测 (分批, 够 100 个有效即停)
  5. 生成两个文件:
       nodes.txt          明文节点列表 (每行一个链接, 仅供查看)
       subscription.txt   Base64 订阅文件 (可直接粘贴到 QX/Clash 等客户端做订阅)
  6. 用 QQ 邮箱 SMTP 把 Base64 订阅文件作为附件发到指定邮箱

依赖:
  sing-box 可执行文件 (GitHub Actions 工作流里自动安装)。
  若本机找不到 sing-box, 脚本会回退到 v1 的纯 TCP 排序
  并在邮件里明确标注“未验证”。

运行方式:
  本地测试(不发邮件, 需 sing-box 在 PATH):
      DRY_RUN=1 python3 fetch_nodes.py
  本地真实发送:
      QQ_SMTP_CODE=你的QQ邮箱授权码 python3 fetch_nodes.py

环境变量:
  QQ_SMTP_CODE   QQ 邮箱 SMTP 授权码 (必填, 不是 QQ 密码; QQ邮箱设置里生成)
  SMTP_USER      发件邮箱, 默认 858931168@qq.com
  SMTP_TO        收件邮箱, 默认 chen168@live.com
  TARGET_COUNT   要保留的节点数, 默认 100
  MAX_LATENCY_MS TCP 预筛延迟上限(毫秒), 默认 3000
  CONNECT_TIMEOUT 单个节点 TCP 连接超时(秒), 默认 3.0
  SING_BOX       sing-box 可执行文件路径, 默认自动找
  TEST_URL       代理实测用的目标 URL, 默认 https://www.google.com/generate_204
  PROXY_TIMEOUT  单个节点代理实测超时(秒), 默认 6.0
  PROXY_WORKERS  并发实测进程数, 默认 30
  MAX_PROXY_CANDIDATES 最多实测多少个候选节点, 默认 2500
  PROXY_BATCH_SIZE 每批实测多少个, 默认 200
  SPEED_URL      下载测速地址, 默认 https://speed.cloudflare.com/__down?bytes=1000000
  SPEED_BYTES    下载测速字节数, 默认 1000000 (1MB)
  SPEED_TIMEOUT  下载测速超时(秒), 默认 15
  MIN_SPEED_KBPS 下载测速最低速度(KB/s), 默认 100; 设为 0 跳过下载测速 (只测 204)
  BLOCKED_NAME_KEYWORDS 名字屏蔽关键词(逗号分隔), 默认 v2nodes
  AI_TEST_URLS   服务可达性测试地址(逗号分隔), 默认 Telegram + Gemini API + Grok API + OpenAI API; 设为空跳过该测试
  AI_TIMEOUT     单个 AI 地址测试超时(秒), 默认 6
  DRY_RUN        设为 1 时只生成文件、不发邮件 (用于测试)

注意:
  - 延迟是在运行本脚本的机器上测的 (GitHub Actions 的服务器在境外),
    主要作用是筛掉死节点; 具体到你手机上的快慢还受当地网络影响,
    排名仅供参考。免费公开节点质量参差、每天会变, 建议每天更新订阅。
"""
import base64
import concurrent.futures
import json
import os
import re
import shutil
import smtplib
import socket
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime, timezone, timedelta
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from urllib.parse import unquote, urlparse, parse_qs
from urllib.request import Request, urlopen

# ================================================================ v6.2 (2026-12-01)
# v6 跑完 92 个只有 1 个能用，v6.1 对齐 QX 后用户又报 96 个一个也不行，
# 用户判断“应该是源问题”。拉取当前订阅实测证实：100 个里美国 47 + 地区
# 未知 45，可辨认的亚太只有 6 个；协议只有 ss/vmess/vless，Hysteria2
# 一个都没有；25 个节点挤在 19999 这个非标准端口。v6 的“已验证聚合源”
# 是从它们自己的位置（美/欧/伊朗）验证的，节点是为它们的用户优化的，
# 不是为中国用户。v6.2 改用亚太分地区源 + 协议优先：
# (a) Au1rxx 通用版改分地区亚太五地（JP/SG/HK/KR/TW，335 个）；
# (b) 新增 NodesRadar 分地区五地（533 个，Hysteria2 91 个，新加坡实测）；
# (c) 新增 NodeHub 中文站（291 个，Hysteria2 65 个）；
# (d) 新增 freevpnkeys Hysteria2 专线（30 个全是 Hysteria2）；
# (e) 排序改为（地区，协议，延迟）：Hysteria2/TUIC（UDP 抗封锁）优先，
# 其次 VLESS/Trojan，最后 VMess/SS。
# 保留 v6.1 的 Apple 检查与 v6 的 APAC 排序修复。
# 诚实说明：源改成亚太+Hysteria2 优先后，从国内可用的概率应明显提高，
# 但 GitHub 美国测仍不能保证国内能用；最终仍以用户手机实测为准。
# 若 v6.2 仍是个位数可用，说明免费源这条路已到头，应转 Windows 本地测试
# 或直接用 Oracle Hysteria2 主力 + 付费机场试用节点。
# ================================================================
# ================================================================ v6.1 (2026-12-01)
# v6 跑完 92 个只有 1 个能用，用户指出 QX 测节点用的地址是
# www.apple.com/generate_204（其 QX 配置 icloud____.conf 第 15 行
# server_check_url=http://www.apple.com/generate_204），而脚本一直用
# Google generate_204。两者不一致：能通 Google 的节点未必能通 Apple，
# 进了 QX 会被判不可用。v6.1 在 Google 204 之后加一道 Apple 检查，
# 节点须同时收到 Google 与 Apple 的响应才算有效。
# 注意：www.apple.com/generate_204 现在回 301（HTTP）/ 404（HTTPS），不是 204，
# QX 只测延迟不要求 204，故这里只要求“收到响应”（拿到状态码），不要求 2xx。
# 诚实说明：这只是测试口径对齐，不能解决 1/92 的根本问题——根本问题是
# GitHub 在美国测，从国内看很多节点被墙。真正能破局的是在国内（用户电脑）
# 跑测试，见 v6 README 末尾。
# ================================================================
# ================================================================ v6 (2026-12-01)
# 升级原因：v5 只有 1/100 能用。根因是源的质量，不是测试：
# 旧源多为未验证的原始聚合（尤其 SSAggregator ~5000 个，多为美英死节点），
# GitHub 测得通的节点，从国内看很多是墙/绕路。v6 改用 5 个“已验证聚合源”
# （维护方已用真机实测过，见 SOURCES 注释），这些源本身就从 Telegram 频道
# 等处聚合（故不另爬 Telegram：t.me/s/ 页面实测提不到直链，节点多在图片里，
# 而聚合源已把 Telegram 的节点收进来并测过）。
# 另修 v5 的 APAC 排序 bug：先按（地区，延迟）排再截断，保证亚太节点优先被测。
# 其余逻辑与 v5 相同：APAC 优先、1MB 测速、Telegram+Gemini+Grok+ChatGPT 四项全过。
# ================================================================
# ---------------------------------------------------------------- 配置
SOURCES = [
    # (名称, 订阅地址)
    # --- v6 新增：已验证聚合源（维护方已实测，节点质量远高于原始聚合）---
    # 0xRadikal: 每 15 分钟更新，真机三轮实测，top100 按延迟排序
    ("0xRadikal/top100", "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/top100.txt"),
    # morpheusadam: 仅收录评分 85+ 的源，每个节点都开过真实 TLS 隧道，2000 个
    ("morpheusadam/best", "https://raw.githubusercontent.com/morpheusadam/v2ray-config/main/subs/bundles/best.txt"),
    # Au1rxx 分地区亚太订阅 (v6.2): 通用版 1584 个里多为美国节点，
    # 改用 by-country 子目录的亚太五地（JP/SG/HK/KR/TW），只进亚太节点。
    ("Au1rxx/JP", "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-JP.txt"),
    ("Au1rxx/SG", "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-SG.txt"),
    ("Au1rxx/HK", "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-HK.txt"),
    ("Au1rxx/KR", "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-KR.txt"),
    ("Au1rxx/TW", "https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-TW.txt"),
    # NodesRadar (v6.2 新增): 从德国和新加坡两地每 6 小时实测，分地区订阅；
    # 亚太五地 533 个，Hysteria2 占 91 个（香港 33、台湾 22、韩国 26）。
    ("NodesRadar/JP", "https://radarhub.top/by-country/japan.txt"),
    ("NodesRadar/HK", "https://radarhub.top/by-country/hong-kong.txt"),
    ("NodesRadar/SG", "https://radarhub.top/by-country/singapore.txt"),
    ("NodesRadar/KR", "https://radarhub.top/by-country/south-korea.txt"),
    ("NodesRadar/TW", "https://radarhub.top/by-country/taiwan.txt"),
    # NodeHub (v6.2 新增): 中文站，每 2 小时检测，291 个，Hysteria2 65 个。
    ("NodeHub/general", "https://crazygeeky.com/sub/base64.txt"),
    # freevpnkeys Hysteria2 (v6.2 新增): 30 个全是 Hysteria2，含港新节点，端口多为 443。
    ("freevpnkeys/hysteria2", "https://freevpnkeys.com/sub/protocol/hysteria2"),
    # MetaFetch: 7 源聚合（含 0xRadikal、Pawdroid 等），每日实测
    ("MetaFetch/list", "https://raw.githubusercontent.com/lanzm/MetaFetch/master/list.b64"),
    # free18: 每日刷新，第三方每天核验 3 次（378 个：vless 217 / ss 116 / vmess 25）
    ("free18/v2ray", "https://raw.githubusercontent.com/free18/v2ray/refs/heads/main/v.txt"),
    # --- v5 保留的源（小而稳）---
    ("Pawdroid/Free-servers", "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub"),
    ("freefq/free", "https://raw.githubusercontent.com/freefq/free/master/v2"),
    ("ermaozi/get_subscribe", "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt"),
    ("w1770946466/Auto_proxy", "https://raw.githubusercontent.com/w1770946466/Auto_proxy/main/Long_term_subscription1"),
    # 已移除 (v6)：mahdibland/SSAggregator —— 量最大（~5000）但质量最差，
    # 是 v2nodes  junk 的主要来源，且多为美英死节点；新源已覆盖其有效部分。
]

PROTO_RE = re.compile(
    r"(?:vmess|vless|trojan|ss|ssr|hysteria2|tuic|hysteria)://[^\s\"'<>]+"
)

SMTP_HOST = "smtp.qq.com"
SMTP_PORT = 465  # SSL

SMTP_USER = os.environ.get("SMTP_USER", "858931168@qq.com")
SMTP_TO = os.environ.get("SMTP_TO", "chen168@live.com")
QQ_SMTP_CODE = os.environ.get("QQ_SMTP_CODE", "")
TARGET_COUNT = int(os.environ.get("TARGET_COUNT", "100"))
MAX_LATENCY_MS = int(os.environ.get("MAX_LATENCY_MS", "3000"))
CONNECT_TIMEOUT = float(os.environ.get("CONNECT_TIMEOUT", "3"))
DRY_RUN = os.environ.get("DRY_RUN", "") == "1"

TEST_URL = os.environ.get("TEST_URL", "https://www.google.com/generate_204")
# v6.1: QX 对齐 —— 用户的 QX 配置 (icloud____.conf 第 15 行) 用
# server_check_url=http://www.apple.com/generate_204 测节点。
# QX 用 HEAD 方法，只要收到任何 HTTP 响应就算通（只测延迟，不要求 204）。
# 注意 www.apple.com/generate_204 现在回 301（HTTP）/ 404（HTTPS），不是 204，
# 所以下面的 Apple 检查只要求“收到响应”，不要求 2xx。
QX_CHECK_URL = os.environ.get("QX_CHECK_URL", "http://www.apple.com/generate_204")
PROXY_TIMEOUT = float(os.environ.get("PROXY_TIMEOUT", "6"))
PROXY_WORKERS = int(os.environ.get("PROXY_WORKERS", "30"))
MAX_PROXY_CANDIDATES = int(os.environ.get("MAX_PROXY_CANDIDATES", "3000"))
PROXY_BATCH_SIZE = int(os.environ.get("PROXY_BATCH_SIZE", "200"))
# v3: 下载测速 (204 空响应太容易过, 必须真下 1MB 验速度)
SPEED_URL = os.environ.get("SPEED_URL", "https://speed.cloudflare.com/__down?bytes=1000000")
SPEED_BYTES = int(os.environ.get("SPEED_BYTES", "1000000"))
SPEED_TIMEOUT = float(os.environ.get("SPEED_TIMEOUT", "15"))
MIN_SPEED_KBPS = float(os.environ.get("MIN_SPEED_KBPS", "100"))
# v3: 名字含这些关键词的节点直接跳过 (逗号分隔, 不区分大小写)
BLOCKED_NAME_KEYWORDS = [k.strip().lower() for k in os.environ.get("BLOCKED_NAME_KEYWORDS", "v2nodes").split(",") if k.strip()]
# v4: AI 可达性测试 (逗号分隔; 无 key 时返回 4xx 即算通; 设为空则跳过 AI 测试)
AI_TEST_URLS = [u.strip() for u in os.environ.get(
    "AI_TEST_URLS",
    "https://api.telegram.org/,https://generativelanguage.googleapis.com/v1beta/models,https://api.x.ai/v1/models,https://api.openai.com/v1/models",
).split(",") if u.strip()]
AI_TIMEOUT = float(os.environ.get("AI_TIMEOUT", "6"))
# 响应里出现这些词说明该地区不支持该 AI 服务, 视为被挡
AI_BLOCK_WORDS = ("location is not supported", "not supported for the api",
                  "unsupported region", "not available in your country")

OUT_PLAIN = "nodes.txt"
OUT_B64 = "subscription.txt"

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# sing-box 支持实测的协议 (ssr / hysteria v1 不支持, 跳过)
TESTABLE = {"vmess", "vless", "trojan", "ss", "shadowsocks", "hysteria2", "tuic"}


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def name_blocked(name):
    """名字里含屏蔽关键词 (如 v2nodes) 的节点直接跳过。"""
    low = (name or "").lower()
    return any(kw in low for kw in BLOCKED_NAME_KEYWORDS)


# v5: 地区分层 —— 亚太节点离中国近、路由好, 从国内用最稳, 优先。
# 从节点名字解析地区 (旗帜 emoji / 国家代码 / 中文名)。
ASIA_FLAGS = ("🇭🇰", "🇯🇵", "🇸🇬", "🇹🇼", "🇰🇷", "🇲🇴", "🇲🇾", "🇹🇭", "🇻🇳", "🇮🇩", "🇵🇭", "🇮🇳")
ASIA_CODES = ("HK", "JP", "SG", "TW", "KR", "MO", "MY", "TH", "VN", "ID", "PH", "IN", "CN")
ASIA_NAMES = ("香港", "日本", "新加坡", "台湾", "韩国", "澳门", "马来西亚", "泰国", "越南", "印尼", "菲律宾", "印度", "中国")


def region_tier(name):
    """节点名字里的地区 -> 0=亚太(优先), 1=其他。名字无地区信息时按 1 处理。"""
    nm = name or ""
    for flag in ASIA_FLAGS:
        if flag in nm:
            return 0
    up = nm.upper()
    for code in ASIA_CODES:
        if re.search(rf"(?<![A-Z]){code}(?![A-Z])", up):
            return 0
    for cn in ASIA_NAMES:
        if cn in nm:
            return 0
    return 1


# v6.2: 协议分层 —— Hysteria2/TUIC 走 UDP+QUIC，最难被墙识别，优先；
# VLESS/Trojan 走 TCP+TLS，次之；VMess/SS 最容易被识别，靠后。
def proto_tier(link):
    proto = (link or "").split("://", 1)[0].lower()
    if proto in ("hysteria2", "tuic", "hysteria"):
        return 0
    if proto in ("vless", "trojan"):
        return 1
    return 2


# ---------------------------------------------------------------- 找 sing-box
def find_singbox():
    env = os.environ.get("SING_BOX", "")
    if env and os.path.isfile(env) and os.access(env, os.X_OK):
        return env
    for cand in ("./sing-box", "./sing-box/sing-box"):
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    found = shutil.which("sing-box")
    if found:
        return found
    return None


SING_BOX = find_singbox()


# ---------------------------------------------------------------- 抓取与解析
def fetch_url(url, timeout=25):
    req = Request(url, headers=UA)
    with urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def decode_maybe_b64(data: bytes) -> str:
    """订阅源可能是明文链接列表, 也可能是整段 Base64, 都处理。"""
    txt = data.decode("utf-8", errors="ignore").strip()
    if not txt:
        return ""
    if "://" in txt:
        return txt
    compact = re.sub(r"\s+", "", txt)
    try:
        pad = (-len(compact)) % 4
        return base64.urlsafe_b64decode(compact + "=" * pad).decode("utf-8", errors="ignore")
    except Exception:
        return txt


def fetch_all_sources():
    """返回去重后的节点链接列表。"""
    all_links = []
    for name, url in SOURCES:
        try:
            status, raw = fetch_url(url)
            text = decode_maybe_b64(raw)
            links = PROTO_RE.findall(text)
            all_links.extend(links)
            log(f"源 {name}: HTTP {status}, {len(links)} 个节点")
        except Exception as e:
            log(f"源 {name}: 抓取失败 ({type(e).__name__}: {e}), 跳过")
    seen = set()
    uniq = []
    for l in all_links:
        if l not in seen:
            seen.add(l)
            uniq.append(l)
    log(f"合计 {len(all_links)} 个, 去重后 {len(uniq)} 个")
    return uniq


# ---------------------------------------------------------------- 解析 host:port (TCP 预筛用)
def b64_json_decode(s):
    pad = (-len(s)) % 4
    raw = base64.urlsafe_b64decode(s + "=" * pad)
    return json.loads(raw.decode("utf-8", errors="ignore"))


def parse_host_port(link):
    """解析节点链接, 返回 (host, port, name)。解析失败返回 None。"""
    try:
        if link.startswith("vmess://"):
            d = b64_json_decode(link[8:].split("#")[0].strip())
            host = (d.get("add") or "").strip()
            port = int(d.get("port") or 0)
            name = d.get("ps") or ""
            if host and port:
                return host, port, name
            return None
        if link.startswith("ssr://"):
            raw = base64.urlsafe_b64decode(
                link[6:].split("#")[0].strip() + "=="
            ).decode("utf-8", errors="ignore")
            parts = raw.split(":")
            if len(parts) >= 2:
                return parts[0], int(parts[1]), ""
            return None
        if link.startswith("ss://"):
            return parse_ss(link)
        body = link.split("#", 1)[0]
        name = unquote(link.split("#", 1)[1]) if "#" in link else ""
        rest = body.split("://", 1)[1]
        if "@" in rest:
            rest = rest.rsplit("@", 1)[1]
        rest = re.split(r"[/?]", rest, 1)[0]
        host, port = split_host_port(rest)
        if host and port:
            return host, port, name
        return None
    except Exception:
        return None


def parse_ss(link):
    body = link[5:]
    name = unquote(link.split("#", 1)[1]) if "#" in link else ""
    main = body.split("#", 1)[0].strip()
    try:
        if "@" not in main:
            dec = base64.urlsafe_b64decode(main + "=" * ((-len(main)) % 4)).decode(
                "utf-8", errors="ignore"
            )
            main = dec
        else:
            user_b64, _, hostport = main.rpartition("@")
            try:
                dec = base64.urlsafe_b64decode(
                    user_b64 + "=" * ((-len(user_b64)) % 4)
                ).decode("utf-8", errors="ignore")
                if "@" not in dec:
                    main = dec + "@" + hostport
                else:
                    main = dec
            except Exception:
                pass
        if "@" in main:
            _, _, hostport = main.rpartition("@")
        else:
            hostport = main
        hostport = re.split(r"[/?]", hostport, 1)[0]
        host, port = split_host_port(hostport)
        if host and port:
            return host, port, name
    except Exception:
        pass
    return None


def split_host_port(s):
    """处理 host:port, 含 IPv6 [::1]:port。返回 (host, port) 或 (None, None)。"""
    s = s.strip()
    if not s:
        return None, None
    if s.startswith("["):
        m = re.match(r"\[([^\]]+)\]:(\d+)", s)
        if m:
            return m.group(1), int(m.group(2))
        return None, None
    if s.count(":") == 1:
        h, p = s.split(":")
        try:
            return h, int(p)
        except ValueError:
            return None, None
    if s.count(":") > 1:
        # 无括号 IPv6, 如 2001:db8::1:22000 -> host=2001:db8::1, port=22000
        h, _, p = s.rpartition(":")
        if p.isdigit() and h:
            return h, int(p)
        return None, None
    return None, None


# ---------------------------------------------------------------- TCP 预筛
def tcp_latency(host, port, timeout=CONNECT_TIMEOUT):
    """TCP 连接延迟 (毫秒)。失败返回 None。"""
    try:
        t0 = time.monotonic()
        with socket.create_connection((host, port), timeout=timeout):
            return (time.monotonic() - t0) * 1000.0
    except Exception:
        return None


def tcp_prefilter(parsed):
    """parsed: [(link, host, port, name)]。
    返回按 TCP 延迟排好序的 [(tcp_ms, link, host, port, name)]。"""
    seen_hp = set()
    uniq = []
    for item in parsed:
        hp = (item[1].lower(), item[2])
        if hp in seen_hp:
            continue
        seen_hp.add(hp)
        uniq.append(item)
    log(f"按 host:port 去重后待测 {len(uniq)} 个")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=200) as ex:
        futs = {
            ex.submit(tcp_latency, host, port): (link, host, port, name)
            for link, host, port, name in uniq
        }
        for fut in concurrent.futures.as_completed(futs):
            link, host, port, name = futs[fut]
            ms = fut.result()
            if ms is not None and ms <= MAX_LATENCY_MS:
                results.append((ms, link, host, port, name))
    results.sort(key=lambda x: x[0])
    log(f"TCP 预筛完成: {len(results)} 个可达且延迟 ≤{MAX_LATENCY_MS}ms")
    return results


# ---------------------------------------------------------------- 节点 -> sing-box outbound
def _tls_block(server_name, insecure=True, alpn=None, fp=None, reality=None):
    tls = {"enabled": True, "server_name": server_name, "insecure": insecure}
    if alpn:
        tls["alpn"] = [a.strip() for a in alpn.split(",") if a.strip()]
    if fp:
        tls["utls"] = {"enabled": True, "fingerprint": fp}
    if reality:
        tls["reality"] = reality
    return tls


def _transport_block(net, type_, host, path, service_name=None):
    """net: ws/grpc/h2/tcp/kcp ; type_: none/http 等。返回 transport dict 或 None。"""
    net = (net or "").lower()
    type_ = (type_ or "").lower()
    if net == "ws":
        t = {"type": "ws", "path": path or "/"}
        if host:
            t["headers"] = {"Host": host}
        return t
    if net == "grpc":
        return {"type": "grpc", "service_name": service_name or path or ""}
    if net == "h2" or (net == "tcp" and type_ == "http"):
        t = {"type": "http", "path": path or "/"}
        if host:
            t["host"] = [host]
        return t
    return None


def _split_params(link):
    """返回 (scheme, user, password, host, port, query_dict, name)。
    手动解析 authority, 兼容无括号 IPv6 (urlparse 会抛 ValueError)。"""
    scheme = link.split("://", 1)[0].lower()
    rest = link.split("://", 1)[1]
    name = ""
    if "#" in rest:
        rest, frag = rest.split("#", 1)
        name = unquote(frag)
    q = {}
    if "?" in rest:
        rest, query = rest.split("?", 1)
        q = {k: v[0] for k, v in parse_qs(query).items()}
    if "/" in rest:
        rest = rest.split("/", 1)[0]
    if "@" in rest:
        userinfo, hostport = rest.rsplit("@", 1)
    else:
        userinfo, hostport = "", rest
    if ":" in userinfo:
        user, pw = userinfo.split(":", 1)
        user, pw = unquote(user), unquote(pw)
    else:
        user, pw = unquote(userinfo), ""
    host, port = split_host_port(hostport)
    return scheme, user, pw, host, port or 0, q, name


def node_to_outbound(link):
    """节点链接 -> sing-box outbound dict。无法转换返回 None。"""
    try:
        scheme = link.split("://", 1)[0].lower()
        if scheme == "vmess":
            d = b64_json_decode(link[8:].split("#")[0].strip())
            server = (d.get("add") or "").strip()
            port = int(d.get("port") or 0)
            if not server or not port:
                return None
            ob = {
                "type": "vmess", "tag": "node",
                "server": server, "server_port": port,
                "uuid": str(d.get("id") or ""),
                "alter_id": int(d.get("aid") or 0),
                "security": str(d.get("scy") or "auto"),
            }
            tr = _transport_block(d.get("net"), d.get("type"), d.get("host"),
                                  d.get("path"))
            if tr:
                ob["transport"] = tr
            if str(d.get("tls") or "").lower() == "tls":
                sni = d.get("sni") or d.get("host") or server
                ob["tls"] = _tls_block(sni, alpn=d.get("alpn"), fp=d.get("fp"))
            return ob

        if scheme == "vless":
            _, user, _pw, host, port, q, _name = _split_params(link)
            if not host or not port or not user:
                return None
            ob = {"type": "vless", "tag": "node",
                  "server": host, "server_port": port, "uuid": user}
            if q.get("flow"):
                ob["flow"] = q["flow"]
            tr = _transport_block(q.get("type"), q.get("headerType"),
                                  q.get("host"), q.get("path"),
                                  q.get("serviceName"))
            if tr:
                ob["transport"] = tr
            sec = (q.get("security") or "").lower()
            sni = q.get("sni") or q.get("host") or host
            if sec == "tls":
                ob["tls"] = _tls_block(sni, alpn=q.get("alpn"), fp=q.get("fp"))
            elif sec == "reality":
                reality = {"enabled": True}
                if q.get("pbk"):
                    reality["public_key"] = q["pbk"]
                if q.get("sid"):
                    reality["short_id"] = q["sid"]
                ob["tls"] = _tls_block(sni, fp=q.get("fp"), reality=reality)
            return ob

        if scheme == "trojan":
            _, user, _pw, host, port, q, _name = _split_params(link)
            if not host or not port or not user:
                return None
            ob = {"type": "trojan", "tag": "node",
                  "server": host, "server_port": port, "password": user}
            tr = _transport_block(q.get("type"), q.get("headerType"),
                                  q.get("host"), q.get("path"),
                                  q.get("serviceName"))
            if tr:
                ob["transport"] = tr
            sni = q.get("sni") or q.get("host") or host
            ob["tls"] = _tls_block(sni, alpn=q.get("alpn"), fp=q.get("fp"))
            return ob

        if scheme in ("ss", "shadowsocks"):
            hp = parse_host_port(link)
            if not hp:
                return None
            host, port, _name = hp
            body = link[5:].split("#", 1)[0].strip()
            method, password = "", ""
            try:
                if "@" not in body:
                    dec = base64.urlsafe_b64decode(
                        body + "=" * ((-len(body)) % 4)
                    ).decode("utf-8", errors="ignore")
                    body = dec
                else:
                    ub64, _, _hp2 = body.rpartition("@")
                    try:
                        dec = base64.urlsafe_b64decode(
                            ub64 + "=" * ((-len(ub64)) % 4)
                        ).decode("utf-8", errors="ignore")
                        if "@" not in dec:
                            body = dec + "@" + _hp2
                        else:
                            body = dec
                    except Exception:
                        pass
                userinfo = body.rsplit("@", 1)[0] if "@" in body else body
                if ":" in userinfo:
                    method, password = userinfo.split(":", 1)
                    method = unquote(method)
                    password = unquote(password)
            except Exception:
                pass
            if not method or not password:
                return None
            ob = {"type": "shadowsocks", "tag": "node",
                  "server": host, "server_port": port,
                  "method": method, "password": password}
            u = urlparse(link)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            plugin = q.get("plugin", "")
            if plugin:
                parts = unquote(plugin).split(";")
                ob["plugin"] = parts[0]
                if len(parts) > 1:
                    ob["plugin_opts"] = ";".join(parts[1:])
            return ob

        if scheme == "hysteria2":
            _, user, _pw, host, port, q, _name = _split_params(link)
            if not host or not port or not user:
                return None
            ob = {"type": "hysteria2", "tag": "node",
                  "server": host, "server_port": port, "password": user}
            sni = q.get("sni") or host
            ob["tls"] = _tls_block(sni)
            obfs_pw = q.get("obfs-password") or ""
            if obfs_pw:
                ob["obfs"] = {"type": "salamander", "password": obfs_pw}
            return ob

        if scheme == "tuic":
            _, user, pw, host, port, q, _name = _split_params(link)
            if not host or not port or not user:
                return None
            ob = {"type": "tuic", "tag": "node",
                  "server": host, "server_port": port,
                  "uuid": user, "password": pw or ""}
            sni = q.get("sni") or host
            ob["tls"] = _tls_block(sni)
            return ob

        return None  # ssr / hysteria v1 等不支持
    except Exception:
        return None


# ---------------------------------------------------------------- sing-box 端到端实测
_port_lock = threading.Lock()
_next_port = [18200]


def _alloc_port():
    with _port_lock:
        p = _next_port[0]
        _next_port[0] += 1
        if _next_port[0] > 18999:
            _next_port[0] = 18200
        return p


def test_one_node(link, timeout=PROXY_TIMEOUT):
    """经 sing-box 用该节点实测: 抓 TEST_URL (Google 204 连通性) ->
    抓 QX_CHECK_URL (Apple generate_204, 对齐用户 QX 的 server_check_url) ->
    下 1MB 测速度 -> 连 AI 服务 (Telegram/Gemini/Grok/ChatGPT) 验可达性。
    全部通过才算有效。返回 (是否有效, 下载耗时毫秒或 None)。
    下载耗时用于排序 (越快越靠前)。MIN_SPEED_KBPS<=0 时跳过下载测速;
    AI_TEST_URLS 为空时跳过 AI 测试。"""
    ob = node_to_outbound(link)
    if ob is None:
        return False, None
    port = _alloc_port()
    cfg = {
        "log": {"level": "error"},
        "inbounds": [
            {"type": "mixed", "tag": "mixed-in",
             "listen": "127.0.0.1", "listen_port": port}
        ],
        "outbounds": [ob, {"type": "direct", "tag": "direct"}],
        "route": {"final": "node"},
    }
    tmpdir = tempfile.mkdtemp(prefix="sbtest_")
    cfg_path = os.path.join(tmpdir, "config.json")
    try:
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f)
        proc = subprocess.Popen(
            [SING_BOX, "run", "-c", cfg_path],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        try:
            # 等 sing-box 起监听 (最多 2 秒)
            deadline = time.monotonic() + 2.0
            up = False
            while time.monotonic() < deadline:
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                        up = True
                        break
                except Exception:
                    time.sleep(0.05)
            if not up:
                return False, None
            # 第一步: 204 连通性 (快, 死节点在这里就被筛掉)
            t0 = time.monotonic()
            curl = subprocess.run(
                ["curl", "-s", "-o", "/dev/null",
                 "-w", "%{http_code}",
                 "--max-time", str(timeout),
                 "-x", f"socks5h://127.0.0.1:{port}",
                 TEST_URL],
                capture_output=True, timeout=timeout + 5,
            )
            code = (curl.stdout or b"").decode(errors="ignore").strip()
            if curl.returncode != 0 or not code.startswith("2"):
                return False, None
            # v6.1: QX 对齐 —— 再测 Apple generate_204（用户 QX 用的地址）。
            # QX 只要收到任何 HTTP 响应就算通，故这里只要求拿到状态码，
            # 不要求 2xx（www.apple.com/generate_204 现在回 301/404，不是 204）。
            # 通不过 Apple 的节点，进了 QX 也会被判不可用，故直接筛掉。
            qx = subprocess.run(
                ["curl", "-s", "-o", "/dev/null",
                 "-w", "%{http_code}",
                 "--max-time", str(timeout),
                 "-x", f"socks5h://127.0.0.1:{port}",
                 QX_CHECK_URL],
                capture_output=True, timeout=timeout + 5,
            )
            qx_code = (qx.stdout or b"").decode(errors="ignore").strip()
            if qx.returncode != 0 or not qx_code.isdigit():
                return False, None
            if MIN_SPEED_KBPS <= 0:
                elapsed = (time.monotonic() - t0) * 1000.0
                return True, elapsed
            # 第二步: 下 1MB 测真实速度 (204 空响应太容易过, 慢/假节点也能过)
            t1 = time.monotonic()
            dl = subprocess.run(
                ["curl", "-s", "-o", "/dev/null",
                 "-w", "%{http_code} %{size_download}",
                 "--max-time", str(SPEED_TIMEOUT),
                 "-x", f"socks5h://127.0.0.1:{port}",
                 SPEED_URL],
                capture_output=True, timeout=SPEED_TIMEOUT + 5,
            )
            dl_elapsed = (time.monotonic() - t1) * 1000.0
            parts = (dl.stdout or b"").decode(errors="ignore").strip().split()
            dl_code = parts[0] if parts else ""
            dl_size = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
            if dl.returncode != 0 or not dl_code.startswith("2"):
                return False, None
            if dl_size < SPEED_BYTES * 0.9:
                return False, None
            speed_kbps = dl_size / (dl_elapsed / 1000.0) / 1024.0
            if speed_kbps < MIN_SPEED_KBPS:
                return False, None
            # 第三步 (v4): AI 可达性 —— 须能连上 Gemini / OpenAI。
            # 无 key 时返回 4xx 即算通 (说明到了 AI 服务, 只是缺 key);
            # 响应里含地区不支持字样则视为被挡。
            for ai_url in AI_TEST_URLS:
                ai = subprocess.run(
                    ["curl", "-s",
                     "-w", "\n@@CODE@@%{http_code}",
                     "--max-time", str(AI_TIMEOUT),
                     "-x", f"socks5h://127.0.0.1:{port}",
                     ai_url],
                    capture_output=True, timeout=AI_TIMEOUT + 5,
                )
                out = (ai.stdout or b"").decode(errors="ignore")
                if ai.returncode != 0 or "@@CODE@@" not in out:
                    return False, None
                body, code = out.rsplit("@@CODE@@", 1)
                code = code.strip()
                if not (len(code) == 3 and code.isdigit()):
                    return False, None
                low = body.lower()
                if any(w in low for w in AI_BLOCK_WORDS):
                    return False, None
            return True, dl_elapsed
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except Exception:
                proc.kill()
    except Exception:
        return False, None
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def proxy_test(candidates):
    """candidates: 按 TCP 延迟排好序的 [(tcp_ms, link, host, port, name)]。
    分批实测, 够 TARGET_COUNT 个有效即停。
    返回 [(实测耗时毫秒, link)] (按耗时升序)。"""
    if SING_BOX is None:
        log("未找到 sing-box, 跳过代理实测 (回退到纯 TCP 排序)")
        return None
    log(f"sing-box: {SING_BOX}, 开始端到端实测 (目标 {TARGET_COUNT} 个有效)")
    testable = []
    skipped = 0
    for item in candidates:
        if item[1].split("://", 1)[0].lower() in TESTABLE:
            testable.append(item)
        else:
            skipped += 1
    if skipped:
        log(f"跳过 sing-box 不支持的协议 (ssr/hysteria v1 等): {skipped} 个")
    # v6 修 v5 的排序 bug: 原先先截断再按地区排, 导致亚太节点若在 GitHub
    # 测得 TCP 延迟高, 连前 2500 都进不去, 根本轮不到测。现在先按
    # (地区层级, TCP 延迟) 排好, 再截断, 保证亚太节点优先被测。
    testable.sort(key=lambda it: (region_tier(it[4]), proto_tier(it[1]), it[0]))
    testable = testable[:MAX_PROXY_CANDIDATES]
    n_asia = sum(1 for it in testable if region_tier(it[4]) == 0)
    log(f"待实测 {len(testable)} 个候选节点 (其中亚太 {n_asia} 个, 每批 {PROXY_BATCH_SIZE} 个)")
    passing = []
    tested = 0
    for start in range(0, len(testable), PROXY_BATCH_SIZE):
        if len(passing) >= TARGET_COUNT:
            break
        batch = testable[start:start + PROXY_BATCH_SIZE]
        with concurrent.futures.ThreadPoolExecutor(max_workers=PROXY_WORKERS) as ex:
            futs = {ex.submit(test_one_node, item[1]): item for item in batch}
            for fut in concurrent.futures.as_completed(futs):
                tested += 1
                item = futs[fut]
                try:
                    ok, ms = fut.result()
                except Exception:
                    ok, ms = False, None
                if ok:
                    passing.append((region_tier(item[4]), proto_tier(item[1]), ms, item[1]))
        passing.sort(key=lambda x: (x[0], x[1], x[2]))
        if passing:
            n_asia_ok = sum(1 for t, _p, _m, _l in passing if t == 0)
            n_hy2_ok = sum(1 for _t, p, _m, _l in passing if p == 0)
            log(f"已测 {tested} 个, 有效 {len(passing)} 个 (其中亚太 {n_asia_ok} 个, "
                f"Hysteria2/TUIC {n_hy2_ok} 个) "
                f"(最快 {passing[0][2]:.0f}ms, 最慢 {passing[-1][2]:.0f}ms)")
        else:
            log(f"已测 {tested} 个, 有效 0 个")
    passing.sort(key=lambda x: (x[0], x[1], x[2]))
    log(f"代理实测完成: 共测 {tested} 个, 有效 {len(passing)} 个 "
        f"(其中亚太 {sum(1 for t, _p, _m, _l in passing if t == 0)} 个, "
        f"Hysteria2/TUIC {sum(1 for _t, p, _m, _l in passing if p == 0)} 个)")
    return [(ms, link) for _tier, _proto, ms, link in passing]


# ---------------------------------------------------------------- 输出文件
def build_outputs(passing, verified=True):
    """passing: [(耗时毫秒, link)]。返回 (top, plain, b64)。"""
    top = passing[:TARGET_COUNT]
    lines = [link for _ms, link in top]
    plain = "\n".join(lines) + "\n"
    with open(OUT_PLAIN, "w", encoding="utf-8") as f:
        f.write(plain)
    b64 = base64.b64encode(plain.encode("utf-8")).decode("ascii")
    with open(OUT_B64, "w", encoding="utf-8") as f:
        f.write(b64)
    log(f"已生成 {OUT_PLAIN} ({len(lines)} 条) 与 {OUT_B64} "
        f"(Base64, {len(b64)} 字符) {'[已实测有效]' if verified else '[仅 TCP, 未验证]'}")
    return top, plain, b64


# ---------------------------------------------------------------- 发邮件
def send_email(top, date_str, verified=True):
    if not QQ_SMTP_CODE:
        log("未设置 QQ_SMTP_CODE, 跳过发邮件 (GitHub Secrets 里加 QQ_SMTP_CODE)")
        return False
    lat = [ms for ms, _ in top]
    msg = MIMEMultipart()
    msg["From"] = SMTP_USER
    msg["To"] = SMTP_TO
    tag = "" if verified else "【未验证】"
    msg["Subject"] = f"{tag}每日低延迟节点订阅 {date_str} ({len(top)}个)"
    top_lines = []
    for i, (ms, link) in enumerate(top[:10], 1):
        hp = parse_host_port(link)
        label = (hp[2].strip() if hp and hp[2].strip() else
                 (hp[0] if hp else link[:40]))
        hostport = f"{hp[0]}:{hp[1]}" if hp else ""
        top_lines.append(f"{i}. {label} ({hostport}) — {ms:.0f}ms")
    if verified:
        note = ("附件节点均已通过 sing-box 端到端实测: 先抓通 Google 204, "
                "再经节点下载 1MB 文件测速 (>= 100 KB/s), 最后连通 Telegram + "
                "Gemini / Grok / ChatGPT (四项全过才算有效), 非仅 TCP 通。\n"
                "另：已按 QX 对齐，连通性同时测了 Apple generate_204 "
                "(与用户 QX 的 server_check_url 相同)，通不过 Apple 的节点已筛掉。\n"
                "节点按地区优先排序: 亚太 (香港/日本/新加坡/台湾/韩国等) 在前, "
                "从国内用更稳。\n")
    else:
        note = ("注意: 本次实测未找到有效节点 (或 sing-box 未安装), "
                "附件仅按 TCP 排序, 可能无法使用, 请检查 Actions 日志。\n")
    body = (
        f"日期: {date_str}\n"
        f"节点数: {len(top)} 个 (按实测耗时从低到高)\n"
        f"耗时范围: {lat[0]:.0f}ms ~ {lat[-1]:.0f}ms\n\n"
        f"最快的 10 个:\n" + "\n".join(top_lines) + "\n\n"
        + note + "\n"
        "附件说明:\n"
        "  subscription.txt — Base64 订阅文件, 直接导入 QX / Clash / Shadowrocket 等客户端\n"
        "  nodes.txt — 明文节点列表, 供查看核对\n\n"
        "注意: 耗时是在 GitHub 服务器上测的, 用于筛掉死节点;\n"
        "手机上的实际快慢还受当地网络影响, 排名仅供参考。免费节点每天会变, 建议每天更新订阅。"
    )
    msg.attach(MIMEText(body, "plain", "utf-8"))
    for path in (OUT_B64, OUT_PLAIN):
        with open(path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", "attachment", filename=path)
        msg.attach(part)
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30) as s:
        s.login(SMTP_USER, QQ_SMTP_CODE)
        s.send_message(msg)
    log(f"邮件已发送: {SMTP_USER} -> {SMTP_TO} (附件 {OUT_B64} + {OUT_PLAIN})")
    return True


# ---------------------------------------------------------------- 主流程
def main():
    bj = timezone(timedelta(hours=8))
    date_str = datetime.now(bj).strftime("%Y-%m-%d")
    log(f"开始抓取节点, 日期 {date_str}, 目标 {TARGET_COUNT} 个")
    if SING_BOX:
        log(f"sing-box: {SING_BOX}")
    else:
        log("警告: 未找到 sing-box, 将回退到纯 TCP 排序 (节点可能无法使用)")
    links = fetch_all_sources()
    if not links:
        log("所有订阅源都失败, 退出")
        return 2
    parsed = []
    for l in links:
        hp = parse_host_port(l)
        if hp:
            parsed.append((l, hp[0], hp[1], hp[2]))
    log(f"可解析 host:port 的节点 {len(parsed)} 个 (其余跳过)")
    if BLOCKED_NAME_KEYWORDS:
        before = len(parsed)
        parsed = [p for p in parsed if not name_blocked(p[3])]
        blocked = before - len(parsed)
        if blocked:
            log(f"按名字过滤掉已知不可用来源 {blocked} 个 "
                f"(关键词: {', '.join(BLOCKED_NAME_KEYWORDS)})")
    if not parsed:
        log("没有可测速的节点, 退出")
        return 2
    tcp_ranked = tcp_prefilter(parsed)
    if not tcp_ranked:
        log("没有节点通过 TCP 预筛, 退出")
        return 2

    verified = True
    passing = proxy_test(tcp_ranked)
    if passing is None:
        # sing-box 不可用: 回退到 TCP 排序
        verified = False
        passing = [(ms, link) for ms, link, _h, _p, _n in tcp_ranked]
    elif len(passing) == 0:
        # 实测 0 个有效: 回退到 TCP 排序, 但明确标注未验证
        log("警告: 代理实测 0 个有效, 回退到 TCP 排序 (附件可能无法使用)")
        verified = False
        passing = [(ms, link) for ms, link, _h, _p, _n in tcp_ranked]

    top, plain, b64 = build_outputs(passing, verified=verified)
    if DRY_RUN:
        log("DRY_RUN=1, 不发邮件")
    else:
        send_email(top, date_str, verified=verified)
    lat = [ms for ms, _ in top]
    log(f"完成: 取前 {len(top)} 个, 耗时 {lat[0]:.0f}~{lat[-1]:.0f}ms "
        f"{'[已实测有效]' if verified else '[仅 TCP, 未验证]'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
