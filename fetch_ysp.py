#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
央视频 Yangshipin 直播源提取（官方匿名接口 bkliveinfo.ysp.cctv.cn）
- 每次运行实时生成 TEA 签名 cKey，调 bkliveinfo 取各频道 playurl（签名 m3u8，约 4 小时有效）
- 输出 ysp.txt（TXT 格式：频道名,播放地址）与 ysp.m3u（M3U 格式），供电视订阅
- 失败保护：任一频道取流失败只记日志跳过；若成功频道 < 20 个，不覆写旧文件，退出 1
- 用法：python3 fetch_ysp.py [输出目录，默认当前目录]
- 依赖：同目录下的 ysp_ckey.py（TEA cKey 生成，build_ysp_url）
- 频道表来源：akiralereal/iptv extractors/yangshipin/channels.js（63 个公开台）
"""
import json
import os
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

MIN_OK = 20  # 成功少于这个数就不覆写旧文件


def fetch_playurl(channel_id, live_pid, defn, timeout=20):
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


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(outdir, exist_ok=True)
    ok = []       # (name, playurl)
    failed = []   # (name, reason)
    for key, name, cid, pid, defn in CHANNELS:
        try:
            u = fetch_playurl(cid, pid, defn)
            ok.append((name, u))
            print('[OK] %s' % name)
        except Exception as e:
            failed.append((name, str(e)))
            print('[FAIL] %s: %s' % (name, e))
        time.sleep(0.3)
    print('成功 %d / %d，失败 %d' % (len(ok), len(CHANNELS), len(failed)))
    if len(ok) < MIN_OK:
        print('成功数不足 %d，不覆写旧文件' % MIN_OK)
        return 1
    # TXT 格式（与 merged.txt 同款：频道名,地址），分央视 / 卫视两组
    cctv_names = set(n for n, _ in ok if n.startswith('CCTV') or n.startswith('CGTN') or n in ('CETV1', '国学频道'))
    lines = ['央视,#genre#', '']
    for name, u in ok:
        if name in cctv_names:
            lines.append('%s,%s' % (name, u))
    lines.append('')
    lines.append('卫视,#genre#', '')
    for name, u in ok:
        if name not in cctv_names:
            lines.append('%s,%s' % (name, u))
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, 'ysp.txt'), 'w', encoding='utf-8') as f:
        f.write(txt)
    # M3U 格式
    m3u = ['#EXTM3U']
    for name, u in ok:
        m3u.append('#EXTINF:-1,%s' % name)
        m3u.append(u)
    with open(os.path.join(outdir, 'ysp.m3u'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(m3u) + '\n')
    print('已写 ysp.txt / ysp.m3u（%d 台）' % len(ok))
    return 0


if __name__ == '__main__':
    sys.exit(main())
