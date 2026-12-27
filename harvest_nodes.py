#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
harvest_nodes.py v6 — 免费节点收割（真测 + JP/HK Reality 优先筛选）

从多个维护中的公开聚合源抓取 ss/vmess/vless/trojan/hysteria2 节点，
去重 -> TCP 并发测速（过滤死节点）-> 按延迟排序并做地区/协议多样性限额
-> 选出最优 N 个 -> 输出双订阅 + 报告：subscription.txt（过滤
  reality+ws，Loon/QX 通用）与 subscription-qx.txt（全量含
  reality+ws，QX 专用；reality+ws 在 QX 可用、Loon 显示 Failed，
  2026-12-19 实测）。两边各按同一优选规则尽量选满 limit。

说明：
- v2 只测 TCP/TLS，CF 边缘假节点全被误判存活，QX 导入 75 个 0 有效。
  v3 候选节点逐个用 sing-box 真发 generate_204（协议鉴权+转发全链路），
  两次 204 才入选；hysteria2 同样真测，不再未测保留。
- 真测在 GitHub Actions 海外进行，通过只证明协议真通，不保证国内不被墙
  （IP/SNI 可能被墙）。最终以手机 QX url-test 实测为准。
- v3 实测教训（2026-12-16）：海外真测 800 通过 434，选 80
  （ss 38/vmess 8/trojan 2/vless 18/hy2 14），国内 QX 只有 2 有效。
  v3 评分以海外延迟为主、近大陆仅 -35 分、协议只给 trojan/vless -8，
  ss 保底 8 个+上限 55%、hy2 配额 15 个、OTHER 地区不限额，
  选出的多是远地区明文 ss 与 UDP hy2，国内最容易被拦。
- v4 改为国内可达性优先：地域（近大陆 >> 亚洲其它 > 未知 > 远地区，
  名字判定 + IP 地理批量查询兜底）与协议/传输（Reality、ws+TLS、
  trojan/vless+TLS 优先；明文 ss/vmess、hy2 UDP 大幅降权并限额）
  权重压过海外延迟（延迟贡献封顶）；扩亚洲/Reality 占比高的源；
  单源截断改为按预评分取优，不再按文件顺序取前 N。
- v4 实测教训（2026-12-16）：真测 800 通过 354，选 80，国内 QX
  8 有效（v3 为 2）。活的全是 VLESS Reality、JP 为主 + HK，国内
  延迟 131-416ms，而它们名字里的海外真测延迟前缀是 622-1575ms——
  海外延迟与国内可用性无关甚至反相关（离 Actions 越远、离大陆
  越近）。ss/hy2/明文/非 Reality TLS 在国内基本全灭。
- v5 按实测收敛：最终订阅只选 Reality，分层填充
  JP/HK Reality -> SG/KR/TW/MO Reality -> 其它地区 Reality；
  Reality 通过数 >= min-alive（默认 20）时哪怕不足 80 也不拿
  ss/hy2/明文/TLS 凑数（宁缺毋滥，少而活 > 多而死）；只有
  Reality 不足 min-alive、订阅会近乎为空时，才用 ws-tls/tls
  （其次明文/ss/hy2）补到 min-alive。真测候选同样分层，
  JP/HK Reality 先占名额，不再被协议保底/单协议上限挤掉；
  海外延迟权重进一步压低，只作同层内弱排序。
- v5 实测（2026-12-16）：真测 800 通过 422，选 80 全 Reality，
  但 tier0 JP/HK 只有 29（JP21/HK8），SG18/KR9/其它 24 补位；
  国内 QX 有效约 14。瓶颈不在最终选择（JP/HK 已优先），而在
  JP/HK Reality 进入真测池的供给：候选上限 800、未知地区
  Reality 被压在 SG/KR 之后、geo 名额花在已命名节点上且域名
  主机根本不查、单/24<=4 无放宽回填、5% 保险名额占位。
- v6 扩供给不改最终规则：真测候选 800->1200（workflow 2m31s
  有余量）；候选顺序 JP/HK -> 未知地区 Reality（可能是没判出
  地区的 JP/HK）-> SG/KR/TW/MO -> 亚洲其它 -> 放宽主机//24
  限额回填 JP/HK+未知 -> 远地区 Reality；ws-tls/tls 保险改
  为 Reality 填不满时的剩余填充（Reality 充足时零占位，
  稀缺时自动补满候选池，保险作用保留）；geo 按信息价值排序
  （未知 Reality 先查、已命名 JP/HK 次之验假名），未知/近区
  Reality 的域名主机先 DNS 解析再查 geo；单源截断 600->800、
  测速池 4000->6000；Reality 预筛只测 TCP 不做 TLS 握手
  （真测会验全链路，预筛 TLS 只是多一个失败模式），TCP 失败
  的 Reality 节点重试一轮（瞬时丢包不误杀）。
- sing-box 不可用或真测通过太少时不覆盖旧订阅（fail closed）。
- 免费节点不可信，不要走银行/重要账号流量。

用法：
  python3 harvest_nodes.py --out subscription.txt \
      --qx-out subscription-qx.txt --report harvest-report.md
  python3 harvest_nodes.py --limit 100 --timeout 3 --workers 200
"""
import argparse
import base64
import concurrent.futures
import hashlib
import os
import subprocess
import tempfile
import ipaddress
import json
import re
import socket
import ssl
import sys
import threading
import queue
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone

# QX url-latency-benchmark 同口径（用户配置 2026-12-27）：
# server_check_url=http://www.gstatic.com/generate_204
# server_check_timeout=3000ms，QX 用 HEAD 测 HTTP 响应延迟，
# 3 秒内拿到响应才算可用。真测只保留通过者，不凑数。
QX_CHECK_URL = "http://www.gstatic.com/generate_204"
QX_CHECK_TIMEOUT_MS = 3000

def log(*a, **kw):
    print(*a, flush=True, **kw)


# ---------------------------------------------------------------------------
# 节点源：均为公开维护、自动更新的聚合订阅（2026-12-13 核查仍在更新）
# ---------------------------------------------------------------------------
SOURCES = [
    # morpheusadam：每日重建，源头已做 TLS 实测打分，lite=300 个精选
    ("morpheusadam-lite",
     "https://raw.githubusercontent.com/morpheusadam/v2ray-config/main/subs/bundles/lite.txt"),
    # morpheusadam best：2000 个高分源节点（脚本内按 max-per-source 截断）
    ("morpheusadam-best",
     "https://raw.githubusercontent.com/morpheusadam/v2ray-config/main/subs/bundles/best.txt"),
    # mani-moh/pattn verified：已验证健康、按延迟排序
    ("pattn-verified",
     "https://raw.githubusercontent.com/mani-moh/pattn/master/subs/verified.txt"),
    # barry-far：老牌聚合，约 15 分钟更新
    ("barry-far",
     "https://raw.githubusercontent.com/barry-far/V2ray-config/main/All_Configs_base64_Sub.txt"),
    # ghafas：Telegram 频道聚合，3 小时更新，明文版
    ("ghafas-all-plain",
     "https://ghafas.github.io/hamyarvpnproxy-sub/all-plain.txt"),
    # Pawdroid/Free-servers：6 小时更新，人工测速（偏国内可用）
    ("pawdroid",
     "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub"),
    ("pawdroid-en",
     "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/static/sub_en"),
    # roosterkid OpenProxyList
    ("openproxylist",
     "https://raw.githubusercontent.com/roosterkid/openproxylist/main/V2RAY_RAW.txt"),
    # patterniha Free-Configs
    ("patterniha",
     "https://raw.githubusercontent.com/patterniha/Free-Configs/main/configs.txt"),
    # Surfboardv2ray TGParse 混合
    ("tgparse-mixed",
     "https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/splitted/mixed"),
    # ---- v4 新增（2026-12-16 逐个实拉验证 HTTP 200 且为节点列表）----
    # lemonnova：每日实测、亚洲优先（HK/SG/TW），量小但质量高
    ("lemonnova-nodes",
     "https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt"),
    # free18：Reality 占比高（实拉 205 个中 Reality 96、TLS 标记 128）
    ("free18",
     "https://raw.githubusercontent.com/free18/v2ray/main/v.txt"),
    # Barabama：量大（实拉 3333 个，亚洲命名 545、Reality 698），
    # 靠预评分截断取优，不按文件顺序取
    ("barabama",
     "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/nodev2ray.txt"),
    # ermaozi：12 小时更新（实拉 423 个，亚洲命名 75）
    ("ermaozi",
     "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt"),
    # peasoft NoMoreWalls（实拉 365 个，亚洲命名 72）
    ("peasoft",
     "https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.txt"),
    # node-sub-zixf（实拉 844 个，Reality 129、亚洲命名 57）
    ("node-sub-zixf",
     "https://raw.githubusercontent.com/chenzhihan1751-cyber/node-sub-zixf/main/sub/v2ray.txt"),
    # free-nodes/v2rayfree：量小、Reality 占比高（实拉 61 个中 27）
    ("free-nodes",
     "https://raw.githubusercontent.com/free-nodes/v2rayfree/main/sub"),
    # ---- 修复4新增（2026-12-23 实拉验证，QX现池仅1有效后扩源）----
    # passionsu-su：每8小时、mihomo真连接+国内目标复测，cn=国内优选
    # （实拉37个，443占20，ss/vless/vmess/trojan/hy2多协议，与现池零重叠）
    ("passionsu-cn",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/v2ray/cn.txt"),
    # passionsu地区分文件：真近地区（JP实拉16、SG实拉8，ss为主）
    ("passionsu-jp",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/region/jp.txt"),
    ("passionsu-sg",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/region/sg.txt"),
    # Alirewa sub1：30分钟更新、质量排序前100（实拉100，443占79，
    # trojan54/vless46，TLS/Reality为主）
    ("alirewa-sub1",
     "https://raw.githubusercontent.com/Alirewa/V2ray-Configs/main/sub1.txt"),
    # iboxz mix：2小时更新（实拉346，443占97，vless/ss/vmess/trojan）
    ("iboxz-mix",
     "https://raw.githubusercontent.com/iboxz/free-v2ray-collector/main/main/mix.txt"),
    # shaoyouvip：每日更新（实拉46，443占18，vmess/vless/ss）
    ("shaoyouvip",
     "https://raw.githubusercontent.com/shaoyouvip/free/refs/heads/main/base64.txt"),
    # WLget：每日更新（实拉24，443占9，ss/vmess/vless）
    ("wlget",
     "https://raw.githubusercontent.com/WLget/V2Ray_configs_64/refs/heads/master/ConfigSub_list.txt"),
    # ---- 扩300新增（2026-12-23 实拉验证 HTTP 200 且可解析）----
    # mhdi-mix：实拉1680/解析1439，443占371、Reality 455
    ("mhdi-mix",
     "https://raw.githubusercontent.com/MhdiTaheri/V2rayCollector/main/sub/mix"),
    # alirewa sub2/sub3：各100，443占89/77，质量排序续段
    ("alirewa-sub2",
     "https://raw.githubusercontent.com/Alirewa/V2ray-Configs/main/sub2.txt"),
    ("alirewa-sub3",
     "https://raw.githubusercontent.com/Alirewa/V2ray-Configs/main/sub3.txt"),
    # iboxz vless分文件：实拉215，Reality 76
    ("iboxz-vless",
     "https://raw.githubusercontent.com/iboxz/free-v2ray-collector/main/main/vless.txt"),
    # passionsu近地区小文件：hk3/tw2/kr1，量小但真近地区
    ("passionsu-hk",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/region/hk.txt"),
    ("passionsu-tw",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/region/tw.txt"),
    ("passionsu-kr",
     "https://raw.githubusercontent.com/passionsu-su/free-nodes/main/region/kr.txt"),
    # matin-all：实拉3978，443占957，vmess为主（靠预评分截断）
    ("matin-all",
     "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/all_sub.txt"),
    # 4n0nymou3：实拉1733/解析1727，多协议聚合
    ("4n0nymou3",
     "https://raw.githubusercontent.com/4n0nymou3/multi-proxy-config-fetcher/refs/heads/main/configs/proxy_configs.txt"),
    # ---- 用户旧订阅新增（2026-12-27 实拉 Clash YAML，见 clash_to_uris）----
    # danhu FProxies：实拉149，http97/socks5 25跳过，可用hy2/vmess/vless/
    # trojan/ss共25，443占47、近地区命名37
    ("danhu-fproxies",
     "https://sub.danhu.dpdns.org/paste/TG@FProxies261024fhU8Dbp/clash"),
    # share-daily：每日更新，实拉896，http839跳过，可用vmess40/ss11/
    # vless3共54，443占277、近地区命名63
    ("share-daily",
     "https://cdn.jsdelivr.net/gh/share-daily/node/clash.yaml"),
    # 注：mahdibland Eternity（ss 148/200、偏美国）与 ALIILAPRO
    # （vmess 泛滥、亚洲命名 1/348）实拉后判定不适合国内筛选，未加。
]

PROTOCOLS = ("vless", "vmess", "trojan", "ss", "hysteria2", "hy2")
URI_RE = re.compile(
    r"(?:vless|vmess|trojan|ss|hysteria2|hy2)://[^\s\"'<>]+", re.IGNORECASE)

# 信息类假节点（流量/到期提示），直接丢弃
INFO_RE = re.compile(
    r"剩余|到期|过期|官网|套餐|流量|重置|订阅|expire|traffic|remaining|"
    r"official|website|update|更新时间|距离下次", re.IGNORECASE)

# 地区识别：节点名关键词 -> 地区码（用于多样性限额）
REGIONS = [
    ("HK", r"hong\s?kong|香港|🇭🇰|\bHK\b|HKG"),
    ("TW", r"taiwan|台湾|台灣|🇹🇼|\bTW\b|TPE"),
    ("JP", r"japan|日本|东京|東京|大阪|🇯🇵|\bJP\b|NRT|HND|KIX"),
    ("SG", r"singapore|新加坡|狮城|🇸🇬|\bSG\b|SIN"),
    ("KR", r"korea|韩国|首尔|🇰🇷|\bKR\b|ICN|SEL"),
    ("US", r"united\s?states|america|美国|美國|🇺🇸|\bUS\b|USA|LAX|SFO|JFK|ORD|IAD|SEA|DAL"),
    ("DE", r"germany|德国|法兰克福|🇩🇪|\bDE\b|FRA"),
    ("GB", r"united\s?kingdom|britain|london|英国|伦敦|🇬🇧|\bGB\b|\bUK\b|LHR"),
    ("FR", r"france|法国|巴黎|🇫🇷|\bFR\b|CDG"),
    ("NL", r"netherlands|荷兰|阿姆斯特丹|🇳🇱|\bNL\b|AMS"),
    ("CA", r"canada|加拿大|🇨🇦|\bCA\b|YYZ|YVR"),
    ("AU", r"australia|澳大利亚|悉尼|🇦🇺|\bAU\b|SYD"),
    ("IN", r"india|印度|🇮🇳|\bIN\b|BOM|DEL"),
    ("IR", r"iran|伊朗|🇮🇷|\bIR\b"),
    ("RU", r"russia|俄罗斯|🇷🇺|\bRU\b"),
    ("TR", r"turkey|土耳其|🇹🇷|\bTR\b|IST"),
    ("VN", r"vietnam|越南|🇻🇳|\bVN\b"),
    ("TH", r"thailand|泰国|🇹🇭|\bTH\b|BKK"),
    ("MY", r"malaysia|马来西亚|🇲🇾|\bMY\b|KUL"),
    ("ID", r"indonesia|印度尼西亚|🇮🇩|\bID\b"),
    ("PH", r"philippines|菲律宾|🇵🇭|\bPH\b|MNL"),
    ("BR", r"brazil|巴西|🇧🇷|\bBR\b|GRU"),
    ("CH", r"switzerland|瑞士|🇨🇭|\bCH\b|ZRH"),
    ("SE", r"sweden|瑞典|🇸🇪|\bSE\b|ARN"),
    ("FI", r"finland|芬兰|🇫🇮|\bFI\b|HEL"),
    ("PL", r"poland|波兰|🇵🇱|\bPL\b|WAW"),
    ("ES", r"spain|西班牙|🇪🇸|\bES\b|MAD"),
    ("IT", r"italy|意大利|🇮🇹|\bIT\b|MXP"),
    ("AE", r"emirates|dubai|阿联酋|迪拜|🇦🇪|\bAE\b|DXB"),
]
REGION_RES = [(code, re.compile(pat, re.IGNORECASE)) for code, pat in REGIONS]


def detect_region(name):
    for code, rx in REGION_RES:
        if rx.search(name or ""):
            return code
    return "OTHER"


def b64decode_loose(s):
    """宽容 base64 解码：补 padding、兼容 urlsafe。失败返回 None。"""
    s = s.strip()
    if not s:
        return None
    s = s.replace("-", "+").replace("_", "/")
    s += "=" * (-len(s) % 4)
    try:
        return base64.b64decode(s, validate=False)
    except Exception:
        return None


def fetch(url, timeout=10):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (node-harvest; +https://github.com/88168/daily-nodes)",
        "Accept": "text/plain,*/*",
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(8 * 1024 * 1024)  # 单源最多 8MB，防失控
    return raw.decode("utf-8", "ignore")


# ---------------------------------------------------------------------------
# Clash YAML 订阅 -> URI（2026-12-27 用户旧订阅 danhu/share-daily 均为 Clash）
# 只转 QX 支持的 vmess/vless/trojan/ss/hysteria2；http/socks5/anytls 跳过
# （QX 订阅 URI 不认 http 代理，混入恐整份导入失败）。无 pyyaml 依赖：
# 兼容 flow 风格 {name: .., type: ..} 与 block 风格逐行键值两种写法。
# ---------------------------------------------------------------------------
def _clash_scalar(v):
    v = str(v).strip().strip(",")
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v.strip()


def _clash_proxies(text):
    """从 Clash YAML 文本抽 proxies 列表为 dict 列表（浅解析）。"""
    lines = text.splitlines()
    proxies, cur, in_proxies = [], None, False
    for line in lines:
        if re.match(r"^proxies\s*:", line):
            in_proxies = True
            continue
        if in_proxies and re.match(r"^[A-Za-z][\w-]*\s*:", line):
            break  # proxies 段结束
        if not in_proxies:
            continue
        stripped = line.strip()
        if stripped.startswith("- {") and stripped.endswith("}"):
            inner = stripped[3:-1]
            cur = {}
            for part in re.split(r",\s*(?=[\w-]+\s*:)", inner):
                if ":" in part:
                    k, v = part.split(":", 1)
                    cur[k.strip()] = _clash_scalar(v)
            proxies.append(cur)
            cur = None
            continue
        m = re.match(r"^-\s+([\w-]+)\s*:\s*(.*)$", stripped)
        if m:
            cur = {m.group(1): _clash_scalar(m.group(2))}
            proxies.append(cur)
            continue
        if cur is None:
            continue
        # 嵌套块（ws-opts/reality-opts 等）压平成 父键.子键
        m = re.match(r"^([\w-]+)\s*:\s*(.*)$", stripped)
        if m:
            key, val = m.group(1), _clash_scalar(m.group(2))
            if val == "":
                cur["_nest"] = key
            elif key in ("path", "Host", "host", "public-key", "short-id"):
                cur[f"{cur.get('_nest','')}.{key}"] = val
            else:
                cur[key] = val
    for p in proxies:
        p.pop("_nest", None)
    return proxies


def clash_to_uris(text):
    uris = []
    for p in _clash_proxies(text):
        try:
            uri = _clash_one(p)
        except Exception:
            uri = None
        if uri:
            uris.append(uri)
    return uris


def _clash_one(p):
    typ = str(p.get("type", "")).lower()
    host = str(p.get("server", "")).strip()
    port = str(p.get("port", "")).strip()
    name = str(p.get("name", "")).strip()
    if not host or not port.isdigit() or host.endswith(".invalid"):
        return None
    frag = "#" + urllib.parse.quote(name) if name else ""
    hp = f"[{host}]:{port}" if ":" in host else f"{host}:{port}"
    insecure = str(p.get("skip-cert-verify", "")).lower() in ("true", "1")
    sni = clean_sni(str(p.get("sni") or p.get("servername") or "")) or ""
    if typ == "ss":
        cipher, password = p.get("cipher", ""), p.get("password", "")
        if not cipher or not password:
            return None
        cred = base64.urlsafe_b64encode(
            f"{cipher}:{password}".encode()).decode().rstrip("=")
        return f"ss://{cred}@{hp}{frag}"
    if typ == "trojan":
        password = p.get("password", "")
        if not password:
            return None
        q = {}
        if sni:
            q["sni"] = sni
        if insecure:
            q["allowInsecure"] = "1"
        qs = ("?" + urllib.parse.urlencode(q)) if q else ""
        return f"trojan://{urllib.parse.quote(password, safe='')}@{hp}{qs}{frag}"
    if typ in ("hysteria2", "hy2"):
        auth = p.get("auth") or p.get("password", "")
        if not auth:
            return None
        q = {}
        if sni:
            q["sni"] = sni
        if insecure:
            q["insecure"] = "1"
        qs = ("?" + urllib.parse.urlencode(q)) if q else ""
        return f"hysteria2://{urllib.parse.quote(str(auth), safe='')}@{hp}{qs}{frag}"
    if typ == "vless":
        uuid = p.get("uuid", "")
        if not uuid:
            return None
        net = str(p.get("network", "tcp")).lower()
        q = {"encryption": "none", "type": net}
        pbk = p.get("reality-opts.public-key", "")
        if pbk:
            q.update(security="reality", pbk=pbk,
                     sid=p.get("reality-opts.short-id", ""))
            if sni:
                q["sni"] = sni
            fp = p.get("client-fingerprint", "")
            if fp:
                q["fp"] = fp
        elif str(p.get("tls", "")).lower() in ("true", "1"):
            q["security"] = "tls"
            if sni:
                q["sni"] = sni
            if insecure:
                q["allowInsecure"] = "1"
        if net == "ws":
            q["path"] = p.get("ws-opts.path", "/")
            wshost = p.get("ws-opts.Host") or p.get("ws-opts.host", "")
            if wshost:
                q["host"] = wshost
        return (f"vless://{uuid}@{hp}?"
                f"{urllib.parse.urlencode(q)}{frag}")
    if typ == "vmess":
        uuid = p.get("uuid", "")
        if not uuid:
            return None
        net = str(p.get("network", "tcp")).lower()
        cfg = {"v": "2", "ps": name, "add": host, "port": port,
               "id": uuid, "aid": str(p.get("alterId", "0")),
               "scy": str(p.get("cipher", "auto")).lower(),
               "net": net, "type": "none",
               "host": str(p.get("ws-opts.Host") or p.get("host", "")),
               "path": str(p.get("ws-opts.path", "/")),
               "tls": "tls" if str(p.get("tls", "")).lower()
               in ("true", "1") else "",
               "sni": sni}
        body = base64.b64encode(
            json.dumps(cfg, ensure_ascii=False).encode()).decode()
        return f"vmess://{body}"
    return None  # http/socks5/anytls 等跳过



def extract_uris(text):
    """从订阅文本提取节点 URI；整段 base64 时先解码。"""
    uris = URI_RE.findall(text)
    if "proxies:" in text[:2000] or "\nproxies:" in text:
        uris = clash_to_uris(text) + uris
    if len(uris) < 5:
        compact = re.sub(r"\s+", "", text)
        decoded = b64decode_loose(compact)
        if decoded:
            uris = URI_RE.findall(decoded.decode("utf-8", "ignore"))
    # 清理尾部粘连的标点
    return [u.rstrip(".,;)") for u in uris]


def parse_node(uri):
    """解析节点 -> dict(proto, host, port, name, uri)；失败返回 None。"""
    proto = uri.split("://", 1)[0].lower()
    if proto == "hy2":
        proto = "hysteria2"
    name = ""
    host = port = None
    try:
        if proto == "vmess":
            body = uri.split("://", 1)[1].split("#", 1)[0]
            raw = b64decode_loose(body)
            if not raw:
                return None
            cfg = json.loads(raw.decode("utf-8", "ignore"))
            host = str(cfg.get("add", "")).strip()
            port = int(cfg.get("port", 0))
            name = str(cfg.get("ps", "")).strip()
        elif proto == "ss":
            rest = uri.split("://", 1)[1]
            if "#" in rest:
                rest, frag = rest.split("#", 1)
                name = urllib.parse.unquote(frag)
            rest = rest.split("?", 1)[0]
            if "@" in rest:
                # ss://base64(method:pass)@host:port
                hostport = rest.rsplit("@", 1)[1]
            else:
                # ss://base64(method:pass@host:port)
                raw = b64decode_loose(rest)
                if not raw:
                    return None
                decoded = raw.decode("utf-8", "ignore")
                if "@" not in decoded:
                    return None
                hostport = decoded.rsplit("@", 1)[1]
            host, port = split_hostport(hostport)
        else:  # vless / trojan / hysteria2
            parsed = urllib.parse.urlparse(uri)
            host = parsed.hostname or ""
            port = parsed.port
            name = urllib.parse.unquote(parsed.fragment or "")
    except Exception:
        return None
    if not host or not port or not (1 <= int(port) <= 65535):
        return None
    host = host.strip().strip("[]").lower()
    if host in ("localhost",) or host.endswith(".local"):
        return None
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_reserved or ip.is_multicast:
            return None
    except ValueError:
        pass  # 域名，正常
    if INFO_RE.search(name):
        return None
    return {"proto": proto, "host": host, "port": int(port),
            "name": name, "uri": uri.strip()}


def split_hostport(hostport):
    hostport = hostport.strip().rstrip("/")
    if hostport.startswith("["):  # IPv6
        end = hostport.index("]")
        return hostport[1:end], int(hostport[end + 2:])
    host, _, port = hostport.rpartition(":")
    return host, int(port)


def dedupe_key(node):
    """去重键：协议+主机+端口+凭据摘要（同服务器不同账号保留一条即可）。"""
    core = node["uri"].split("#", 1)[0]
    digest = hashlib.sha1(core.encode()).hexdigest()[:12]
    return (node["proto"], node["host"], node["port"], digest)


# 源质量权重（越小越优先）：上游已实测打分的源排前面。
# 本地测速不可靠（透明代理环境）时按此排序兜底。
SOURCE_RANK = {
    # 修复5（2026-12-23）：修复4新增7源此前不在表里、默认9最差，
    # #59入选仅iboxz 1个、barabama占38/80，新源等于没测。
    # passionsu做国内目标复测排最前，alirewa质量排序次之。
    "passionsu-cn": 0,
    "passionsu-jp": 0,
    "passionsu-sg": 0,
    "alirewa-sub1": 1,
    "iboxz-mix": 2,
    "shaoyouvip": 3,
    "wlget": 3,
    "lemonnova-nodes": 0,      # 每日实测、亚洲优先（量小）
    "pawdroid": 1,             # 人工测速、偏国内可用
    "pawdroid-en": 1,
    "free18": 1,               # Reality 占比高
    "pattn-verified": 2,       # 上游已 TCP/TLS 验证、按延迟排序
    "morpheusadam-lite": 2,    # 上游每日 TLS 实测打分精选
    "barabama": 3,             # 量大、亚洲/Reality 多，靠预评分截断
    "ermaozi": 3,
    "peasoft": 3,
    "node-sub-zixf": 4,
    "free-nodes": 4,
    "morpheusadam-best": 5,
    "barry-far": 6,
    "ghafas-all-plain": 7,
    "tgparse-mixed": 7,
    "patterniha": 8,
    "openproxylist": 8,
    # 扩300新增源排名（2026-12-23）
    "passionsu-hk": 0,
    "passionsu-tw": 0,
    "passionsu-kr": 0,
    "mhdi-mix": 2,             # Reality量大
    "alirewa-sub2": 2,
    "alirewa-sub3": 2,
    "iboxz-vless": 2,
    "matin-all": 6,            # vmess泛滥、量大靠截断
    "4n0nymou3": 6,
    "danhu-fproxies": 3,       # 用户旧订阅，hy2/近地区占比可
    "share-daily": 3,          # 用户旧订阅，每日更新
}


def canary_fake_network(timeout=3.0):
    """
    探测当前网络是否"假连通"：连 TEST-NET 保留地址（RFC5737，永不应连通）。
    某些沙箱/透明代理环境对任意 TCP 都秒接受，测速结果全是假的。
    返回 True 表示测速不可靠（GitHub Actions 正常网络应返回 False）。
    """
    try:
        with socket.create_connection(("203.0.113.99", 443), timeout=timeout):
            return True
    except OSError:
        return False


_HOSTNAME_RE = re.compile(
    r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)"
    r"(\.(?!-)[A-Za-z0-9-]{1,63}(?<!-))*$")


def valid_sni(value):
    """SNI 必须是合法 hostname：非空、总长<=253、每 label 1-63 且不以-开头结尾。
    收割源里常见畸形 sni（空 label、超长、带下划线/空格/中文），
    直接传 wrap_socket 会抛 UnicodeError(idna) 崩掉整轮测速。"""
    if not value or not isinstance(value, str):
        return None
    value = value.strip().rstrip(".")
    if not value or len(value) > 253:
        return None
    try:
        value.encode("idna")
    except (UnicodeError, ValueError):
        return None
    return value if _HOSTNAME_RE.match(value) else None


def clean_sni(value):
    """清洗畸形 SNI 并保留节点（2026-12-27 用户定：能修就不过滤）。

    收割源常见把整条网址/频道名塞进 sni，如
    sni=https://t.me/clashv8<emoji>，QX 直接报 SNI 无效。
    清洗顺序：百分号解码 -> 合法 hostname 原样（转小写）->
    带 :// 取 URL 的 host -> 去路径/端口/用户信息 ->
    提取最长 hostname 片段（剥 emoji/中文/下划线等非法字符）->
    国际域名转 punycode。实在提不出合法域名返回 None，
    调用处删 sni 参数/置空，节点本身保留不丢。
    """
    if not value or not isinstance(value, str):
        return None
    value = value.strip().strip("\"'<>")
    for _ in range(3):  # 双重百分号编码也解开
        decoded = urllib.parse.unquote(value)
        if decoded == value:
            break
        value = decoded.strip()
    if not value:
        return None
    got = valid_sni(value)
    if got:
        return got.lower()
    # 整条网址：取 host 部分（https://t.me/xxx<emoji> -> t.me）
    if "://" in value:
        try:
            host = urllib.parse.urlparse(value).hostname or ""
        except ValueError:
            host = ""
        got = valid_sni(host)
        if got:
            return got.lower()
        value = value.split("://", 1)[1]
    # 去用户信息/路径/查询/端口，只留 authority 的 host 段
    value = value.split("/")[0].split("?")[0].split("#")[0]
    value = value.rsplit("@", 1)[-1]
    if value.startswith("["):  # IPv6 字面量不是合法 SNI，提不出域名
        return None
    value = value.split(":")[0].strip().strip(".")
    got = valid_sni(value)
    if got:
        return got.lower()
    # 国际域名（中文等）转 punycode 再验；含 emoji/符号时不走这条，
    # 否则 www.bing.com<emoji> 会被转成乱码 punycode label
    if all(c.isalnum() or c in "-." for c in value):
        try:
            got = valid_sni(value.encode("idna").decode("ascii"))
            if got:
                return got.lower()
        except (UnicodeError, ValueError):
            pass
    # 剥 emoji/非法字符：提取最长的 hostname 形状片段
    cands = []
    for raw in re.findall(r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+", value):
        # label 首尾连字符剥掉（-bad-.com -> bad.com）
        cand = ".".join(x.strip("-") for x in raw.split(".") if x.strip("-"))
        if valid_sni(cand):
            cands.append(cand)
    if cands:
        return max(cands, key=len).lower()
    # 单 label（如 sni=bing<emoji>）：只留合法字符段
    cands = [c for c in re.findall(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?",
                                   value) if len(c) >= 2 and valid_sni(c)]
    if cands:
        return max(cands, key=len).lower()
    return None


def tls_sni_for(node):
    """trojan / vless+tls|reality 节点返回 TLS SNI（做握手探活），否则 None。"""
    if node["proto"] == "trojan":
        query = urllib.parse.parse_qs(
            urllib.parse.urlparse(node["uri"]).query)
        return (clean_sni((query.get("sni") or query.get("peer") or [""])[0])
                or valid_sni(node["host"]))
    if node["proto"] == "vless":
        query = urllib.parse.parse_qs(
            urllib.parse.urlparse(node["uri"]).query)
        security = (query.get("security") or [""])[0].lower()
        # v6: Reality 只测 TCP。Reality 服务端对未鉴权 TLS 转发到
        # 伪装站，预筛握手多一个 RTT 与失败模式（伪装站不可达/
        # 超时即误杀 JP/HK 候选），而 sing-box 真测会验全链路，
        # 预筛只需过滤死 IP/端口。vless+tls 仍做握手探活。
        if security == "tls":
            return clean_sni((query.get("sni") or [""])[0]) or valid_sni(node["host"])
    return None


def tcp_latency(node, timeout):
    """
    TCP 连接耗时 ms；trojan/vless-tls 再做 TLS 握手探活（过滤假监听端口）。
    失败返回 None。
    """
    timeout = min(float(timeout), 3.0)
    start = time.perf_counter()
    deadline = start + timeout
    try:
        sock = socket.create_connection((node["host"], node["port"]),
                                        timeout=timeout)
    except Exception:
        return None
    try:
        sni = tls_sni_for(node)
        if sni:
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            sock.settimeout(max(0.1, deadline - time.perf_counter()))
            with ctx.wrap_socket(sock, server_hostname=sni):
                pass
        else:
            sock.close()
    except Exception:
        try:
            sock.close()
        except OSError:
            pass
        return None
    return round((time.perf_counter() - start) * 1000)


_FP_PARAM_RE = re.compile(
    r"(?i)(^|[?&])(fp|fingerprint|tls-profile)=[^&#]*")


_VALID_ALPN = {"h2", "http/1.1", "h3", "http/1.0", "spdy/3.1"}
_DROP_PARAMS = {"packetencoding", "packet-encoding", "headertype",
                "header-type"}


def clean_alpn(value):
    """只保留合法 ALPN token；乱码/空值返回空串（调用处删参数）。"""
    keep = [a.strip().lower() for a in
            urllib.parse.unquote(str(value or "")).split(",")
            if a.strip().lower() in _VALID_ALPN]
    return ",".join(dict.fromkeys(keep))


def normalize_fp_uri(uri):
    """输出订阅时规范化 query（2026-12-23 QX 仅 1 有效诊断修复）：
    - TLS 指纹统一降级 chrome（Loon 旧版不认 chrome147）；
    - 删除 packetEncoding/headerType（QX 不认/语义冲突）；
    - alpn 只留合法 token，乱码整项删除；
    - type=raw 归一为 type=tcp（QX 认 tcp，raw 兼容不一）；
    - sni/peer 畸形（网址/emoji/非法字符）清洗为合法域名，
      提不出就删参数，节点保留（见 clean_sni）。
    其余参数与编码原样保留；vmess JSON 字段由调用处同样清理。
    """
    base, sep, frag = uri.partition("#")
    base = _FP_PARAM_RE.sub(
        lambda m: f"{m.group(1)}{m.group(2).lower()}=chrome", base)
    if "?" in base:
        head, _, query = base.partition("?")
        pairs = []
        for pair in query.split("&"):
            if not pair:
                continue
            key, eq, val = pair.partition("=")
            lk = urllib.parse.unquote(key).strip().lower()
            if lk in _DROP_PARAMS:
                continue
            if lk == "alpn":
                cleaned = clean_alpn(val)
                if not cleaned:
                    continue
                pair = key + "=" + urllib.parse.quote(cleaned, safe=",/")
            elif lk == "type" and urllib.parse.unquote(val).lower() == "raw":
                pair = key + "=tcp"
            elif lk in ("sni", "peer", "servername", "server-name"):
                # 畸形 SNI 清洗保留节点：网址取 host、剥 emoji；
                # 提不出合法域名就删参数（客户端用 host/IP 兜底）
                cleaned = clean_sni(val)
                if not cleaned:
                    continue
                pair = key + "=" + urllib.parse.quote(cleaned, safe="")
            pairs.append(pair)
        base = head + ("?" + "&".join(pairs) if pairs else "")
    return base + sep + frag


def rename_with_latency(node):
    """节点名加 [延迟 地区 传输] 前缀，保留原名供 QX 地区正则分组；
    用户 QX 实测后能直接报活的是哪类。vmess 改 JSON 内 ps。
    输出前指纹统一降级 chrome，保 Loon/QX 通用（见 normalize_fp_uri）。"""
    uri = node["uri"]
    region = node.get("region_eff") or node.get("region") or "OTHER"
    tclass = node.get("tclass") or transport_class(node)
    lat = f"{node['latency']}ms " if node["latency"] is not None else ""
    prefix = f"[{lat}{region} {tclass}] "
    if node["proto"] == "vmess":
        cfg = vmess_cfg(uri)
        if cfg is not None:
            if cfg.get("fp"):
                cfg["fp"] = "chrome"
            for k in list(cfg):
                if str(k).lower() in _DROP_PARAMS:
                    del cfg[k]
            if "alpn" in cfg:
                cfg["alpn"] = clean_alpn(cfg.get("alpn"))
                if not cfg["alpn"]:
                    del cfg["alpn"]
            if str(cfg.get("net", "")).lower() == "raw":
                cfg["net"] = "tcp"
            if cfg.get("sni"):
                cfg["sni"] = clean_sni(str(cfg["sni"])) or ""
            cfg["ps"] = (prefix + str(cfg.get("ps", ""))).strip()
            body = base64.b64encode(
                json.dumps(cfg, ensure_ascii=False).encode()).decode()
            return "vmess://" + body
        return uri
    base = normalize_fp_uri(uri).split("#", 1)[0]
    label = f"{prefix}{node['name']}".strip()
    if not node["name"]:
        label = f"{prefix}{region} {node['proto']}".strip()
    return base + "#" + urllib.parse.quote(label)


# ---------------------------------------------------------------------------
# v5 国内可达性评分：地域与协议/传输权重压过海外延迟。
# v4 国内实测（8/80 有效）活的全是 JP/HK 的 VLESS Reality，
# ss/hy2/明文/非 Reality TLS 基本全灭；活节点的海外真测延迟
# 622-1575ms、国内只有 131-416ms，海外延迟与国内可用性反相关。
# 因此 Reality 与 JP/HK 的权重再拉开，海外延迟只作同层内弱排序；
# 最终选择与真测候选另有显式分层（selection_tier），不只靠评分。
# ---------------------------------------------------------------------------
NEAR_CN = {"HK", "TW", "JP", "SG", "KR", "MO"}
# v5 分层：第一层 JP/HK（实测活的都在这），第二层 SG/KR/TW
JP_HK = {"JP", "HK"}
NEAR_ASIA2 = {"SG", "KR", "TW", "MO"}  # v6: MO 与 SG/KR/TW 同层（原压 tier2）
ASIA_OTHER = {"VN", "TH", "MY", "ID", "PH", "IN", "KH", "LA", "MM", "BN"}
# 已知远地区（名字或 IP 地理判定）：Reality 仍可作第三层填充
FAR_REGIONS = {"US", "CA", "GB", "DE", "FR", "NL", "CH", "SE", "FI",
               "PL", "ES", "IT", "AU", "BR", "AE", "TR", "RU", "IR"}

TRANSPORT_SCORE = {
    "reality": -1200,  # Reality：v4 国内实测唯一活的类型，权重拉满
    "ws-tls": -500,    # ws+TLS：可走 CDN，IP 被墙时靠域名/CDN 续命
    "tls": -450,       # trojan / vless+TLS / vmess+TLS
    "plain": 250,      # vmess 无 TLS / vless 无加密
    "ss": 350,         # ss 无 TLS 伪装，特征明显
    "hy2": 500,        # UDP：国内易限速/拦截
}
CF_HTTPS_PORTS = {443, 8443, 2053, 2083, 2087, 2096}


def transport_class(node):
    """协议/传输分类：reality / ws-tls / tls / plain / ss / hy2。"""
    proto, uri = node["proto"], node["uri"]
    try:
        if proto == "hysteria2":
            return "hy2"
        if proto == "ss":
            return "ss"
        if proto == "vmess":
            cfg = vmess_cfg(uri) or {}
            tls = str(cfg.get("tls", "")).lower() == "tls"
            ws = str(cfg.get("net", "tcp")).lower() == "ws"
            if tls:
                return "ws-tls" if ws else "tls"
            return "plain"
        q = qparams(uri)
        security = (q.get("security") or "").lower()
        ws = (q.get("type") or "tcp").lower() == "ws"
        if proto == "vless" and security == "reality":
            return "reality"
        if proto == "trojan":
            # trojan 默认 TLS（security 缺省或 tls）；显式 none 才是明文
            if security == "none":
                return "plain"
            return "ws-tls" if ws else "tls"
        if proto == "vless":
            if security == "tls":
                return "ws-tls" if ws else "tls"
            return "plain"
    except Exception:
        pass
    return "plain"


def region_from_host(host):
    """域名本身的地域线索：ccTLD 与独立标签（hk./jp1. 等）。判定不了 None。"""
    host = (host or "").lower()
    for tld, code in ((".hk", "HK"), (".tw", "TW"), (".jp", "JP"),
                      (".sg", "SG"), (".kr", "KR")):
        if host.endswith(tld):
            return code
    m = re.search(r"(?:^|[.-])(hk|tw|jp|sg|kr)(?:\d*)(?:[.-]|$)", host)
    if m:
        return m.group(1).upper()
    return None


def effective_region(node):
    """地区判定优先级：IP 地理 > 节点名 > 域名线索 > OTHER（未知不误杀）。"""
    return (node.get("geo") or node.get("region_eff")
            or (node["region"] if node.get("region") not in (None, "OTHER")
                else region_from_host(node["host"]) or "OTHER"))


def is_taiwan(n):
    """台湾判定：IP 地理 TW 优先，其次名字/域名判定、台湾专源。"""
    return (n.get("geo") == "TW" or effective_region(n) == "TW"
            or n.get("source") == "passionsu-tw")


def region_score(region):
    if region in JP_HK:
        return -700   # v5：实测活的 JP/HK 单独一档
    if region in NEAR_ASIA2 or region == "MO":
        return -500
    if region in ASIA_OTHER:
        return -250
    if region in FAR_REGIONS:
        return 300
    return 0  # OTHER/未知：不奖励也不重罚，靠传输档位决定


def selection_tier(n):
    """v5 分层（越小越优先），最终选择与真测候选共用：
    0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它地区 Reality，
    3=非 Reality（只在 Reality 不足 min-alive 近乎为空时补位）。"""
    tclass = n.get("tclass") or transport_class(n)
    if tclass != "reality":
        return 3
    region = effective_region(n)
    if region in JP_HK:
        return 0
    if region in NEAR_ASIA2:
        return 1
    return 2


def score(n):
    """国内可达性评分，越小越优先。海外延迟只作同层内弱排序：
    v4 活的 JP/HK Reality 海外延迟 622-1575ms、国内 131-416ms，
    海外延迟高恰恰常意味着离大陆近，权重压到封顶 100 分。"""
    tclass = n.get("tclass") or transport_class(n)
    region = effective_region(n)
    sc = TRANSPORT_SCORE.get(tclass, 250) + region_score(region)
    if n.get("latency") is not None:
        sc += min(n["latency"], 1000) * 0.1
        # 2026-12-21 失效批：真测延迟 4-6.5s 的节点靠地区层优先
        # 挤进 80 个（封顶 100 分后与 1s 节点同分）。>1.5s 已不是
        # 海外距离能解释的，多半过载/重试，额外罚分且不封顶太低。
        if n["latency"] > 1500:
            sc += min(n["latency"] - 1500, 5000) * 0.06
    else:
        sc += 50  # 未测（预筛阶段）中性值
    sc += SOURCE_RANK.get(n.get("source", ""), 9) * 6
    sc -= n.get("fb_boost", 0)  # 国内反馈活/解锁加权（衰减）
    # 多源同时出现/历史入选也意味着公开曝光久、更易被墙；
    # 2026-12-21 前加分过重（最高 -80/-75）会把同一批老节点
    # 轮轮留住。只保留弱信号，不再压过延迟与多样性。
    sc -= min(n.get("seen", 1) - 1, 2) * 10
    sc -= min(n.get("history", 0), 2) * 10
    if n["host"].endswith((".workers.dev", ".pages.dev")):
        sc += 120  # CF 免费 Worker 域名易被墙/限流（ws-tls 档位仍可入选）
    if n["port"] == 443:
        sc -= 80
    elif n["port"] in CF_HTTPS_PORTS:
        sc -= 40
    elif n["port"] > 10000:
        sc += 40   # 高位随机端口更像代理、更易被拦
    return sc


def candidate_group(n):
    """v6 真测候选分组（越小越先进真测池），比最终分层更细：
    0=JP/HK Reality，1=未知地区 Reality（名字/域名/geo 都没判出，
    可能是 JP/HK，期望值高于已知 SG/KR——v5 活的仍以 JP/HK 为主），
    2=SG/KR/TW/MO Reality，3=亚洲其它 Reality，4=已知远地区
    Reality，5=非 Reality。最终选择仍用 selection_tier
    （已知近区排在未知之前），候选池 1200 两者通常都装得下，
    分组只决定边缘名额给谁。"""
    tclass = n.get("tclass") or transport_class(n)
    if tclass != "reality":
        return 5
    region = effective_region(n)
    if region in JP_HK:
        return 0
    if region == "OTHER":
        return 1
    if region in NEAR_ASIA2:
        return 2
    if region in ASIA_OTHER:
        return 3
    return 4


def geo_priority(n):
    """geo 查询的信息价值排序（越小越先查）：
    0=未知 Reality（判出 JP/HK 直接进第一层，价值最高），
    1=已命名 JP/HK Reality（验假名：名字写日本、IP 在美国的
    节点靠 geo 才能剔出 tier0），2=SG/KR/TW/MO Reality，
    3=其它 Reality，4=非 Reality。v5 按评分排，已命名 JP/HK
    评分最低先占满 geo 名额，未知 Reality 反而查不到。"""
    tclass = n.get("tclass") or transport_class(n)
    if tclass != "reality":
        return 4
    region = effective_region(n)
    if region == "OTHER":
        return 0
    if region in JP_HK:
        return 1
    if region in NEAR_ASIA2:
        return 2
    return 3


def sorted_for_geo(nodes):
    for n in nodes:
        n.setdefault("tclass", transport_class(n))
    return sorted(nodes, key=lambda n: (geo_priority(n), score(n)))


def resolve_unknown_domains(nodes, max_hosts=800, workers=64,
                            deadline_s=35):
    """v6: 域名主机的 Reality 节点先 DNS 解析，解析 IP 供 geo 查询。
    v5 只查 IP 字面量主机，域名主机（VPS 常用域名）地区全靠名字，
    名字没写地区就永远压在未知组。Reality 需直连服务端 TLS，
    域名一般直指 VPS 而非 CDN anycast，解析 IP 地理可信度可接受
    （与 IP 字面量同等对待）。只解析 geo 优先级 0-2 的 Reality
    域名（未知/JP/HK/SG/KR/TW/MO），按优先级截断 max_hosts 个
    唯一域名；守护线程+总时限，DNS 卡死不拖主流程；解析到
    私有/保留地址丢弃。返回拿到 resolved_ip 的节点数。"""
    by_host = {}
    for n in sorted_for_geo(nodes):
        if geo_priority(n) > 2:
            continue
        try:
            ipaddress.ip_address(n["host"])
            continue  # IP 字面量不用解析
        except ValueError:
            pass
        by_host.setdefault(n["host"], []).append(n)
        if len(by_host) >= max_hosts:
            break
    if not by_host:
        return 0
    q = queue.Queue()
    for host in by_host:
        q.put(host)
    resolved = {}
    done_count = [0]
    lock = threading.Lock()

    def worker():
        while True:
            try:
                host = q.get_nowait()
            except queue.Empty:
                return
            try:
                ip = socket.gethostbyname(host)
                addr = ipaddress.ip_address(ip)
                if addr.is_private or addr.is_loopback or \
                        addr.is_reserved or addr.is_multicast:
                    continue
                with lock:
                    resolved[host] = ip
            except Exception:
                continue
            finally:
                with lock:
                    done_count[0] += 1

    threads = [threading.Thread(target=worker, daemon=True)
               for _ in range(max(1, workers))]
    for t in threads:
        t.start()
    end = time.time() + deadline_s
    while time.time() < end and done_count[0] < len(by_host):
        time.sleep(0.1)
    done = 0
    for host, ip in resolved.items():
        for n in by_host[host]:
            n["resolved_ip"] = ip
            done += 1
    log(f"  域名解析：{len(resolved)}/{len(by_host)} 个 Reality "
        f"域名主机解析成功，{done} 个节点可查 geo")
    return done


def enrich_geo(nodes, max_hosts=1800, deadline_s=300):
    """批量查地理（ip-api.com 免费批量接口，HTTP、每批<=100、
    15 次/分钟、无需 key）。查询对象：IP 字面量主机 + v6 域名
    解析出的 resolved_ip。按 geo_priority 排序截断 max_hosts
    （v5 为 1200/75s；1800 个主机 18 批，批间 sleep 4.2s 共
    约 71s，deadline 130s 留足请求时间；workflow 总时限 30
    分钟、v5 全程 2m31s，余量充足）。任何失败（接口挂/限流/
    超时）直接放弃剩余批次，保留名字判定，绝不拖垮主流程。
    返回成功判定数。"""
    ip_nodes = {}
    # 2026-12-25 台湾配额：真台湾活节点多是 vmess/ss 非 Reality，
    # 名字常不标台湾、靠 IP 地理才认得出。Reality 名额之外再单独
    # 给非 Reality IP 主机 2000 个 geo 名额（按评分优先），否则
    # 台湾配额无米下锅。批间 sleep 4.2s，总时长约 +90s，deadline
    # 已放宽到 300s，workflow 30 分钟时限内。
    non_reality_hosts = 0
    for n in sorted_for_geo(nodes):
        lookup = n.get("resolved_ip") or n["host"]
        try:
            ipaddress.ip_address(lookup)
        except ValueError:
            continue
        is_reality = (n.get("tclass") or transport_class(n)) == "reality"
        if lookup not in ip_nodes:
            if is_reality and len(ip_nodes) - non_reality_hosts >= max_hosts:
                continue
            if not is_reality and non_reality_hosts >= 2000:
                continue
            if not is_reality:
                non_reality_hosts += 1
        ip_nodes.setdefault(lookup, []).append(n)
    hosts = list(ip_nodes)
    if not hosts:
        return 0
    done = 0
    end = time.time() + deadline_s
    for i in range(0, len(hosts), 100):
        if time.time() > end:
            log("  geo 查询超时，剩余批次放弃（保留名字判定）")
            break
        batch = hosts[i:i + 100]
        body = json.dumps([{"query": h,
                            "fields": "status,countryCode,query"}
                           for h in batch]).encode()
        req = urllib.request.Request(
            "http://ip-api.com/batch", data=body,
            headers={"Content-Type": "application/json",
                     "User-Agent": "node-harvest/6"})
        try:
            with urllib.request.urlopen(req, timeout=8) as resp:
                results = json.loads(resp.read().decode("utf-8", "ignore"))
        except Exception as exc:
            log(f"  geo 查询失败（{type(exc).__name__}），放弃 geo，"
                f"保留名字判定")
            break
        for item in results if isinstance(results, list) else []:
            if item.get("status") == "success" and item.get("countryCode"):
                for n in ip_nodes.get(item.get("query"), []):
                    n["geo"] = item["countryCode"]
                    done += 1
        if i + 100 < len(hosts):
            time.sleep(4.2)  # 免费批量接口 15 次/分钟
    log(f"  geo 判定完成：{done} 个节点拿到 IP 地理国家")
    return done


# 非 Reality 补位顺序（仅 Reality 不足 min-alive 时用）：
# ws-tls/tls 最接近正常 HTTPS，其次明文/ss，hy2(UDP) 最后。
BACKFILL_ORDER = {"ws-tls": 0, "tls": 1, "plain": 2, "ss": 3, "hy2": 4}


def should_fail_closed(passed_count, selected_count, limit, min_alive):
    """fail-closed 判定（v3/v4 保留）：真测通过太少、或最终选出
    太少时不覆盖旧订阅。limit 本身小于 min-alive 时以 limit 为准。"""
    floor = min(limit, min_alive)
    return passed_count < min_alive or selected_count < floor


def select_top(nodes, limit, min_alive=20):
    """
    v5 优选：只选 Reality，分层填充（见 selection_tier）：
    JP/HK Reality -> SG/KR/TW/MO Reality -> 其它地区 Reality。
    - Reality 通过数 >= min-alive 时，哪怕不足 limit 也不拿
      ss/hy2/明文/非 Reality TLS 凑数——v4 国内实测这些基本全灭，
      凑满 80 只增加 QX 测速负担，不增加有效数。
    - 只有 Reality < min-alive、订阅会近乎为空时，才按
      ws-tls -> tls -> plain -> ss -> hy2 补到 min-alive 为止
      （不补到 limit）；补完仍 < min-alive 由 main fail-closed。
    - 单主机 <=2 保 IP 多样性（一个 IP/供应商被墙不全灭）；
      v4 的单地区 30%、单协议 55% 上限取消——那会把 JP/HK
      Reality 压到每地区 24 个，与"全选 JP/HK Reality"相悖。
      层内先按主机限额选，整层选完仍不足才放宽主机限额回填
      同层 Reality，仍排在非 Reality 补位之前。
    输出顺序按 (层, 评分)，QX 里靠前的更可能活。
    2026-12-21 失效批修复（仍选满 limit，不收紧总数门槛）：
    当批 80 个里大量同 host:port 不同凭据重复、同 /24 扎堆，
    且真测 4-6.5s 节点靠地区层优先入选；端点/网段被墙即成片
    失效。改为先严格多样性填充（同端点 1、单主机 2、单 /24 3），
    选不满才逐级放宽；真测 >2.5s 降一档、>4s 降两档排序，
    让下一层低延迟节点先补位，高延迟只在名额有余时入选。
    """
    for n in nodes:
        n.setdefault("tclass", transport_class(n))
        n["region_eff"] = effective_region(n)
        n["tier"] = selection_tier(n)

    def port_rank(n):
        # 443 优先（最像正常 HTTPS），其次 CF HTTPS 端口/普通端口，
        # 高位端口最后且另有限额（见 try_add）。
        if n["port"] == 443:
            return 0
        if n["port"] in CF_HTTPS_PORTS:
            return 1
        return 3 if n["port"] > 10000 else 2

    def rank_key(n):
        lat = n.get("latency") or 0
        bump = 2 if lat > 4000 else (1 if lat > 2500 else 0)
        return (-n.get("fb_rank", 0), n["tier"] + bump,
                port_rank(n), score(n))

    ranked = sorted(nodes, key=rank_key)
    selected, chosen = [], set()
    host_count, net_count, endpoint_count = Counter(), Counter(), Counter()
    cred_count = Counter()
    source_count = Counter()  # 修复5：单源上限，防barabama一源占近半
    high_port_count = [0]
    high_port_cap = max(1, limit // 4)  # 高位端口最多占 1/4

    def cred_of(n):
        """同 uuid+pbk = 同一服务端凭据（换 IP/端口的镜像），最多 2。
        无 uuid 的协议不套此限额。"""
        try:
            if n["proto"] == "vmess":
                cfg = vmess_cfg(n["uri"]) or {}
                uuid = str(cfg.get("id", "")).lower()
                return (uuid, "") if uuid else None
            uuid = urllib.parse.unquote(
                urllib.parse.urlparse(n["uri"]).username or "").lower()
            if not UUID_RE.match(uuid):
                return None
            return (uuid, (qparams(n["uri"]).get("pbk") or "").strip())
        except Exception:
            return None

    def net_of(n):
        host = n.get("resolved_ip") or n["host"]
        try:
            ip = ipaddress.ip_address(host)
            return str(ipaddress.ip_network(f"{ip}/24", strict=False)) \
                if ip.version == 4 else str(ip)
        except ValueError:
            return n["host"]

    def try_add(n, host_cap=2, net_cap=3, endpoint_cap=1, source_cap=None,
                quota=False):
        if not latency_ok(n):
            return False
        key = dedupe_key(n)
        if key in chosen:
            return False
        endpoint = (n["host"], n["port"])
        if endpoint_cap and endpoint_count[endpoint] >= endpoint_cap:
            return False
        if host_cap and host_count[n["host"]] >= host_cap:
            return False
        # 硬上限（任何放宽轮都不突破）：单 /24 <=4、同 uuid+pbk <=2、
        # 高位端口 <= limit/4。2026-12-23 QX 仅 1 有效：旧版最后
        # 一轮 (0,0,0) 无限制放宽，同凭据镜像+同网段扎堆把 80
        # 名额填满，服务端/网段被墙即成片失效。
        if net_count[net_of(n)] >= min(net_cap or 4, 4):
            return False
        if source_cap and source_count[n.get("source","")] >= source_cap:
            return False
        cred = cred_of(n)
        if cred and cred_count[cred] >= 2:
            return False
        if (not quota and n["port"] > 10000
                and high_port_count[0] >= high_port_cap):
            return False
        chosen.add(key)
        selected.append(n)
        host_count[n["host"]] += 1
        net_count[net_of(n)] += 1
        endpoint_count[endpoint] += 1
        source_count[n.get("source","")] += 1
        if cred:
            cred_count[cred] += 1
        if n["port"] > 10000:
            high_port_count[0] += 1
        return True

    # 2026-12-23 修复：逐层放宽限额后再进下一层。旧逻辑先用
    # 严格限额扫全部层，tier2 远地区先把 80 名额填满，被 /24
    # 限额挡住的 JP/HK(tier0) 永远等不到放宽轮（实测 tier0
    # 真测通过 38 只入选 19、tier2 占 35，国内成片失效）。
    # 另加延迟硬门槛：tier2 >1500ms、tier1 >2500ms 不入选
    # （海外真测已这么慢，国内基本不可达）；tier0 不设硬门槛
    # （JP/HK 海外延迟高、国内反而低）。选不满 limit 不凑数。
    def latency_ok(n):
        # 仅保留 QX 可用：延迟必须实测且 <=3000ms，无实测不入选
        lat = n.get("latency")
        return lat is not None and lat <= QX_CHECK_TIMEOUT_MS
    # 2026-12-23 修复3：Reality 公开池国内成片被封（80 仅 2 有效），
    # Reality 上限 limit/2，另一半给 ws-tls/tls(trojan/vmess+TLS)，
    # ss/hy2 各限 10；非 Reality 不足时 Reality 回填补满。
    reality_cap = max(1, limit // 2)
    # 扩300（2026-12-23）：单源上限缩放——80时与修复5一致(20/30)，
    # 300时收紧为50/75/100，防单源克隆占大半；/24<=4、同凭据<=2、
    # 同端点1 等多样性硬上限不缩放。选不满不凑克隆。
    src_cap1 = max(8, limit // 4) if limit <= 80 else limit // 6
    src_cap2 = max(12, limit * 3 // 8) if limit <= 80 else limit // 4
    src_cap3 = None if limit <= 80 else max(20, limit // 3)
    # 2026-12-25 台湾配额（用户要求加池实测）：真测通过的台湾节点
    # 先保 7 个不同端点（同端点只取 1，克隆不占位），绕过高位
    # 端口/ss 等配额上限（台湾活节点全是高位端口 vmess/ss，不绕
    # 永远进不来）；同主机<=2、单/24<=4、同凭据<=2 仍生效。
    # QX(300) 与 Loon(通用) 两边 select_top 都保，用户两边可测。
    tw_got = 0
    for n in ranked:
        if tw_got >= 7 or len(selected) >= limit:
            break
        if is_taiwan(n) and try_add(n, 2, 4, 1, quota=True):
            tw_got += 1
    if tw_got:
        log(f"  台湾配额入选 {tw_got} 个（不同端点）")
    # 国内反馈活节点优先入选（解锁最高），不受地区层与 Reality 上限
    # 挤压：国内实测活 > 海外分层猜测。多样性硬上限仍生效。
    for n in ranked:
        if len(selected) >= limit:
            break
        if n.get("fb_rank"):
            try_add(n, 2, 4, 1)
    def reality_full():
        # Reality 上限只约束无反馈节点；反馈活节点不占上限名额
        return sum(1 for n in selected
                   if n["tier"] < 3 and not n.get("fb_rank")) >= reality_cap
    for tier in (0, 1, 2):
        for host_cap, net_cap, endpoint_cap, source_cap in (
                (2, 3, 1, src_cap1), (2, 4, 1, src_cap2), (4, 4, 2, src_cap3)):
            for n in ranked:
                if reality_full():
                    break
                if n["tier"] == tier and latency_ok(n):
                    try_add(n, host_cap, net_cap, endpoint_cap, source_cap)
            if reality_full():
                break
        if reality_full():
            break
    # 非 Reality 配额填充到 limit
    backfill = sorted(
        (n for n in ranked if n["tier"] == 3),
        key=lambda n: (BACKFILL_ORDER.get(n["tclass"], 9),
                       0 if effective_region(n) in NEAR_CN else 1,
                       score(n)))
    tclass_count = Counter()
    for host_cap, net_cap, endpoint_cap, source_cap in ((2, 3, 1, src_cap1), (4, 4, 2, src_cap2)):
        for n in backfill:
            if len(selected) >= limit:
                break
            cap = {"ss": max(10, limit // 8), "hy2": max(10, limit // 8),
                   "plain": max(5, limit // 16)}.get(n["tclass"])
            if cap and tclass_count[n["tclass"]] >= cap:
                continue
            if try_add(n, host_cap, net_cap, endpoint_cap, source_cap):
                tclass_count[n["tclass"]] += 1
    # 仍不足：Reality 超上限回填
    if len(selected) < limit:
        for tier in (0, 1, 2):
            for host_cap, net_cap, endpoint_cap in ((2, 4, 1), (4, 4, 2)):
                for n in ranked:
                    if len(selected) >= limit:
                        break
                    if n["tier"] == tier and latency_ok(n):
                        try_add(n, host_cap, net_cap, endpoint_cap, src_cap3)
    floor = min(limit, min_alive)
    if len(selected) < floor:
        backfill = sorted(
            (n for n in ranked if n["tier"] == 3),
            key=lambda n: (BACKFILL_ORDER.get(n["tclass"], 9), score(n)))
        for host_cap, net_cap, endpoint_cap in ((2, 3, 1), (4, 4, 2)):
            for n in backfill:
                if len(selected) >= floor:
                    break
                try_add(n, host_cap, net_cap, endpoint_cap)
            if len(selected) >= floor:
                break
    selected.sort(key=rank_key)
    return selected[:limit]


def select_dual(passed, limit, min_alive=20, qx_limit=None):
    """双订阅优选，返回 (通用, QX专用)，两边各尽量选满 limit。

    - QX 专用：全量 passed（含 reality+ws）按 select_top 优选。
    - 通用（Loon/QX）：先剔 reality+ws 再按同一规则优选，名额由
      其余 tcp/raw 等节点补位——不是从 QX 的 80 里删 ws 剩多少
      算多少，passed 里非 ws 足够时通用同样满 limit。
    两次 select_top 共用同一批 node dict（只写 tier/region_eff
    等派生字段），互不影响。"""
    qx_selected = select_top(passed, qx_limit or limit, min_alive=min_alive)
    common_pool = [n for n in passed if not is_reality_ws(n)]
    common_selected = select_top(common_pool, limit, min_alive=min_alive)
    return common_selected, qx_selected


def test_with_deadline(nodes, timeout, workers, deadline_s):
    """守护线程池测速：DNS/TLS 卡死也拖不住主进程。
    超过 deadline_s 放弃未完成节点，用已完成结果优选。"""
    q = queue.Queue()
    for n in nodes:
        q.put(n)
    done = [0]
    lock = threading.Lock()

    def worker():
        while True:
            try:
                node = q.get_nowait()
            except queue.Empty:
                return
            try:
                node["latency"] = tcp_latency(node, timeout)
            except Exception:
                node["latency"] = None
            with lock:
                done[0] += 1

    threads = [threading.Thread(target=worker, daemon=True)
               for _ in range(max(1, workers))]
    for t in threads:
        t.start()
    end = time.time() + deadline_s
    last_report = 0
    while time.time() < end:
        if done[0] >= len(nodes):
            break
        if time.time() - last_report >= 15:
            log(f"  测速进度 {done[0]}/{len(nodes)}")
            last_report = time.time()
        time.sleep(0.2)
    if done[0] < len(nodes):
        log(f"警告：测速超时，放弃 {len(nodes)-done[0]} 个未完成节点")
    return done[0]



# ---------------------------------------------------------------------------
# v3: sing-box 真连通测试
# v2 只测 TCP/TLS 握手：Cloudflare 边缘 IP/workers.dev 任意 SNI 都能完成
# TLS 握手，密码/路径早已失效的节点也被判存活，导致 QX 导入 75 个 0 有效。
# v3 把候选节点逐个转成 sing-box outbound，经本地 mixed 入站真发
# generate_204 请求（协议鉴权+转发全链路），两次成功才算有效。
# ---------------------------------------------------------------------------
SS_METHODS = {
    "aes-128-gcm", "aes-256-gcm", "chacha20-ietf-poly1305",
    "xchacha20-ietf-poly1305", "2022-blake3-aes-128-gcm",
    "2022-blake3-aes-256-gcm", "2022-blake3-chacha20-poly1305",
}
VMESS_CIPHERS = {"auto", "none", "zero", "aes-128-gcm", "chacha20-poly1305"}
UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")
UTLS_FPS = {"chrome", "firefox", "safari", "ios", "android", "edge",
            "360", "qq", "random", "randomized"}


def qparams(uri):
    return {k: v[0] for k, v in
            urllib.parse.parse_qs(urllib.parse.urlparse(uri).query).items()}


def vmess_cfg(uri):
    body = uri.split("://", 1)[1].split("#", 1)[0]
    raw = b64decode_loose(body)
    if not raw:
        return None
    try:
        return json.loads(raw.decode("utf-8", "ignore"))
    except Exception:
        return None


def ss_credentials(uri):
    """-> (method, password, plugin) 或 None。兼容 SIP002 与旧式整段 base64。"""
    rest = uri.split("://", 1)[1]
    query = ""
    if "#" in rest:
        rest = rest.split("#", 1)[0]
    if "?" in rest:
        rest, query = rest.split("?", 1)
    plugin = (urllib.parse.parse_qs(query).get("plugin") or [""])[0]
    if "@" in rest:
        userinfo = rest.rsplit("@", 1)[0]
        raw = b64decode_loose(urllib.parse.unquote(userinfo))
        if raw and b":" in raw:
            method, password = raw.decode("utf-8", "ignore").split(":", 1)
        elif ":" in urllib.parse.unquote(userinfo):
            method, password = urllib.parse.unquote(userinfo).split(":", 1)
        else:
            return None
    else:
        raw = b64decode_loose(rest)
        if not raw:
            return None
        decoded = raw.decode("utf-8", "ignore")
        if "@" not in decoded or ":" not in decoded.rsplit("@", 1)[0]:
            return None
        method, password = decoded.rsplit("@", 1)[0].split(":", 1)
    return method.strip().lower(), password, plugin



# ---------------------------------------------------------------------------
# 国内反馈黑名单（2026-12-23）：QX 脚本 node-feedback.js 在手机上逐节点
# 指定 policy 真测（generate_204 活/死 + Google/AI 解锁），结果合并进
# 仓库 node-feedback.json。海外真测测不出国内被墙，手机反馈是唯一
# 国内口径：dead(7天内) 直接排除，alive 保留加权，alive+解锁最高。
# key 只含 host:port + 凭据 djb2 摘要，不存明文凭据；uri 字段存的是
# 已在公开订阅里出现过的公开节点 URI（源下架后靠它保留活节点）。
# ---------------------------------------------------------------------------
FB_DEAD_TTL = 7 * 86400
FB_ALIVE_TTL = 14 * 86400

def _djb2(text):
    h = 5381
    for ch in text.encode("utf-8", "ignore"):
        h = ((h * 33) + ch) & 0xFFFFFFFF
    return format(h, "08x")

def feedback_key(node):
    """跨批次稳定键，QX 脚本同算法复刻。"""
    proto, uri = node["proto"], node["uri"]
    cred, pbk = "", ""
    try:
        if proto == "vmess":
            cred = str((vmess_cfg(uri) or {}).get("id", "")).lower()
        elif proto == "ss":
            c = ss_credentials(uri)
            cred = f"{c[0]}:{c[1]}" if c else ""
        else:
            cred = urllib.parse.unquote(
                urllib.parse.urlparse(uri).username or "")
            pbk = (qparams(uri).get("pbk") or "").strip()
    except Exception:
        pass
    return (f"{node['host']}:{node['port']}/"
            + _djb2(f"{proto}|{cred}|{pbk}"))

def load_feedback(path):
    try:
        data = json.load(open(path, encoding="utf-8"))
        nodes = data.get("nodes") if isinstance(data, dict) else None
        return nodes if isinstance(nodes, dict) else {}
    except Exception:
        return {}

def fb_annotate(node, feedback, now=None):
    """给节点打 fb_rank(0无/1活/2活+解锁) 与 fb_boost(评分减分)；
    返回 'dead' 表示黑名单内应排除。"""
    now = now or time.time()
    node["fb_rank"] = 0
    node["fb_boost"] = 0
    entry = feedback.get(feedback_key(node))
    if not isinstance(entry, dict):
        return None
    age = now - float(entry.get("ts") or 0)
    if entry.get("s") == "dead":
        return "dead" if age < FB_DEAD_TTL else None
    if entry.get("s") == "alive" and age < FB_ALIVE_TTL:
        decay = max(0.0, 1.0 - age / FB_ALIVE_TTL)
        unlock = entry.get("unlock") or {}
        both = bool(unlock.get("google") and unlock.get("ai"))
        node["fb_rank"] = 2 if both else 1
        node["fb_boost"] = (700 if both else 400) * decay
        if unlock.get("google") and not both:
            node["fb_boost"] += 100 * decay
    return None

def merge_feedback(feedback, updates, now=None):
    """updates: {key: entry}，最新 ts 胜；清理过期，封顶 2000 条。"""
    now = now or time.time()
    out = dict(feedback)
    for key, entry in updates.items():
        old = out.get(key)
        if not old or float(entry.get("ts") or 0) >= float(old.get("ts") or 0):
            merged = dict(old or {})
            merged.update(entry)
            if old and "unlock" in old and "unlock" not in entry:
                merged["unlock"] = old["unlock"]
            out[key] = merged
    out = {k: v for k, v in out.items()
           if now - float(v.get("ts") or 0) <
           (FB_DEAD_TTL if v.get("s") == "dead" else FB_ALIVE_TTL)}
    if len(out) > 2000:
        keep = sorted(out.items(),
                      key=lambda kv: float(kv[1].get("ts") or 0),
                      reverse=True)[:2000]
        out = dict(keep)
    return out

def save_feedback(path, feedback, now=None):
    data = {"version": 1, "updated": int(now or time.time()),
            "nodes": feedback}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, sort_keys=True)
        fh.write("\n")

def is_reality_ws(node):
    """security=reality 且 type=ws 的节点：Loon 不支持该组合，
    订阅更新后延迟测试显示 Failed（2026-12-19 实测，80 个中
    7 个 reality+ws 全 Failed，73 个 tcp/raw vision+reality 正常）。
    双订阅分流判据：reality+ws 只进 QX 专用订阅，不进通用订阅；
    测速池保留（QX 可用，不能一刀切），输出时分流。"""
    proto, uri = node["proto"], node["uri"]
    try:
        if proto == "vmess":
            cfg = vmess_cfg(uri) or {}
            return (str(cfg.get("tls", "")).lower() == "reality"
                    and str(cfg.get("net", "tcp")).lower() in ("ws", "websocket"))
        q = qparams(uri)
        return ((q.get("security") or "").lower() == "reality"
                and (q.get("type") or "tcp").lower() in ("ws", "websocket"))
    except Exception:
        return False


def validate_qx(node):
    """QX 可解析性 + 基本参数合法性过滤（畸形节点直接丢，不进测速池）。
    reality+ws 不在此过滤：QX 可用，保留进测速池，输出时分流到
    QX 专用订阅（见 is_reality_ws / select_dual）。"""
    proto, uri = node["proto"], node["uri"]
    try:
        if proto == "ss":
            cred = ss_credentials(uri)
            return bool(cred and cred[0] in SS_METHODS and cred[1]
                        and not cred[2])  # plugin 节点 QX 兼容差，丢
        if proto == "vmess":
            cfg = vmess_cfg(uri)
            if not cfg or not UUID_RE.match(str(cfg.get("id", ""))):
                return False
            if str(cfg.get("scy", "auto")).lower() not in VMESS_CIPHERS:
                return False
            # QX 不支持 grpc/mkcp/quic 传输
            return str(cfg.get("net", "tcp")).lower() in ("tcp", "ws", "http")
        q = qparams(uri)
        transport = (q.get("type") or "tcp").lower()
        if proto == "vless":
            user = urllib.parse.unquote(
                urllib.parse.urlparse(uri).username or "")
            if not UUID_RE.match(user):
                return False
            if transport not in ("tcp", "raw", "ws"):  # grpc/xhttp QX 不支持
                return False
            security = (q.get("security") or "none").lower()
            if security not in ("none", "tls", "reality"):
                return False
            if security == "reality" and not q.get("pbk"):
                return False
            if (q.get("encryption") or "none").lower() != "none":
                return False
            flow = (q.get("flow") or "").lower()
            return flow in ("", "xtls-rprx-vision", "xtls-rprx-vision-udp443")
        if proto == "trojan":
            password = urllib.parse.unquote(
                urllib.parse.urlparse(uri).username or "")
            return bool(password) and transport in ("tcp", "raw", "ws")
        if proto == "hysteria2":
            password = urllib.parse.unquote(
                urllib.parse.urlparse(uri).username or "")
            obfs = (q.get("obfs") or "").lower()
            return bool(password) and obfs in ("", "salamander")
    except Exception:
        return False
    return False


def _truthy(v):
    return str(v).lower() in ("1", "true", "yes")


def tls_obj(sni, insecure=False, alpn="", fp="", reality_pbk="", reality_sid=""):
    tls = {"enabled": True}
    sni = clean_sni(sni) if sni else None
    if sni:
        tls["server_name"] = sni
    if insecure:
        tls["insecure"] = True
    if alpn:
        tls["alpn"] = [a.strip() for a in str(alpn).split(",") if a.strip()]
    fp = (fp or "").lower()
    if reality_pbk:
        tls["utls"] = {"enabled": True,
                       "fingerprint": fp if fp in UTLS_FPS else "chrome"}
        tls["reality"] = {"enabled": True, "public_key": reality_pbk,
                          "short_id": reality_sid or ""}
    elif fp in UTLS_FPS:
        tls["utls"] = {"enabled": True, "fingerprint": fp}
    return tls


def transport_obj(kind, path="", host=""):
    kind = (kind or "tcp").lower()
    if kind == "ws":
        path = path or "/"
        transport = {"type": "ws", "path": path}
        if "?ed=" in path:
            base, _, ed = path.partition("?ed=")
            transport["path"] = base or "/"
            try:
                transport["max_early_data"] = int(ed.split("&")[0])
                transport["early_data_header_name"] = "Sec-WebSocket-Protocol"
            except ValueError:
                pass
        if host:
            transport["headers"] = {"Host": host}
        return transport
    if kind == "http":
        transport = {"type": "http", "path": path or "/"}
        if host:
            transport["host"] = [h.strip() for h in host.split(",") if h.strip()]
        return transport
    return None  # tcp/raw 无 transport


def to_singbox_outbound(node):
    """节点 URI -> sing-box outbound dict；不支持/畸形返回 None。"""
    proto, uri = node["proto"], node["uri"]
    base = {"type": "shadowsocks" if proto == "ss" else proto,
            "tag": "out", "server": node["host"],
            "server_port": node["port"]}
    try:
        if proto == "ss":
            cred = ss_credentials(uri)
            if not cred:
                return None
            base.update(method=cred[0], password=cred[1])
            return base
        if proto == "vmess":
            cfg = vmess_cfg(uri)
            if not cfg:
                return None
            base.update(uuid=str(cfg["id"]),
                        security=str(cfg.get("scy", "auto")).lower(),
                        alter_id=int(cfg.get("aid", 0) or 0))
            net = str(cfg.get("net", "tcp")).lower()
            host = str(cfg.get("host", "") or "")
            # tcp+http 伪装头在 vmess 里 type=http、host 字段常是垃圾值
            if net == "tcp" and str(cfg.get("type", "")).lower() == "http":
                net = "http"
                if "/" in host or len(host) > 253:
                    host = ""
            transport = transport_obj(net, str(cfg.get("path", "") or "/"),
                                      host)
            if transport:
                base["transport"] = transport
            if str(cfg.get("tls", "")).lower() == "tls":
                base["tls"] = tls_obj(
                    str(cfg.get("sni", "") or host or node["host"]),
                    alpn=str(cfg.get("alpn", "") or ""),
                    fp=str(cfg.get("fp", "") or ""))
            return base
        q = qparams(uri)
        parsed = urllib.parse.urlparse(uri)
        user = urllib.parse.unquote(parsed.username or "")
        transport_kind = (q.get("type") or "tcp").lower()
        security = (q.get("security") or "").lower()
        insecure = _truthy(q.get("allowInsecure") or q.get("insecure")
                           or q.get("skip-cert-verify") or "")
        sni = q.get("sni") or q.get("peer") or q.get("host") or node["host"]
        if proto == "vless":
            base.update(uuid=user, packet_encoding="xudp")
            if q.get("flow"):
                base["flow"] = q["flow"]
            if security in ("tls", "reality"):
                base["tls"] = tls_obj(
                    sni, insecure, q.get("alpn", ""), q.get("fp", ""),
                    reality_pbk=q.get("pbk", "") if security == "reality" else "",
                    reality_sid=q.get("sid", ""))
        elif proto == "trojan":
            base.update(password=user)
            if security != "none":  # trojan 默认 TLS，ws 省略 security 也是 wss
                base["tls"] = tls_obj(sni, insecure, q.get("alpn", ""),
                                      q.get("fp", ""))
        elif proto == "hysteria2":
            base.update(password=user)
            if q.get("obfs"):
                base["obfs"] = {"type": "salamander",
                                "password": q.get("obfs-password", "")}
            for key, field in (("upmbps", "up_mbps"), ("downmbps", "down_mbps")):
                if q.get(key):
                    try:
                        base[field] = int(float(q[key]))
                    except ValueError:
                        pass
            base["tls"] = tls_obj(sni, insecure, q.get("alpn", "h3"))
            return base
        else:
            return None
        transport = transport_obj(transport_kind, q.get("path", "/"),
                                  q.get("host", ""))
        if transport:
            base["transport"] = transport
        return base
    except Exception:
        return None


def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _http_via_proxy(port, url, timeout, method="GET"):
    """经本地 mixed 入站发请求，返回 (status, elapsed_ms)。失败 (None, ms)。"""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler(
        {"http": f"http://127.0.0.1:{port}", "https": f"http://127.0.0.1:{port}"}))
    req = urllib.request.Request(url, headers={"User-Agent": "node-harvest/3"}, method=method)
    start = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as resp:
            resp.read(4096)
            return resp.status, round((time.perf_counter() - start) * 1000)
    except urllib.error.HTTPError as exc:
        return exc.code, round((time.perf_counter() - start) * 1000)
    except Exception:
        return None, round((time.perf_counter() - start) * 1000)


def real_test_one(node, singbox_bin, timeout):
    """sing-box 真连通：QX 同口径 HEAD generate_204，3秒内204才可用。"""
    node["real_ok"] = False
    node["real_latency"] = None
    outbound = to_singbox_outbound(node)
    if not outbound:
        node["real_err"] = "convert"
        return
    port = _free_port()
    config = {
        "log": {"disabled": True},
        "inbounds": [{"type": "mixed", "tag": "in",
                      "listen": "127.0.0.1", "listen_port": port}],
        "outbounds": [outbound, {"type": "direct", "tag": "direct"}],
        "route": {"final": "out"},
    }
    proc = None
    cfg_path = None
    try:
        with tempfile.NamedTemporaryFile(
                "w", suffix=".json", delete=False) as fh:
            json.dump(config, fh)
            cfg_path = fh.name
        proc = subprocess.Popen(
            [singbox_bin, "run", "-c", cfg_path],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        # 等入站监听（配置错误时 sing-box 会直接退出）
        deadline = time.time() + 3
        while time.time() < deadline:
            if proc.poll() is not None:
                node["real_err"] = "singbox-exit"
                return
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.3):
                    break
            except OSError:
                time.sleep(0.05)
        else:
            node["real_err"] = "no-listen"
            return
        # QX 同口径单测：HEAD generate_204，3 秒超时（用户
        # server_check_timeout=3000）；超时/非204 一律不可用。
        qx_timeout = min(float(timeout), QX_CHECK_TIMEOUT_MS / 1000)
        status, ms = _http_via_proxy(port, QX_CHECK_URL, qx_timeout,
                                     method="HEAD")
        if status == 204 and ms <= QX_CHECK_TIMEOUT_MS:
            node["real_ok"] = True
            node["real_latency"] = ms
            node["latency"] = ms
        else:
            node["real_err"] = f"qx-check status={status} ms={ms}"
    except Exception as exc:
        node["real_err"] = type(exc).__name__
    finally:
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=2)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
        if cfg_path:
            try:
                os.unlink(cfg_path)
            except OSError:
                pass


def real_test(nodes, singbox_bin, workers, timeout, deadline_s):
    """并发真测，守护线程 + 总时限（同 test_with_deadline 模式）。"""
    q = queue.Queue()
    for n in nodes:
        q.put(n)
    done = [0]
    lock = threading.Lock()

    def worker():
        while True:
            try:
                node = q.get_nowait()
            except queue.Empty:
                return
            try:
                real_test_one(node, singbox_bin, timeout)
            except Exception:
                node["real_ok"] = False
            with lock:
                done[0] += 1

    threads = [threading.Thread(target=worker, daemon=True)
               for _ in range(max(1, workers))]
    for t in threads:
        t.start()
    end = time.time() + deadline_s
    last_report = 0
    while time.time() < end:
        if done[0] >= len(nodes):
            break
        if time.time() - last_report >= 20:
            passed = sum(1 for n in nodes if n.get("real_ok"))
            log(f"  真测进度 {done[0]}/{len(nodes)}，已通过 {passed}")
            last_report = time.time()
        time.sleep(0.2)
    if done[0] < len(nodes):
        log(f"警告：真测超时，放弃 {len(nodes) - done[0]} 个未完成节点")
    return done[0]



def unlock_test_one(node, singbox_bin, timeout=6):
    """经节点测 Google/AI 解锁（海外口径，判出口地区封锁）：
    google=generate_204 通；ai=api.openai.com 返回 401/200
    （403=地区不支持）。写 node['unlock']。"""
    node["unlock"] = {"google": False, "ai": False}
    outbound = to_singbox_outbound(node)
    if not outbound:
        return
    port = _free_port()
    config = {"log": {"disabled": True},
              "inbounds": [{"type": "mixed", "tag": "in",
                            "listen": "127.0.0.1", "listen_port": port}],
              "outbounds": [outbound, {"type": "direct", "tag": "direct"}],
              "route": {"final": "out"}}
    proc = cfg_path = None
    try:
        with tempfile.NamedTemporaryFile(
                "w", suffix=".json", delete=False) as fh:
            json.dump(config, fh)
            cfg_path = fh.name
        proc = subprocess.Popen([singbox_bin, "run", "-c", cfg_path],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)
        deadline = time.time() + 3
        while time.time() < deadline:
            if proc.poll() is not None:
                return
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.3):
                    break
            except OSError:
                time.sleep(0.05)
        else:
            return
        status, _ = _http_via_proxy(
            port, "https://www.google.com/generate_204", timeout)
        node["unlock"]["google"] = status == 204
        status, _ = _http_via_proxy(
            port, "https://api.openai.com/v1/models", timeout)
        node["unlock"]["ai"] = status in (200, 401)
    except Exception:
        pass
    finally:
        if proc is not None:
            try:
                proc.terminate(); proc.wait(timeout=2)
            except Exception:
                try: proc.kill()
                except Exception: pass
        if cfg_path:
            try: os.unlink(cfg_path)
            except OSError: pass

def unlock_test(nodes, singbox_bin, workers=16, deadline_s=240):
    q = queue.Queue()
    for n in nodes:
        q.put(n)
    def worker():
        while True:
            try:
                node = q.get_nowait()
            except queue.Empty:
                return
            try:
                unlock_test_one(node, singbox_bin)
            except Exception:
                node.setdefault("unlock", {"google": False, "ai": False})
    threads = [threading.Thread(target=worker, daemon=True)
               for _ in range(max(1, workers))]
    for t in threads:
        t.start()
    end = time.time() + deadline_s
    for t in threads:
        t.join(timeout=max(0, end - time.time()))

def select_candidates(nodes, cap):
    """真测候选优选（v6）：按 candidate_group 分组填充，扩 JP/HK
    Reality 供给。v5 顺序 tier0 -> 5% 保险 -> tier1 -> tier2
    （未知与远地区混在 tier2 靠评分排），且单主机<=2/单/24<=4
    一刀切无放宽：JP/HK 节点常集中在少数 VPS 网段，/24 限额
    挡下的 tier0 名额直接让给 SG/KR/远地区。v6 顺序：
    1) JP/HK Reality（严格限额：单主机<=2、单/24<=4）；
    2) 未知地区 Reality（可能是没判出地区的 JP/HK，排在已知
       SG/KR 之前——候选阶段赌未知，最终选择仍已知近区优先）；
    3) SG/KR/TW/MO Reality；4) 亚洲其它 Reality；
    5) 放宽限额（单主机<=4、单/24<=10）回填 JP/HK+未知——
       同网段 JP/HK 仍比远地区 Reality 更可能国内活；
    6) 已知远地区 Reality；7) 放宽限额回填其余 Reality；
    8) ws-tls/tls 只作剩余填充：Reality 充足时零占位（v5 的
       5% 保险在 Reality 通过 422 的现实下纯浪费 40 个名额），
       Reality 稀缺填不满 cap 时自动补满，保险作用保留；
    9) plain/ss/hy2；10) 限额挡住一切时无限制填满（空名额
       不如多测）。最终 select_top 的单主机<=2 不变，多样性
    在最终订阅层仍有保障。"""
    for n in nodes:
        n.setdefault("tclass", transport_class(n))
        n["region_eff"] = effective_region(n)
        n["tier"] = selection_tier(n)
        n["cgroup"] = candidate_group(n)
    ranked = sorted(nodes, key=lambda n: (
        -n.get("fb_rank", 0), n["cgroup"], score(n)))
    selected, chosen = [], set()
    host_count, net_count = Counter(), Counter()

    def net_of(n):
        host = n.get("resolved_ip") or n["host"]
        try:
            ip = ipaddress.ip_address(host)
            return str(ipaddress.ip_network(f"{ip}/24", strict=False)) \
                if ip.version == 4 else str(ip)
        except ValueError:
            return n["host"]

    def try_add(n, host_cap=2, net_cap=4):
        key = dedupe_key(n)
        if key in chosen:
            return False
        if host_cap and host_count[n["host"]] >= host_cap:
            return False
        if net_cap and net_count[net_of(n)] >= net_cap:
            return False
        chosen.add(key)
        selected.append(n)
        host_count[n["host"]] += 1
        net_count[net_of(n)] += 1
        return True

    def fill(pred, host_cap=2, net_cap=4, target=None):
        got = 0
        for n in ranked:
            if len(selected) >= (target or cap):
                break
            if pred(n) and try_add(n, host_cap, net_cap):
                got += 1
        return got

    # 2026-12-25 台湾配额：台湾候选先保 80 个进真测（不同主机/
    # 网段限额仍生效，克隆端点靠最终选择层同端点1收口），
    # 否则非 Reality 台湾节点被 Reality 候选挤出、真测不到。
    tw_cand = fill(lambda n: is_taiwan(n), target=min(cap, 80))
    if tw_cand:
        log(f"  台湾候选进真测 {tw_cand} 个")
    # 修复3：先预留 350 个真测名额给非 Reality（ws-tls/tls/ss/hy2），
    # 否则 Reality 填满候选池、协议配额无米下锅
    fill(lambda n: n["tclass"] in ("ws-tls", "tls"),
         target=min(cap, cap * 250 // 1200))
    fill(lambda n: n["tclass"] in ("ss", "hy2", "plain"),
         target=min(cap, cap * 350 // 1200))
    fill(lambda n: n["cgroup"] == 0)                     # JP/HK Reality
    fill(lambda n: n["cgroup"] == 1)                     # 未知 Reality
    fill(lambda n: n["cgroup"] == 2)                     # SG/KR/TW/MO
    fill(lambda n: n["cgroup"] == 3)                     # 亚洲其它
    fill(lambda n: n["cgroup"] in (0, 1), 4, 10)         # 放宽回填 JP/HK+未知
    fill(lambda n: n["cgroup"] == 4)                     # 远地区 Reality
    fill(lambda n: n["cgroup"] in (2, 3, 4), 4, 10)      # 放宽回填其余 Reality
    fill(lambda n: n["tclass"] in ("ws-tls", "tls"))     # 保险：剩余填充
    fill(lambda n: True)                                 # plain/ss/hy2
    # 2026-12-23: 取消无限制填满——同网段镜像占真测名额无益，
    # 候选池宁可不满；最终 select_top 另有 /24<=4 硬上限。
    # 诊断：JP/HK/未知 Reality 有多少被候选上限挡在门外，
    # 下一轮判断瓶颈是供给不足还是 cap 不够
    left0 = sum(1 for n in ranked if n["cgroup"] == 0
                and dedupe_key(n) not in chosen)
    left1 = sum(1 for n in ranked if n["cgroup"] == 1
                and dedupe_key(n) not in chosen)
    if left0 or left1:
        log(f"  候选上限外：JP/HK Reality 还剩 {left0}、"
            f"未知 Reality 还剩 {left1} 未进真测池")
    return selected


def main():
    ap = argparse.ArgumentParser(description="免费节点收割：多源抓取+测速+优选")
    ap.add_argument("--out", default="subscription.txt",
                    help="输出通用 base64 订阅（过滤 reality+ws，Loon/QX 通用）")
    ap.add_argument("--qx-out", default="subscription-qx.txt",
                    help="输出 QX 专用 base64 订阅（全量含 reality+ws）；"
                         "传空字符串禁用")
    ap.add_argument("--plain-out", default="", help="可选：同时输出明文节点列表")
    ap.add_argument("--report", default="harvest-report.md", help="报告文件")
    ap.add_argument("--limit", type=int, default=80,
                    help="通用/Loon保留节点数")
    ap.add_argument("--qx-limit", type=int, default=300,
                    help="QX专用保留节点数（2026-12-23扩300靠数量补有效率）")
    ap.add_argument("--timeout", type=float, default=3.0, help="TCP 测速超时秒")
    ap.add_argument("--workers", type=int, default=150, help="测速并发")
    ap.add_argument("--max-per-source", type=int, default=800,
                    help="单源最多取多少个节点进测速池")
    ap.add_argument("--deadline", type=float, default=420,
                    help="测速阶段总时限秒，超时用已完成结果优选")
    ap.add_argument("--max-pool", type=int, default=9000, help="测速池上限")
    ap.add_argument("--no-geo", action="store_true",
                    help="跳过 IP 地理批量查询（只用节点名/域名判定地区）")
    ap.add_argument("--state", default="harvest-state.json")
    ap.add_argument("--feedback", default="node-feedback.json",
                    help="国内反馈黑名单（QX 脚本回写）")
    ap.add_argument("--min-alive", type=int, default=20,
                    help="真测通过少于此数则不覆盖输出（防把好订阅冲掉）")
    ap.add_argument("--sing-box", default="sing-box",
                    help="sing-box 二进制路径（真连通测试必需）")
    ap.add_argument("--real-candidates", type=int, default=2000,
                    help="进入 sing-box 真测的候选数")
    ap.add_argument("--real-workers", type=int, default=48,
                    help="真测并发（每节点一个 sing-box 进程）")
    ap.add_argument("--real-timeout", type=float, default=3.0,
                    help="真测单请求超时秒")
    args = ap.parse_args()
    # 扩300下限（2026-12-23）：现行 workflow 仍传旧值
    # (--real-candidates 1200 --real-workers 32 --workers 100)，
    # 只换本文件也要扩得动，故在此抬下限；workflow 改新值后可删。
    args.qx_limit = max(args.qx_limit, 300)
    args.real_candidates = max(args.real_candidates, 2000)
    args.real_workers = max(args.real_workers, 48)
    args.workers = max(args.workers, 150)
    args.real_timeout = min(args.real_timeout, QX_CHECK_TIMEOUT_MS / 1000)

    started = datetime.now(timezone.utc)
    log(f"[{started:%Y-%m-%d %H:%M:%S} UTC] 开始收割，"
        f"目标 Loon {args.limit} / QX {args.qx_limit} 个")

    # 1) 抓取 + 解析
    pool, seen = [], {}
    source_stats = []
    for name, url in SOURCES:
        try:
            text = fetch(url)
            uris = extract_uris(text)[:20000]
        except Exception as exc:  # 单源失败不影响全局
            log(f"  源 {name}: 抓取失败 {exc}")
            source_stats.append((name, 0, 0, str(exc)[:80]))
            continue
        parsed = kept = 0
        fresh, fresh_keys = [], set()
        for uri in uris:
            node = parse_node(uri)
            if not node:
                continue
            parsed += 1
            key = dedupe_key(node)
            if key in seen:
                seen[key]["seen"] = seen[key].get("seen", 1) + 1
                continue
            if key in fresh_keys:
                continue
            fresh_keys.add(key)
            node["seen"] = 1
            node["latency"] = None
            node["history"] = 0
            node["region"] = detect_region(node["name"])
            node["source"] = name
            node["tclass"] = transport_class(node)
            node["region_eff"] = effective_region(node)
            fresh.append((key, node))
        # v4：单源截断按国内可达性预评分取优（v3 按文件顺序取前 N，
        # 大源靠前的远地区明文节点会挤掉后面的近大陆/Reality 节点）
        fresh.sort(key=lambda kv: score(kv[1]))
        for key, node in fresh[:args.max_per_source]:
            if key in seen:
                continue
            seen[key] = node
            pool.append(node)
            kept += 1
        source_stats.append((name, len(uris), kept, ""))
        log(f"  源 {name}: 抓到 {len(uris)}，解析 {parsed}，去重后新增 {kept}")

    before = len(pool)
    pool = [n for n in pool if validate_qx(n)]
    log(f"QX 合法性过滤：{before} -> {len(pool)}"
          f"（丢畸形 ss/vmess、grpc/xhttp 等 QX 不支持传输）")
    # 国内反馈：dead 排除、alive 标注、源已下架的活节点靠 uri 保留
    feedback = load_feedback(args.feedback)
    fb_dead = fb_alive = fb_injected = 0
    kept_pool = []
    for n in pool:
        if fb_annotate(n, feedback) == "dead":
            fb_dead += 1
        else:
            if n.get("fb_rank"):
                fb_alive += 1
            kept_pool.append(n)
    pool = kept_pool
    seen_keys = {feedback_key(n) for n in pool}
    now_ts = time.time()
    for key, entry in feedback.items():
        if (entry.get("s") != "alive" or key in seen_keys
                or now_ts - float(entry.get("ts") or 0) >= FB_ALIVE_TTL
                or not entry.get("uri")):
            continue
        node = parse_node(entry["uri"])
        if not node or not validate_qx(node):
            continue
        node.update(seen=1, latency=None, history=0, source="feedback",
                    region=detect_region(node["name"]))
        node["tclass"] = transport_class(node)
        node["region_eff"] = effective_region(node)
        if fb_annotate(node, feedback) == "dead":
            continue
        pool.append(node)
        seen_keys.add(key)
        fb_injected += 1
    log(f"国内反馈：黑名单排除 {fb_dead}，活节点命中 {fb_alive}，"
        f"源外保留注入 {fb_injected}（反馈库 {len(feedback)} 条）")
    log(f"测速池共 {len(pool)} 个节点（协议分布 "
        f"{dict(Counter(n['proto'] for n in pool))}）")
    if len(pool) > args.max_pool:
        pool.sort(key=score)
        pool = pool[:args.max_pool]
        log(f"测速池截断到 {args.max_pool}（按国内可达性预评分优先）")
    if not pool:
        log("错误：一个节点都没抓到，不写输出。", file=sys.stderr)
        return 1

    # 历史存活记录
    hist={}
    try:
        hist=json.load(open(args.state))
    except Exception:
        hist={}
    for n in pool:
        n["history"]=hist.get(f"{n['host']}:{n['port']}",0)
    # IP 地理判定（失败自动兜底为名字判定，不拖垮流程）
    # v6: 域名主机 Reality 先 DNS 解析再查 geo；记录未知 Reality
    # 前后数量，判断 geo 是否真的把未知判成了 JP/HK
    def unknown_reality(ns):
        return sum(1 for n in ns if n["tclass"] == "reality"
                   and effective_region(n) == "OTHER")
    unknown_before = unknown_reality(pool)
    if not args.no_geo:
        resolve_unknown_domains(pool)
        enrich_geo(pool)
        for n in pool:
            n["region_eff"] = effective_region(n)
    unknown_after = unknown_reality(pool)
    log(f"未知地区 Reality：geo 前 {unknown_before} -> geo 后 "
        f"{unknown_after}（判出地区的未知节点进对应分层）")
    for n in pool:
        n["tier"] = selection_tier(n)
        n["cgroup"] = candidate_group(n)
    pool_tiers = dict(sorted(Counter(n["tier"] for n in pool).items()))
    log(f"测速池分层 {pool_tiers}（0=JP/HK Reality，1=SG/KR/TW/MO "
        f"Reality，2=其它 Reality，3=非 Reality）")
    # 2) TCP 测速（hy2 是 UDP，跳过，latency=None）
    # 先做假连通探测：沙箱/透明代理环境任意 TCP 都秒接受，测速全假，
    # 此时跳过测速、按源质量权重排序（上游已实测），报告里明说。
    fake_net = canary_fake_network()
    testable = [n for n in pool if n["proto"] != "hysteria2"]
    for node in pool:
        node["latency"] = None
        node["untested_ok"] = fake_net
    hy2 = [n for n in pool if n["proto"] == "hysteria2"]
    if fake_net:
        log("警告：当前网络对任意 TCP 都接受连接（透明代理/沙箱），"
              "本地测速不可靠，跳过测速，按源质量权重优选。"
              "GitHub Actions 上为真实网络，会正常测速。")
        alive = testable
    else:
        t0 = time.time()
        done = test_with_deadline(testable, args.timeout,
                                  min(args.workers, 100), args.deadline)
        log(f"测速完成 {done}/{len(testable)}（时限 {args.deadline:.0f}s）")
        alive = [n for n in pool if n["latency"] is not None]
        log(f"测速完成 {time.time() - t0:.1f}s：TCP/TLS 存活 "
              f"{len(alive)}/{len(testable)}，hy2 未测 {len(hy2)}")
        # v6: TCP 失败的 Reality 节点重试一轮。单次 TCP 超时可能
        # 是瞬时丢包/服务端限速，JP/HK 候选供给紧张，误杀代价高；
        # 按候选分组排序，时限内先救 JP/HK/未知。真测仍是最终裁判，
        # 重试放进来的假节点只浪费一个真测名额。
        retry = sorted(
            (n for n in testable if n["latency"] is None
             and n["tclass"] == "reality"),
            key=lambda n: (n["cgroup"], score(n)))
        if retry:
            before_alive = len(alive)
            test_with_deadline(retry, args.timeout,
                               min(args.workers, 100), deadline_s=120)
            alive = [n for n in pool if n["latency"] is not None]
            log(f"Reality TCP 重试 {len(retry)} 个，救回 "
                f"{len(alive) - before_alive} 个")

    # 2b) sing-box 真连通测试（v3 核心）：TCP 存活只是预筛，
    # 候选逐个真发 generate_204，两次成功才算有效。
    import shutil
    singbox_bin = shutil.which(args.sing_box) or (
        args.sing_box if os.path.isfile(args.sing_box) else None)
    if not singbox_bin:
        log(f"错误：找不到 sing-box（{args.sing_box}），真测无法进行，"
              f"保留旧订阅不覆盖。", file=sys.stderr)
        return 3
    candidates = select_candidates(alive + hy2, args.real_candidates)
    # 分层构成：0=JP/HK Reality 1=SG/KR/TW/MO Reality
    # 2=其它 Reality 3=非 Reality；候选分组见 candidate_group
    tier_of = lambda ns: dict(sorted(Counter(n["tier"] for n in ns).items()))
    group_of = lambda ns: dict(sorted(
        Counter(n["cgroup"] for n in ns).items()))
    alive_tiers = tier_of(alive + hy2)
    log(f"TCP 存活分层 {alive_tiers}（进候选优选前）")
    log(f"真测候选 {len(candidates)} 个"
          f"（协议 {dict(Counter(n['proto'] for n in candidates))}，"
          f"传输 {dict(Counter(n['tclass'] for n in candidates))}，"
          f"分层 {tier_of(candidates)}，候选分组 {group_of(candidates)}），"
          f"sing-box 并发 {args.real_workers}")
    t0 = time.time()
    real_test(candidates, singbox_bin, args.real_workers,
              args.real_timeout, deadline_s=720)
    passed = [n for n in candidates if n.get("real_ok")
              and n.get("latency") is not None
              and n["latency"] <= QX_CHECK_TIMEOUT_MS]
    log(f"真测完成 {time.time() - t0:.0f}s：通过 {len(passed)}/"
        f"{len(candidates)}（协议 {dict(Counter(n['proto'] for n in passed))}，"
        f"分层 {tier_of(passed)}）")

    # 3) 双订阅优选（v5 分层；Reality 不足 min-alive 才补位到
    # min-alive）：通用过滤 reality+ws、QX 专用全量，两边各尽量
    # 选满 limit（见 select_dual）。
    selected, qx_selected = select_dual(
        passed, args.limit, min_alive=args.min_alive,
        qx_limit=args.qx_limit)
    if should_fail_closed(len(passed), len(qx_selected),
                          args.qx_limit, args.min_alive):
        log(f"错误：真测通过 {len(passed)} / QX 选出 {len(qx_selected)}，"
              f"低于 min-alive {args.min_alive}，保留旧订阅不覆盖。",
            file=sys.stderr)
        return 2
    # 通用池（非 reality+ws）太少时只保通用旧文件，QX 照常更新，
    # 不因 Loon 池不足拖住 QX 订阅。
    write_common = not should_fail_closed(
        len([n for n in passed if not is_reality_ws(n)]), len(selected),
        args.limit, args.min_alive)
    if not write_common:
        log(f"警告：通用池选出 {len(selected)}，低于 min-alive "
              f"{args.min_alive}，保留旧 {args.out} 不覆盖，"
              f"只更新 QX 专用订阅。")
    qx_ws = sum(1 for n in qx_selected if is_reality_ws(n))
    log(f"QX 专用选出 {len(qx_selected)} 个（含 reality+ws {qx_ws} 个）；"
        f"通用选出 {len(selected)} 个（已过滤 reality+ws）")
    # 解锁测试只测入选节点（海外口径判 Google/AI 出口封锁），
    # 结果回写反馈库 unlock 维；国内活/死仍以 QX 反馈为准。
    # 扩300后解锁测试只测 QX 前80（排序靠前最可能活）∪ Loon入选，
    # 控制运行时长；其余 QX 节点不测解锁、不写反馈库防 churn。
    union_sel = list({dedupe_key(n): n
                      for n in selected + qx_selected[:80]}.values())
    unlock_test(union_sel, singbox_bin)
    unlock_both = sum(1 for n in union_sel
                      if n.get("unlock", {}).get("google")
                      and n.get("unlock", {}).get("ai"))
    unlock_google = sum(1 for n in union_sel
                        if n.get("unlock", {}).get("google"))
    log(f"解锁测试（入选 {len(union_sel)}）：Google {unlock_google}，"
        f"Google+AI {unlock_both}")
    try:
        updates = {}
        for n in union_sel:
            key = feedback_key(n)
            old = feedback.get(key) or {}
            updates[key] = {
                "s": old.get("s") or "seen",  # 无国内反馈不冒充 alive
                "ts": old.get("ts") or int(now_ts),
                "unlock": n.get("unlock") or {},
                "uri": rename_with_latency(n),
            }
        feedback = merge_feedback(feedback, updates, now_ts)
        save_feedback(args.feedback, feedback, now_ts)
    except Exception as exc:
        log(f"警告：反馈库回写失败 {exc}")
    alive = passed
    pool = passed
    latencies = sorted(n["latency"] for n in selected if n["latency"] is not None)
    median = latencies[len(latencies) // 2] if latencies else None
    log(f"选出 {len(selected)} 个：协议 {dict(Counter(n['proto'] for n in selected))}，"
          f"传输 {dict(Counter(n['tclass'] for n in selected))}，"
          f"分层 {tier_of(selected)}，"
          f"地区 {dict(Counter(n['region_eff'] for n in selected))}，"
          f"延迟 min/median/max = {latencies[0] if latencies else '-'}/"
          f"{median}/{latencies[-1] if latencies else '-'} ms")

    # 4) 输出双订阅（同格式：整段 base64 无换行）
    def write_sub(path, nodes):
        plain_text = "\n".join(rename_with_latency(n) for n in nodes) + "\n"
        encoded_text = base64.b64encode(plain_text.encode()).decode()
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(encoded_text)
        log(f"已写 {path}（{len(nodes)} 个节点，"
            f"base64 {len(encoded_text)} 字符）")
        return plain_text

    plain = ""
    if write_common:
        plain = write_sub(args.out, selected)
    if args.qx_out:
        plain = write_sub(args.qx_out, qx_selected)
    if args.plain_out:
        with open(args.plain_out, "w", encoding="utf-8") as fh:
            fh.write(plain)
    try:
        union = {dedupe_key(n): n for n in selected + qx_selected}
        newhist = {f"{n['host']}:{n['port']}":
                   min(n.get("history", 0) + 1, 9) for n in union.values()}
        json.dump(newhist, open(args.state, "w"))
    except Exception:
        pass

    # 5) 报告
    lines = [
        "# 节点收割报告",
        "",
        f"- 时间：{started:%Y-%m-%d %H:%M} UTC",
        f"- TCP 预筛存活：{len(testable)} 个进池；"
        f"sing-box 真测通过：{len(passed)}/{len(candidates)}"
        f"（generate_204 三目标任二 204，协议鉴权+转发全链路）",
        f"- 测速池分层：{pool_tiers}；TCP 存活分层：{alive_tiers}",
        f"- 未知地区 Reality：geo 前 {unknown_before} -> geo 后 "
        f"{unknown_after}",
        f"- 真测候选分层：{tier_of(candidates)}；通过分层：{tier_of(passed)}"
        f"（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，"
        f"3=非 Reality）；候选分组 {group_of(candidates)}"
        f"（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，"
        f"5=非 Reality，均为 Reality 除 5）",
        f"- 选出：通用 {len(selected)} 个（过滤 reality+ws，"
        f"Loon/QX 通用{'' if write_common else '，本轮未覆盖旧文件'}），"
        f"分层 {tier_of(selected)}；QX 专用 {len(qx_selected)} 个"
        f"（含 reality+ws {qx_ws} 个），分层 {tier_of(qx_selected)}",
        f"- 国内反馈：黑名单排除 {fb_dead}，活命中 {fb_alive}，"
        f"源外保留 {fb_injected}，反馈库 {len(feedback)} 条"
        f"（QX 手机真测回写，dead 7天/alive 14天过期）",
        f"- 解锁（QX前80∪Loon入选共 {len(union_sel)} 海外经节点测）："
        f"Google {unlock_google}，Google+AI {unlock_both}"
        f"（api.openai.com 401=可达，403=地区封锁）",
        f"- 协议：{dict(Counter(n['proto'] for n in selected))}",
        f"- 传输：{dict(Counter(n['tclass'] for n in selected))}"
        f"（v6 只选 reality；出现其它传输说明 Reality 通过数"
        f"低于 min-alive、触发了补位）",
        f"- 地区：{dict(Counter(n['region_eff'] for n in selected))}"
        f"（近大陆 HK/TW/JP/SG/KR/MO="
        f"{sum(1 for n in selected if n['region_eff'] in NEAR_CN)}，"
        f"亚洲其它={sum(1 for n in selected if n['region_eff'] in ASIA_OTHER)}，"
        f"未知 OTHER={sum(1 for n in selected if n['region_eff'] == 'OTHER')}，"
        f"远地区={sum(1 for n in selected if n['region_eff'] in FAR_REGIONS)}）",
        f"- 协议×地区：{dict(Counter((n['proto'], n['region_eff']) for n in selected))}",
        f"- 延迟 ms：min {latencies[0] if latencies else '-'} / "
        f"median {median} / max {latencies[-1] if latencies else '-'}",
        "",
        "## 各源抓取",
        "",
        "| 源 | 抓到 | 去重新增 | 备注 |",
        "|---|---|---|---|",
    ]
    for name, got, kept, err in source_stats:
        lines.append(f"| {name} | {got} | {kept} | {err} |")
    lines += [
        "",
        "## 说明",
        "",
        "- 入选节点全部经 sing-box 真连通测试（三目标任二 204），",
        "  不是 TCP/TLS 假存活；但 Actions 在海外测，不保证国内不被墙，",
        "  名字里的延迟是海外真测延迟（JP/HK 节点海外延迟高、国内反而低），",
        "  最终靠手机 QX url-test 自动选最快。",
        "- v6 扩 JP/HK Reality 供给：候选 1200、未知地区 Reality",
        "  候选阶段排 SG/KR 前、geo 先查未知+域名解析、限额放宽",
        "  回填；最终仍只选 Reality 并分层 JP/HK -> SG/KR/TW/MO",
        "  -> 其它地区（v5 tier0 只有 29/80、国内有效约 14）。",
        "  Reality 不足 80 也不拿 ss/hy2/明文/TLS 凑数。",
        "  QX 实测后请对照上面分层构成，记下活的节点名",
        "  （带 [延迟 地区 传输] 前缀），下一轮按实测收敛。",
        "- 免费节点不可信，勿走银行/重要账号流量。",
        "",
        "## 入选节点（延迟/协议/地区/来源）",
        "",
    ]
    for n in selected:
        lat = f"{n['latency']}ms" if n["latency"] is not None else "未测"
        lines.append(f"- {lat} {n['proto']}/{n['tclass']} {n['region_eff']} "
                     f"{n['host']}:{n['port']} ← {n['source']}")
    with open(args.report, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    log(f"已写报告 {args.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
