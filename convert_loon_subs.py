#!/usr/bin/env python3
"""把 share-daily / ripaojiedian 两个 Clash YAML 订阅转成 Loon 直读节点行。
Loon 解析器在手机上没跑通时的兜底；由 harvest-nodes 工作流每3小时刷新。
需要 pyyaml（工作流里 pip install）。anytls 等 Loon 不认的协议过滤。"""
import collections, datetime, re, sys, urllib.request
import yaml

SOURCES = [
    ("share-daily-loon.txt",
     "https://raw.githubusercontent.com/share-daily/node/main/clash.yaml"),
    ("tg-freenode-loon.txt",
     "https://raw.githubusercontent.com/ripaojiedian/freenode/main/clash"),
]

def q(v):
    return '"' + str(v).replace('"', '') + '"'

def clean_name(n, seen):
    n = re.sub(r'[\r\n,=]+', ' ', str(n or 'node')).strip() or 'node'
    base, i = n, 2
    while n in seen:
        n = f'{base} {i}'; i += 1
    seen.add(n); return n

def b(v):
    return str(v).lower() in ('true', '1', 'yes')

def convert(text):
    d = yaml.safe_load(text)
    ps = (d or {}).get('proxies') or []
    out, seen = [], set()
    skipped, kept = collections.Counter(), collections.Counter()
    for p in ps:
        if not isinstance(p, dict):
            continue
        t = str(p.get('type', '')).lower()
        server = str(p.get('server', '')).strip(); port = p.get('port')
        if not server or not str(port).isdigit():
            skipped[t + ':bad'] += 1; continue
        name = clean_name(p.get('name'), seen)
        sni = p.get('sni') or p.get('servername') or ''
        skip = b(p.get('skip-cert-verify')); args = []
        if t == 'http':
            proto = 'https' if b(p.get('tls')) else 'http'
            line = f"{name} = {proto},{server},{port}"
            if p.get('username') or p.get('password'):
                line += f",{q(p.get('username',''))},{q(p.get('password',''))}"
            if proto == 'https':
                if sni: args.append(f"sni={sni}")
                args.append(f"skip-cert-verify={str(skip).lower()}")
        elif t == 'socks5':
            line = f"{name} = socks5,{server},{port}"
            if p.get('username') or p.get('password'):
                line += f",{q(p.get('username',''))},{q(p.get('password',''))}"
            if b(p.get('tls')): args.append('over-tls=true')
        elif t == 'ss':
            if not p.get('cipher') or not p.get('password'):
                skipped[t] += 1; continue
            line = f"{name} = Shadowsocks,{server},{port},{p['cipher']},{q(p['password'])}"
        elif t == 'trojan':
            if not p.get('password'):
                skipped[t] += 1; continue
            line = f"{name} = trojan,{server},{port},{q(p['password'])}"
            if sni: args.append(f"sni={sni}")
            args.append(f"skip-cert-verify={str(skip).lower()}")
        elif t == 'vmess':
            if not p.get('uuid'):
                skipped[t] += 1; continue
            net = str(p.get('network', 'tcp')).lower()
            line = (f"{name} = VMess,{server},{port},"
                    f"{str(p.get('cipher','auto')).lower()},{q(p['uuid'])},"
                    f"transport={net},alterId={p.get('alterId',0)}")
            ws = p.get('ws-opts') or {}
            if net == 'ws':
                if ws.get('path'): args.append(f"path={ws['path']}")
                hv = (ws.get('headers') or {}).get('Host') or p.get('host')
                if hv: args.append(f"host={hv}")
            if b(p.get('tls')): args.append('over-tls=true')
            if sni: args.append(f"sni={sni}")
            if skip: args.append('skip-cert-verify=true')
        elif t == 'vless':
            if not p.get('uuid'):
                skipped[t] += 1; continue
            net = str(p.get('network', 'tcp')).lower()
            line = f"{name} = VLESS,{server},{port},{q(p['uuid'])},transport={net}"
            if p.get('flow'): args.append(f"flow={p['flow']}")
            ws = p.get('ws-opts') or {}
            if net == 'ws':
                if ws.get('path'): args.append(f"path={ws['path']}")
                hv = (ws.get('headers') or {}).get('Host') or p.get('host')
                if hv: args.append(f"host={hv}")
            ro = p.get('reality-opts') or {}
            if ro.get('public-key'):
                args.append(f"public-key={q(ro['public-key'])}")
                if ro.get('short-id'): args.append(f"short-id={ro['short-id']}")
                args.append('over-tls=true')
            elif b(p.get('tls')):
                args.append('over-tls=true')
            if sni: args.append(f"sni={sni}")
            if p.get('client-fingerprint'):
                args.append(f"tls-profile={p['client-fingerprint']}")
            if skip: args.append('skip-cert-verify=true')
        elif t in ('hysteria2', 'hy2'):
            pw = p.get('password') or p.get('auth')
            if not pw:
                skipped[t] += 1; continue
            line = f"{name} = Hysteria2,{server},{port},{q(pw)}"
            if sni: args.append(f"sni={sni}")
            args.append(f"skip-cert-verify={str(skip).lower()}")
        else:
            skipped[t] += 1; continue
        if args: line += ',' + ','.join(args)
        out.append(line); kept[t] += 1
    return out, kept, skipped, len(ps)

def main():
    tz = datetime.timezone(datetime.timedelta(hours=8))
    stamp = datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M')
    ok = True
    for fname, url in SOURCES:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            text = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'ignore')
            lines, kept, skipped, total = convert(text)
            if len(lines) < 5:
                print(fname, 'too few nodes, keep old file'); ok = False; continue
            header = (f"# converted {stamp} CST from clash, total {total}, "
                      f"kept {len(lines)}, skipped {dict(skipped)}\n")
            with open(fname, 'w', encoding='utf-8') as f:
                f.write(header + '\n'.join(lines) + '\n')
            print(fname, 'total', total, 'kept', len(lines),
                  dict(kept), 'skipped', dict(skipped))
        except Exception as e:
            print(fname, 'FAILED, keep old file:', e); ok = False
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
