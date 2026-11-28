#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日低延迟节点订阅抓取 + Base64 + QQ 邮箱发送
================================================
流程:
  1. 从多个公开免费节点订阅源抓取节点链接
     (vmess / vless / trojan / ss / ssr / hysteria2 / tuic)
  2. 去重 (按链接全文, 再按 host:port)
  3. 并发 TCP 测延迟, 过滤不通 / 超时的节点
  4. 按延迟从低到高取前 TARGET_COUNT 个
  5. 生成两个文件:
       nodes.txt          明文节点列表 (每行一个链接, 仅供查看)
       subscription.txt   Base64 订阅文件 (可直接粘贴到 QX/Clash 等客户端做订阅)
  6. 用 QQ 邮箱 SMTP 把 Base64 订阅文件作为附件发到指定邮箱

运行方式 (GitHub Actions 见 .github/workflows/daily-nodes.yml):
  本地测试(不发邮件):
      DRY_RUN=1 python3 fetch_nodes.py
  本地真实发送:
      QQ_SMTP_CODE=你的QQ邮箱授权码 python3 fetch_nodes.py

环境变量:
  QQ_SMTP_CODE   QQ 邮箱 SMTP 授权码 (必填, 不是 QQ 密码; QQ邮箱设置里生成)
                 GitHub Actions 里放在 Secrets 中
  SMTP_USER      发件邮箱, 默认 858931168@qq.com
  SMTP_TO        收件邮箱, 默认 chen168@live.com
  TARGET_COUNT   要保留的节点数, 默认 100
  MAX_LATENCY_MS 延迟上限(毫秒), 超过则丢弃, 默认 3000
  CONNECT_TIMEOUT 单个节点 TCP 连接超时(秒), 默认 3.0
  MAX_WORKERS    并发测速线程数, 默认 200
  DRY_RUN        设为 1 时只生成文件、不发邮件 (用于测试)

注意:
  - 延迟是在运行本脚本的机器上测的 TCP 连接延迟 (GitHub Actions
    的服务器在境外), 主要作用是筛掉死节点和明显慢的节点;
    具体到你手机上的快慢还受当地网络影响, 排名仅供参考。
  - 免费公开节点质量参差, 每天都会变, 建议每天更新订阅。
"""
import base64
import concurrent.futures
import json
import os
import re
import smtplib
import socket
import sys
import time
from datetime import datetime, timezone, timedelta
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from urllib.parse import unquote, urlparse
from urllib.request import Request, urlopen

# ---------------------------------------------------------------- 配置
SOURCES = [
    # (名称, 订阅地址) —— 2026-11-28 实测存活, 返回真实节点链接
    ("Pawdroid/Free-servers", "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub"),
    ("freefq/free", "https://raw.githubusercontent.com/freefq/free/master/v2"),
    ("ermaozi/get_subscribe", "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt"),
    ("mahdibland/SSAggregator", "https://raw.githubusercontent.com/mahdibland/SSAggregator/master/sub/sub_merge.txt"),
    ("w1770946466/Auto_proxy", "https://raw.githubusercontent.com/w1770946466/Auto_proxy/main/Long_term_subscription1"),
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
MAX_WORKERS = int(os.environ.get("MAX_WORKERS", "200"))
DRY_RUN = os.environ.get("DRY_RUN", "") == "1"

OUT_PLAIN = "nodes.txt"
OUT_B64 = "subscription.txt"

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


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
    per_source = {}
    for name, url in SOURCES:
        try:
            status, raw = fetch_url(url)
            text = decode_maybe_b64(raw)
            links = PROTO_RE.findall(text)
            per_source[name] = len(links)
            all_links.extend(links)
            log(f"源 {name}: HTTP {status}, {len(links)} 个节点")
        except Exception as e:
            per_source[name] = 0
            log(f"源 {name}: 抓取失败 ({type(e).__name__}: {e}), 跳过")
    # 按全文去重 (保持首次出现顺序)
    seen = set()
    uniq = []
    for l in all_links:
        if l not in seen:
            seen.add(l)
            uniq.append(l)
    log(f"合计 {len(all_links)} 个, 去重后 {len(uniq)} 个")
    return uniq, per_source


# ---------------------------------------------------------------- 解析 host:port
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
        # vless / trojan / hysteria2 / tuic / hysteria: 标准 URL 形式
        body = link.split("#", 1)[0]
        name = unquote(link.split("#", 1)[1]) if "#" in link else ""
        # 去掉 scheme://
        rest = body.split("://", 1)[1]
        # 去掉 userinfo@
        if "@" in rest:
            rest = rest.rsplit("@", 1)[1]
        # 去掉 path/query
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
        # 形式1: ss://base64(method:password@host:port)
        if "@" not in main:
            dec = base64.urlsafe_b64decode(main + "=" * ((-len(main)) % 4)).decode(
                "utf-8", errors="ignore"
            )
            main = dec
        else:
            # 形式2: ss://base64(method:password)@host:port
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
    # 裸 IPv6 无端口, 无法测速
    return None, None


# ---------------------------------------------------------------- 测延迟
def tcp_latency(host, port, timeout=CONNECT_TIMEOUT):
    """TCP 连接延迟 (毫秒)。失败返回 None。"""
    try:
        t0 = time.monotonic()
        with socket.create_connection((host, port), timeout=timeout):
            return (time.monotonic() - t0) * 1000.0
    except Exception:
        return None


def test_all(parsed):
    """parsed: [(link, host, port, name)]。返回 [(latency_ms, link, host, port, name)]。"""
    # 先按 host:port 去重 (多个订阅源常含同一服务器)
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
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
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
    log(f"测速完成: {len(results)} 个可达且延迟 ≤{MAX_LATENCY_MS}ms")
    return results


# ---------------------------------------------------------------- 输出文件
def build_outputs(results):
    top = results[:TARGET_COUNT]
    lines = [r[1] for r in top]
    plain = "\n".join(lines) + "\n"
    with open(OUT_PLAIN, "w", encoding="utf-8") as f:
        f.write(plain)
    b64 = base64.b64encode(plain.encode("utf-8")).decode("ascii")
    with open(OUT_B64, "w", encoding="utf-8") as f:
        f.write(b64)
    log(f"已生成 {OUT_PLAIN} ({len(lines)} 条) 与 {OUT_B64} (Base64, {len(b64)} 字符)")
    return top, plain, b64


# ---------------------------------------------------------------- 发邮件
def send_email(top, date_str):
    if not QQ_SMTP_CODE:
        log("未设置 QQ_SMTP_CODE, 跳过发邮件 (GitHub Secrets 里加 QQ_SMTP_CODE)")
        return False
    lat = [r[0] for r in top]
    msg = MIMEMultipart()
    msg["From"] = SMTP_USER
    msg["To"] = SMTP_TO
    msg["Subject"] = f"每日低延迟节点订阅 {date_str} ({len(top)}个)"
    top_lines = []
    for i, (ms, link, host, port, name) in enumerate(top[:10], 1):
        label = name.strip() or host
        top_lines.append(f"{i}. {label} ({host}:{port}) — {ms:.0f}ms")
    body = (
        f"日期: {date_str}\n"
        f"节点数: {len(top)} 个 (按延迟从低到高)\n"
        f"延迟范围: {lat[0]:.0f}ms ~ {lat[-1]:.0f}ms\n\n"
        f"最快的 10 个:\n" + "\n".join(top_lines) + "\n\n"
        "附件说明:\n"
        "  subscription.txt — Base64 订阅文件, 直接导入 QX / Clash / Shadowrocket 等客户端\n"
        "  nodes.txt — 明文节点列表, 供查看核对\n\n"
        "注意: 延迟是在 GitHub 服务器上测的 TCP 连接延迟, 用于筛掉死节点;\n"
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
    links, per_source = fetch_all_sources()
    if not links:
        log("所有订阅源都失败, 退出")
        return 2
    parsed = []
    for l in links:
        hp = parse_host_port(l)
        if hp:
            parsed.append((l, hp[0], hp[1], hp[2]))
    log(f"可解析 host:port 的节点 {len(parsed)} 个 (其余跳过)")
    if not parsed:
        log("没有可测速的节点, 退出")
        return 2
    results = test_all(parsed)
    if not results:
        log("没有节点通过延迟测试, 退出")
        return 2
    top, plain, b64 = build_outputs(results)
    if DRY_RUN:
        log("DRY_RUN=1, 不发邮件")
    else:
        send_email(top, date_str)
    # 打印摘要供 Actions 日志查看
    lat = [r[0] for r in top]
    log(f"完成: 取前 {len(top)} 个, 延迟 {lat[0]:.0f}~{lat[-1]:.0f}ms")
    return 0


if __name__ == "__main__":
    sys.exit(main())
