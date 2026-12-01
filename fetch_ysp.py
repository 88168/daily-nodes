#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
央视频 Yangshipin + 莆田台 直播源提取（合并且自动刷新）
- 央视频：官方匿名接口 bkliveinfo.ysp.cctv.cn，实时生成 TEA 签名 cKey，
  调接口取各频道 playurl（签名 m3u8，约 4 小时有效），63 个公开台
- 莆田台：官方接口 mapi.ptbtv.com/api/v1/channel.php（UA=node），
  三路电视频道（莆田一套/二套/仙游电视台），签名约 2 小时 45 分过期
- 输出 ysp.txt（TXT 格式：频道名,播放地址）与 ysp.m3u（M3U 格式），供电视订阅
  顺序：莆田台（3）→ 央视（30）→ 卫视（33）
- 失败保护：央视频成功 < 20 个时不覆写旧文件，退出 1；莆田失败只记日志、不影响央视频
- 用法：python3 fetch_ysp.py [输出目录，默认当前目录]
- 依赖：同目录下的 ysp_ckey.py（TEA cKey 生成，build_ysp_url）
- 频道表来源：akiralereal/iptv extractors/yangshipin/channels.js（央视频 63 台）
"""
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ysp_ckey import build_ysp_url

# (key, 频道名, channelId, livePid, 清晰度档)
CHANNELS = [
    ('cctv1', 'CCTV1综合', '2024078201', '600001859', 'fhd'),
    ('cctv2', 'CCTV2财经', '2024075401', '600001800', 'fhd'),
    ('cctv3', 'CCTV3综艺', '2024068501', '600001801', 'fhd'),
    ('cctv4', 'CCTV4中文国际', '2029797101', '600001814', 'fhd'),
    ('cctv5', 'CCTV5体育', '2024078401', '600001818', 'fhd'),
    ('cctv5p', 'CCTV5+体育赛事', '2024078001', '600001817', 'fhd'),
    ('cctv6', 'CCTV6电影', '2013693901', '600108442', 'fhd'),
    ('cctv7', 'CCTV7国防军事', '2024072001', '600004092', 'fhd'),
    ('cctv8', 'CCTV8电视剧', '2029793001', '600001803', 'fhd'),
    ('cctv9', 'CCTV9纪录', '2024078601', '600004078', 'fhd'),
    ('cctv10', 'CCTV10科教', '2024078701', '600001805', 'fhd'),
    ('cctv11', 'CCTV11戏曲', '2027248701', '600001806', 'fhd'),
    ('cctv12', 'CCTV12社会与法', '2027248801', '600001807', 'fhd'),
    ('cctv13', 'CCTV13新闻', '2029797201', '600001811', 'fhd'),
    ('cctv14', 'CCTV14少儿', '2027248901', '600001809', 'fhd'),
    ('cctv15', 'CCTV15音乐', '2027249001', '600001815', 'fhd'),
    ('cctv16', 'CCTV16奥林匹克', '2027249101', '600098637', 'fhd'),
    ('cctv164k', 'CCTV16 4K', '2027249301', '600099502', 'fhd'),
    ('cctv17', 'CCTV17农业农村', '2027249401', '600001810', 'fhd'),
    ('cctv4k', 'CCTV4K超高清', '2029810301', '600002264', 'fhd'),
    ('cctv8k', 'CCTV8K超高清', '2026774101', '600156816', 'fhd'),
    ('cgtn', 'CGTN', '2024181701', '600014550', 'fhd'),
    ('cgtnfy', 'CGTN法语', '2024181801', '600084704', 'fhd'),
    ('cgtney', 'CGTN俄语', '2024181901', '600084758', 'fhd'),
    ('cgtnalby', 'CGTN阿拉伯语', '2024182001', '600084782', 'fhd'),
    ('cgtnxby', 'CGTN西班牙语', '2024182101', '600084744', 'fhd'),
    ('cgtnwyjl', 'CGTN纪录', '2024182301', '600084781', 'fhd'),
    ('cctvfyjc', 'CCTV风云剧场', '2025637103', '600099658', 'shd'),
    ('cctvdyjc', 'CCTV第一剧场', '2026874203', '600099655', 'shd'),
    ('cctvhjjc', 'CCTV怀旧剧场', '2026874303', '600099620', 'shd'),
    ('bjws', '北京卫视', '2024052703', '600002309', 'fhd'),
    ('jsws', '江苏卫视', '2024171103', '600002521', 'fhd'),
    ('dfws', '东方卫视', '2024054503', '600002483', 'fhd'),
    ('zjws', '浙江卫视', '2024054703', '600002520', 'fhd'),
    ('hnws', '湖南卫视', '2024054803', '600002475', 'fhd'),
    ('hbws', '湖北卫视', '2024171203', '600002508', 'fhd'),
    ('gdws', '广东卫视', '2024060903', '600002485', 'fhd'),
    ('gxws', '广西卫视', '2024060703', '600002509', 'fhd'),
    ('hljws', '黑龙江卫视', '2029797003', '600002498', 'fhd'),
    ('hnws2', '海南卫视', '2024055603', '600002506', 'fhd'),
    ('cqws', '重庆卫视', '2024061103', '600002531', 'fhd'),
    ('szws', '深圳卫视', '2024061303', '600002481', 'fhd'),
    ('scws', '四川卫视', '2024061403', '600002516', 'fhd'),
    ('henanws', '河南卫视', '2029797303', '600002525', 'fhd'),
    ('fjdnhz', '东南卫视', '2024061503', '600002484', 'fhd'),
    ('gzhws', '贵州卫视', '2024061603', '600002490', 'fhd'),
    ('jxws', '江西卫视', '2024061703', '600002503', 'fhd'),
    ('lnws', '辽宁卫视', '2024171303', '600002505', 'fhd'),
    ('ahws', '安徽卫视', '2024171403', '600002532', 'fhd'),
    ('hbws2', '河北卫视', '2024171503', '600002493', 'fhd'),
    ('sdws', '山东卫视', '2029787903', '600002513', 'fhd'),
    ('tjws', '天津卫视', '2019927003', '600152137', 'fhd'),
    ('jlws', '吉林卫视', '2025561503', '600190405', 'fhd'),
    ('shanxiws', '陕西卫视', '2029795103', '600190400', 'fhd'),
    ('nxws', '宁夏卫视', '2025608503', '600190737', 'fhd'),
    ('nmgws', '内蒙古卫视', '2025561203', '600190401', 'fhd'),
    ('ynws', '云南卫视', '2025561303', '600190402', 'fhd'),
    ('shanxiws2', '山西卫视', '2025560803', '600190407', 'fhd'),
    ('qhws', '青海卫视', '2025559103', '600190406', 'fhd'),
    ('xzws', '西藏卫视', '2025558003', '600190403', 'fhd'),
    ('cetv1', 'CETV1', '2022823801', '600171827', 'fhd'),
    ('gxpd', '国学频道', '2029360403', '600213139', 'fhd'),
    ('xjws', '新疆卫视', '2019927403', '600152138', 'fhd'),
]

# 莆田台：三路电视频道（id 是接口的 channel_id，stream 是 live1.ptbtv.com 上的路径名）
PUTIAN_API = "https://mapi.ptbtv.com/api/v1/channel.php"
PUTIAN_CHANNELS = [
    {"id": 4, "stream": "pttv1", "name": "莆田一套"},
    {"id": 5, "stream": "pttv2", "name": "莆田二套"},
    {"id": 6, "stream": "xytv", "name": "仙游电视台"},
]
PUTIAN_URL_RE = re.compile(
    r"^https://live\d\.ptbtv\.com/([a-z0-9]+)/playlist\.m3u8\?_upt=([0-9a-f]{8})(\d{10})$", re.I)

MIN_OK = 20  # 央视频成功少于这个数就不覆写旧文件


def fetch_ysp_playurl(channel_id, live_pid, defn, timeout=20):
    url = build_ysp_url(channel_id, live_pid, defn)
    req = urllib.request.Request(url, headers={
        'User-Agent': 'qqlive',
        'Accept': 'application/json',
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    if data.get('iretcode') != 0:
        raise RuntimeError('iretcode=%s %s' % (data.get('iretcode'), data.get('retmsg', '')))
    playurl = (data.get('playurl') or '').strip()
    if not playurl.startswith('http'):
        raise RuntimeError('no playurl in response')
    return playurl


def fetch_putian():
    """取莆田台三路签名地址。失败只返回空列表（不抛错），由调用方记日志。"""
    req = urllib.request.Request(
        PUTIAN_API,
        headers={"User-Agent": "node", "Accept": "application/json, text/plain, */*"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        if resp.status != 200:
            raise RuntimeError("HTTP %s" % resp.status)
        payload = json.loads(resp.read().decode("utf-8"))
    if not isinstance(payload, list):
        raise RuntimeError("频道表结构不符合预期（不是 JSON 数组）")
    found = []
    for ch in PUTIAN_CHANNELS:
        row = None
        for item in payload:
            if isinstance(item, dict) and item.get("id") == ch["id"]:
                row = item
                break
        if row is None:
            print("[警告] 莆田频道表里没有 id=%s（%s），跳过" % (ch["id"], ch["name"]))
            continue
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
        url = None
        for raw in candidates:
            m = PUTIAN_URL_RE.match((raw or "").strip())
            if m and m.group(1) == ch["stream"]:
                url = raw.strip()
                break
        if not url:
            print("[警告] %s 没有可用的签名地址，跳过" % ch["name"])
            continue
        found.append((ch["name"], url))
        print("[OK] %s" % ch["name"])
    return found


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(outdir, exist_ok=True)
    # --- 央视频 ---
    ok_y = []      # (name, playurl)
    failed_y = []  # (name, reason)
    for key, name, cid, pid, defn in CHANNELS:
        try:
            u = fetch_ysp_playurl(cid, pid, defn)
            ok_y.append((name, u))
            print('[OK] %s' % name)
        except Exception as e:
            failed_y.append((name, str(e)))
            print('[FAIL] %s: %s' % (name, e))
        time.sleep(0.3)
    print('央视频成功 %d / %d，失败 %d' % (len(ok_y), len(CHANNELS), len(failed_y)))
    # --- 莆田台（失败不致命，只记日志）---
    ok_p = []
    try:
        ok_p = fetch_putian()
    except Exception as e:
        print('[警告] 莆田台取流失败：%s（央视频部分不受影响）' % e)
    print('莆田台成功 %d / 3' % len(ok_p))
    # --- 失败保护：央视频成功太少就不覆写旧文件 ---
    if len(ok_y) < MIN_OK:
        print('央视频成功数不足 %d，不覆写旧文件' % MIN_OK)
        return 1
    cctv_names = set(
        n for n, _ in ok_y
        if n.startswith('CCTV') or n.startswith('CGTN') or n in ('CETV1', '国学频道')
    )
    # TXT 格式（与 merged.txt 同款：频道名,地址），顺序：莆田台 → 央视 → 卫视
    lines = []
    if ok_p:
        lines.append('莆田台,#genre#')
        lines.append('')
        for name, u in ok_p:
            lines.append('%s,%s' % (name, u))
        lines.append('')
    lines.append('央视,#genre#')
    lines.append('')
    for name, u in ok_y:
        if name in cctv_names:
            lines.append('%s,%s' % (name, u))
    lines.append('')
    lines.append('卫视,#genre#')
    lines.append('')
    for name, u in ok_y:
        if name not in cctv_names:
            lines.append('%s,%s' % (name, u))
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, 'ysp.txt'), 'w', encoding='utf-8') as f:
        f.write(txt)
    # M3U 格式
    m3u = ['#EXTM3U']
    for name, u in ok_p:
        m3u.append('#EXTINF:-1 group-title="莆田台",%s' % name)
        m3u.append(u)
    for name, u in ok_y:
        grp = '央视' if name in cctv_names else '卫视'
        m3u.append('#EXTINF:-1 group-title="%s",%s' % (grp, name))
        m3u.append(u)
    with open(os.path.join(outdir, 'ysp.m3u'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(m3u) + '\n')
    print('已写 ysp.txt / ysp.m3u（央视频 %d 台 + 莆田台 %d 台）' % (len(ok_y), len(ok_p)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
