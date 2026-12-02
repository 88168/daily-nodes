#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
央视-咪咕签名地址解析：走 aptv 中继 live.php，拿新鲜咪咕签名地址。
- 中继只认 UA='AptvPlayer-UA'（错了就 404），返回 302，Location 是签名地址。
- 咪咕签名几小时过期；GitHub Actions 每 30 分钟跑一次，地址最多 30 分钟旧，
  够电视用（和莆田/凤凰一个道理：过期前下一次合并就换新的）。
- 输出 cctv-migu.txt（TXT 格式：频道名,URL，每行一个），供 Worker 拉取。
- 单台失败跳过那台，不影响其他台；全部失败则不覆盖旧文件（旧地址过期前仍可用），退出 1。
用法：python3 fetch_cctv_migu.py [输出文件，默认 cctv-migu.txt]
"""
import sys
import urllib.request
import urllib.error

RELAY = "http://101.35.240.114:88/live.php?id="
UA = "AptvPlayer-UA"
TIMEOUT = 15

CHANNELS = [
    ("CCTV1", "CCTV1"), ("CCTV2", "CCTV2"), ("CCTV3", "CCTV3"),
    # CCTV5+ 在中继里的 id 是 CCTV5p；CCTV5plus 回 302 但 Location 为空
    ("CCTV4", "CCTV4"), ("CCTV5", "CCTV5"), ("CCTV5+", "CCTV5p"),
    ("CCTV6", "CCTV6"), ("CCTV7", "CCTV7"), ("CCTV8", "CCTV8"),
    ("CCTV9", "CCTV9"), ("CCTV10", "CCTV10"), ("CCTV11", "CCTV11"),
    ("CCTV12", "CCTV12"), ("CCTV13", "CCTV13"), ("CCTV14", "CCTV14"),
    ("CCTV15", "CCTV15"), ("CCTV17", "CCTV17"),
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def resolve(cid):
    """跟最多 3 次跳转，拿最终签名地址；失败返回 None。
    （CCTV2 要跟两次：live.php -> cctv2.php -> 央视 CDN 签名地址。）"""
    url = RELAY + cid
    opener = urllib.request.build_opener(NoRedirect)
    for hop in range(3):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            resp = opener.open(req, timeout=TIMEOUT)
            # 200 且没跳转：中继直接返回了内容而不是地址，拿不到，跳过
            print(f"  {cid}: 第 {hop+1} 跳返回 {resp.status} 且无 Location，跳过")
            return None
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                loc = e.headers.get("Location")
                if not loc or not loc.startswith("http"):
                    print(f"  {cid}: 第 {hop+1} 跳 {e.code} 但无有效 Location，跳过")
                    return None
                # 最终地址是 m3u8（咪咕/央视 CDN）就停；还是中继 php 就继续跟
                if loc.endswith(".m3u8") or "m3u8" in loc:
                    return loc
                url = loc
                continue
            print(f"  {cid}: HTTP {e.code}，跳过")
            return None
        except Exception as e:
            print(f"  {cid}: {e}，跳过")
            return None
    print(f"  {cid}: 跳转超过 3 次，跳过")
    return None

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "cctv-migu.txt"
    lines = []
    ok = 0
    for name, cid in CHANNELS:
        u = resolve(cid)
        if u:
            lines.append(f"{name},{u}")
            ok += 1
    print(f"央视-咪咕：{ok}/{len(CHANNELS)} 台拿到签名地址")
    if ok == 0:
        print("全部失败，不覆盖旧文件")
        return 1
    text = "\n".join(lines) + "\n"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"已写 {out}（{ok} 台）")
    return 0

if __name__ == "__main__":
    sys.exit(main())
