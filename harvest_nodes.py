#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
harvest_nodes.py v2 — 免费节点收割（复测+稳定评分）

从多个维护中的公开聚合源抓取 ss/vmess/vless/trojan/hysteria2 节点，
去重 -> TCP 并发测速（过滤死节点）-> 按延迟排序并做地区/协议多样性限额
-> 选出最优 N 个 -> 输出 base64 subscription.txt + 报告。

说明：
- TCP 连通只证明"服务器端口活着"，不保证协议握手成功，更不保证国内能用
  （IP/SNI 可能被墙）。最终以手机 QX url-test 实测为准。
- hysteria2 是 UDP/QUIC，TCP 测速无效，单独给少量配额保留并在报告标注。
- 免费节点不可信，不要走银行/重要账号流量。

用法：
  python3 harvest_nodes.py --out subscription.txt --report harvest-report.md
  python3 harvest_nodes.py --limit 100 --timeout 3 --workers 200
"""
import argparse
import base64
import concurrent.futures
import hashlib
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


def extract_uris(text):
    """从订阅文本提取节点 URI；整段 base64 时先解码。"""
    uris = URI_RE.findall(text)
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
    "pattn-verified": 0,       # 上游已 TCP/TLS 验证、按延迟排序
    "morpheusadam-lite": 1,    # 上游每日 TLS 实测打分精选
    "pawdroid": 2,             # 人工测速、偏国内可用
    "pawdroid-en": 2,
    "morpheusadam-best": 3,
    "barry-far": 4,
    "ghafas-all-plain": 5,
    "tgparse-mixed": 6,
    "patterniha": 7,
    "openproxylist": 8,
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


def tls_sni_for(node):
    """trojan / vless+tls|reality 节点返回 TLS SNI（做握手探活），否则 None。"""
    if node["proto"] == "trojan":
        query = urllib.parse.parse_qs(
            urllib.parse.urlparse(node["uri"]).query)
        return (valid_sni((query.get("sni") or query.get("peer") or [""])[0])
                or valid_sni(node["host"]))
    if node["proto"] == "vless":
        query = urllib.parse.parse_qs(
            urllib.parse.urlparse(node["uri"]).query)
        security = (query.get("security") or [""])[0].lower()
        if security in ("tls", "reality"):
            return valid_sni((query.get("sni") or [""])[0]) or valid_sni(node["host"])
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


def rename_with_latency(node):
    """节点名加延迟前缀，保留原名供 QX 地区正则分组。vmess 名在 JSON 内，不动。"""
    uri = node["uri"]
    if node["proto"] == "vmess":
        return uri
    base = uri.split("#", 1)[0]
    prefix = f"[{node['latency']}ms] " if node["latency"] is not None else ""
    label = f"{prefix}{node['name']}".strip()
    if not node["name"]:
        label = f"{prefix}{node['region']} {node['proto']}".strip()
    return base + "#" + urllib.parse.quote(label)


NEAR_CN={"HK","TW","JP","SG","KR"}
def score(n):
    if n["latency"] is None:
        return 9999+SOURCE_RANK.get(n["source"],9)*10
    sc=n["latency"]+n.get("jitter",0)*0.5
    sc+=SOURCE_RANK.get(n["source"],9)*8
    sc-=min(n.get("seen",1)-1,4)*20          # 多源同时出现=更稳
    sc-=min(n.get("history",0),5)*15        # 上轮存活加分
    if n["region"] in NEAR_CN: sc-=35       # 近大陆延迟低
    if n["host"].endswith(".workers.dev"): sc+=45  # CF免费Worker易限流失效
    if n["port"]==443: sc-=10
    if n["proto"] in ("trojan","vless"): sc-=8
    return sc

def select_top(nodes, limit):
    """
    多样性选择：先按延迟排序贪心选取，带限额：
    - 单协议 <= 55%（vless 泛滥时保住 trojan/ss/hy2）
    - 单地区 <= 30%（OTHER 不限额，名字没写地区的太多）
    - 单主机 <= 2 个（同服务器多端口不刷屏）
    第一轮带限额选不满时，第二轮放宽限额补齐。
    hysteria2 无 TCP 延迟，单独配额最多 10 个排在后面。
    """
    def sort_key(n):
        # 有真实延迟按延迟；测速不可靠时 latency=None，按源质量权重排
        return (0, score(n)) if n["latency"] is not None else (1, score(n))

    tcp_nodes = sorted(
        [n for n in nodes if n["proto"] != "hysteria2"
         and (n["latency"] is not None or n.get("untested_ok"))],
        key=sort_key)
    hy2_nodes = sorted([n for n in nodes if n["proto"] == "hysteria2"],
                       key=sort_key)
    proto_cap = max(10, int(limit * 0.55))
    region_cap = max(8, int(limit * 0.25))
    hy2_quota = min(10, limit // 10)

    selected, chosen = [], set()
    proto_count, region_count, host_count = Counter(), Counter(), Counter()

    def try_add(node, cap_scale=1.0):
        key = dedupe_key(node)
        if key in chosen:
            return False
        if cap_scale > 0:
            if proto_count[node["proto"]] >= proto_cap * cap_scale:
                return False
            if (node["region"] != "OTHER"
                    and region_count[node["region"]] >= region_cap * cap_scale):
                return False
            if host_count[node["host"]] >= 3:
                return False
        chosen.add(key)
        selected.append(node)
        proto_count[node["proto"]] += 1
        region_count[node["region"]] += 1
        host_count[node["host"]] += 1
        return True

    tcp_target = limit - min(hy2_quota, len(hy2_nodes))
    # 协议保底：每种 TCP 协议先留最多 8 个最优，保证 QX 兼容协议不缺席
    for proto in ("ss", "vmess", "trojan", "vless"):
        floor = [n for n in tcp_nodes if n["proto"] == proto][:8]
        for node in floor:
            if len(selected) < tcp_target:
                try_add(node, cap_scale=1.0)
    # 逐级放宽限额：1.0 -> 1.6 -> 不限，直到选满
    for cap_scale in (1.0, 1.6, 0):
        for node in tcp_nodes:
            if len(selected) >= tcp_target:
                break
            try_add(node, cap_scale=cap_scale)
        if len(selected) >= tcp_target:
            break
    for node in hy2_nodes[:hy2_quota]:
        if len(selected) >= limit:
            break
        try_add(node, cap_scale=0)
    if len(selected) < limit:  # 还不满，用剩余 TCP 节点补
        for node in tcp_nodes:
            if len(selected) >= limit:
                break
            try_add(node, cap_scale=0)
    return selected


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



def main():
    ap = argparse.ArgumentParser(description="免费节点收割：多源抓取+测速+优选")
    ap.add_argument("--out", default="subscription.txt", help="输出 base64 订阅文件")
    ap.add_argument("--plain-out", default="", help="可选：同时输出明文节点列表")
    ap.add_argument("--report", default="harvest-report.md", help="报告文件")
    ap.add_argument("--limit", type=int, default=100, help="保留节点数")
    ap.add_argument("--timeout", type=float, default=3.0, help="TCP 测速超时秒")
    ap.add_argument("--workers", type=int, default=100, help="测速并发")
    ap.add_argument("--max-per-source", type=int, default=400,
                    help="单源最多取多少个节点进测速池")
    ap.add_argument("--deadline", type=float, default=420,
                    help="测速阶段总时限秒，超时用已完成结果优选")
    ap.add_argument("--max-pool", type=int, default=2500, help="测速池上限")
    ap.add_argument("--state", default="harvest-state.json")
    ap.add_argument("--min-alive", type=int, default=30,
                    help="存活节点少于此数则不覆盖输出（防把好订阅冲掉）")
    args = ap.parse_args()

    started = datetime.now(timezone.utc)
    log(f"[{started:%Y-%m-%d %H:%M:%S} UTC] 开始收割，目标 {args.limit} 个")

    # 1) 抓取 + 解析
    pool, seen = [], {}
    source_stats = []
    for name, url in SOURCES:
        try:
            text = fetch(url)
            uris = extract_uris(text)[:args.max_per_source]
        except Exception as exc:  # 单源失败不影响全局
            log(f"  源 {name}: 抓取失败 {exc}")
            source_stats.append((name, 0, 0, str(exc)[:80]))
            continue
        parsed = kept = 0
        for uri in uris:
            node = parse_node(uri)
            if not node:
                continue
            parsed += 1
            key = dedupe_key(node)
            if key in seen:
                seen[key]["seen"]=seen[key].get("seen",1)+1
                continue
            node["seen"]=1
            seen[key]=node
            node["region"] = detect_region(node["name"])
            node["source"] = name
            pool.append(node)
            kept += 1
        source_stats.append((name, len(uris), kept, ""))
        log(f"  源 {name}: 抓到 {len(uris)}，解析 {parsed}，去重后新增 {kept}")

    log(f"测速池共 {len(pool)} 个节点（协议分布 "
          f"{dict(Counter(n['proto'] for n in pool))}）")
    if len(pool) > args.max_pool:
        pool.sort(key=lambda n: SOURCE_RANK.get(n["source"], 9))
        pool = pool[:args.max_pool]
        log(f"测速池截断到 {args.max_pool}（按源质量优先）")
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

    if not fake_net and alive:
        # 第二阶段：前300名复测2次，取中位+抖动，失败多者淘汰
        alive.sort(key=lambda n:n["latency"])
        cand=alive[:300]
        for n in cand: n["samples"]=[n["latency"]]
        for _ in range(2):
            for n in cand: n["latency"]=None
            test_with_deadline(cand,2.0,min(args.workers,100),180)
            for n in cand:
                if n["latency"] is not None: n["samples"].append(n["latency"])
        for n in cand:
            sm=sorted(n["samples"])
            n["latency"]=sm[len(sm)//2] if len(sm)>=2 else None
            n["jitter"]=(sm[-1]-sm[0]) if len(sm)>=2 else 999
        alive=[n for n in pool if n["latency"] is not None]
        log(f"复测后存活 {len(alive)}（候选{len(cand)}，需3测中至少2通）")
    if not fake_net and len(alive) < args.min_alive:
        log(f"错误：存活 {len(alive)} < {args.min_alive}，疑似网络异常，"
              f"保留旧订阅不覆盖。", file=sys.stderr)
        return 2

    # 3) 优选
    selected = select_top(pool, args.limit)
    latencies = sorted(n["latency"] for n in selected if n["latency"] is not None)
    median = latencies[len(latencies) // 2] if latencies else None
    log(f"选出 {len(selected)} 个：协议 {dict(Counter(n['proto'] for n in selected))}，"
          f"地区 {dict(Counter(n['region'] for n in selected))}，"
          f"延迟 min/median/max = {latencies[0] if latencies else '-'}/"
          f"{median}/{latencies[-1] if latencies else '-'} ms")

    # 4) 输出 base64 订阅（与现有 subscription.txt 同格式：整段 base64 无换行）
    plain = "\n".join(rename_with_latency(n) for n in selected) + "\n"
    encoded = base64.b64encode(plain.encode()).decode()
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(encoded)
    if args.plain_out:
        with open(args.plain_out, "w", encoding="utf-8") as fh:
            fh.write(plain)
    try:
        newhist={f"{n['host']}:{n['port']}":min(n.get("history",0)+1,9) for n in selected}
        json.dump(newhist,open(args.state,"w"))
    except Exception: pass
    log(f"已写 {args.out}（{len(selected)} 个节点，base64 {len(encoded)} 字符）")

    # 5) 报告
    lines = [
        "# 节点收割报告",
        "",
        f"- 时间：{started:%Y-%m-%d %H:%M} UTC",
        f"- 测速池：{len(pool)} 个（去重后）",
        (f"- 测速：当前网络假连通（透明代理），未测速，按源质量权重优选"
         if fake_net else
         f"- TCP/TLS 存活：{len(alive)}/{len(testable)}")
        + f"；hysteria2 未测（UDP）{len(hy2)} 个",
        f"- 选出：{len(selected)} 个",
        f"- 协议：{dict(Counter(n['proto'] for n in selected))}",
        f"- 地区：{dict(Counter(n['region'] for n in selected))}",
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
        "- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；",
        "  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，",
        "  最终靠手机 QX url-test 自动选最快。",
        "- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。",
        "- 免费节点不可信，勿走银行/重要账号流量。",
        "",
        "## 入选节点（延迟/协议/地区/来源）",
        "",
    ]
    for n in selected:
        lat = f"{n['latency']}ms" if n["latency"] is not None else "未测"
        lines.append(f"- {lat} {n['proto']} {n['region']} "
                     f"{n['host']}:{n['port']} ← {n['source']}")
    with open(args.report, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    log(f"已写报告 {args.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
