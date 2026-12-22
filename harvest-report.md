# 节点收割报告

- 时间：2026-12-22 13:05 UTC
- TCP 预筛存活：5849 个进池；sing-box 真测通过：835/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 85, 2: 2302, 3: 3506}；TCP 存活分层：{0: 56, 1: 77, 2: 1893, 3: 2816}
- 未知地区 Reality：geo 前 1862 -> geo 后 68
- 真测候选分层：{0: 53, 1: 68, 2: 1079}；通过分层：{0: 39, 1: 60, 2: 736}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 53, 2: 68, 3: 19, 4: 1060}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 18, 1: 27, 2: 35}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 20, 1: 27, 2: 33}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 5, 'KR': 13, 'SG': 14, 'IN': 4, 'PH': 2, 'KH': 1, 'AT': 1, 'SK': 1, 'EE': 2, 'RO': 2, 'NE': 1, 'BG': 1, 'LV': 2, 'IL': 1, 'GR': 1, 'MX': 2, 'BE': 3, 'IE': 3, 'LU': 2, 'DK': 1, 'CZ': 1, 'EG': 2, 'RS': 1, 'LT': 1}（近大陆 HK/TW/JP/SG/KR/MO=45，亚洲其它=7，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 5, ('vless', 'KR'): 13, ('vless', 'SG'): 14, ('vless', 'IN'): 4, ('vless', 'PH'): 2, ('vless', 'KH'): 1, ('vless', 'AT'): 1, ('vless', 'SK'): 1, ('vless', 'EE'): 2, ('vless', 'RO'): 2, ('vless', 'NE'): 1, ('vless', 'BG'): 1, ('vless', 'LV'): 2, ('vless', 'IL'): 1, ('vless', 'GR'): 1, ('vless', 'MX'): 2, ('vless', 'BE'): 3, ('vless', 'IE'): 3, ('vless', 'LU'): 2, ('vless', 'DK'): 1, ('vless', 'CZ'): 1, ('vless', 'EG'): 2, ('vless', 'RS'): 1, ('vless', 'LT'): 1}
- 延迟 ms：min 212 / median 802 / max 6202

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 939 | 800 |  |
| barry-far | 8798 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 12 | 10 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 124 |  |
| patterniha | 183 | 175 |  |
| tgparse-mixed | 8233 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 450 | 321 |  |
| peasoft | 388 | 0 |  |
| node-sub-zixf | 1423 | 800 |  |
| free-nodes | 61 | 33 |  |

## 说明

- 入选节点全部经 sing-box 真连通测试（三目标任二 204），
  不是 TCP/TLS 假存活；但 Actions 在海外测，不保证国内不被墙，
  名字里的延迟是海外真测延迟（JP/HK 节点海外延迟高、国内反而低），
  最终靠手机 QX url-test 自动选最快。
- v6 扩 JP/HK Reality 供给：候选 1200、未知地区 Reality
  候选阶段排 SG/KR 前、geo 先查未知+域名解析、限额放宽
  回填；最终仍只选 Reality 并分层 JP/HK -> SG/KR/TW/MO
  -> 其它地区（v5 tier0 只有 29/80、国内有效约 14）。
  Reality 不足 80 也不拿 ss/hy2/明文/TLS 凑数。
  QX 实测后请对照上面分层构成，记下活的节点名
  （带 [延迟 地区 传输] 前缀），下一轮按实测收敛。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 566ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 570ms vless/reality JP 116.206.93.33:443 ← barabama
- 582ms vless/reality JP 38.207.136.179:443 ← barabama
- 563ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 804ms vless/reality HK 82.24.145.119:443 ← barabama
- 946ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 1130ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1849ms vless/reality HK 8.217.1.203:8443 ← node-sub-zixf
- 629ms vless/reality JP 82.47.148.7:52014 ← barabama
- 582ms vless/reality JP 82.41.50.104:20057 ← barabama
- 709ms vless/reality JP 82.47.148.25:52014 ← barabama
- 730ms vless/reality JP 82.47.148.16:52014 ← barabama
- 751ms vless/reality HK 151.247.44.7:52014 ← barry-far
- 3230ms vless/reality JP 23.175.24.62:443 ← barry-far
- 749ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 788ms vless/reality KR 203.227.191.97:443 ← barry-far
- 880ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 918ms vless/reality SG 66.90.116.78:443 ← barabama
- 986ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1192ms vless/reality SG 140.245.113.33:443 ← barabama
- 925ms vless/reality SG 163.128.98.104:443 ← barry-far
- 894ms vless/reality KR 4d4f0et.ee5.tidalnest.shop:443 ← ghafas-all-plain
- 1195ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 1245ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 2213ms vless/reality KR 1907f0t.pl14.hopnode.icu:443 ← barry-far
- 3974ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 732ms vless/reality KR 141.164.37.134:52014 ← pattn-verified
- 733ms vless/reality KR 158.247.239.153:52014 ← pattn-verified
- 735ms vless/reality KR 141.164.54.56:52014 ← pattn-verified
- 740ms vless/reality KR 158.247.218.240:52014 ← pattn-verified
- 802ms vless/reality KR 158.247.233.85:52014 ← pattn-verified
- 736ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 869ms vless/reality KR 158.247.197.93:52014 ← pattn-verified
- 814ms vless/reality SG 149.88.106.72:52014 ← barabama
- 814ms vless/reality SG 178.83.114.34:52014 ← barabama
- 818ms vless/reality SG 178.83.114.52:52014 ← barabama
- 828ms vless/reality SG 178.83.114.88:52014 ← barabama
- 833ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 857ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 946ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 1110ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 6202ms vless/reality HK 82.24.145.31:443 ← barabama
- 4789ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 3444ms vless/reality KR 4cbbbbt.nl28.hopnode.icu:443 ← barry-far
- 5935ms vless/reality JP 140.238.55.215:46935 ← barabama
- 982ms vless/reality IN in.smrtai.top:443 ← barabama
- 1019ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 816ms vless/reality PH 217.119.143.18:52014 ← pattn-verified
- 810ms vless/reality IN 155.117.141.16:52014 ← barabama
- 813ms vless/reality KH 164.37.216.7:52014 ← barabama
- 839ms vless/reality IN 155.117.141.7:52014 ← barabama
- 819ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 601ms vless/reality AT 62.60.239.64:443 ← barry-far
- 661ms vless/reality SK 196.245.153.104:443 ← barabama
- 591ms vless/reality EE 79.182.72.98:443 ← barry-far
- 702ms vless/reality RO 46.28.67.55:443 ← barabama
- 732ms vless/reality NE 196.196.148.85:443 ← barabama
- 708ms vless/reality BG 195.123.226.21:443 ← barry-far
- 748ms vless/reality RO 79.108.166.145:443 ← barabama
- 1051ms vless/reality EE 79.182.72.77:443 ← barabama
- 1299ms vless/reality LV 94.183.234.245:443 ← barabama
- 1515ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 950ms vless/reality GR 85.90.197.220:443 ← barry-far
- 220ms vless/reality MX 151.242.20.34:52014 ← barabama
- 227ms vless/reality MX 151.242.20.7:52014 ← barabama
- 499ms vless/reality BE 82.152.192.7:52014 ← pattn-verified
- 212ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 250ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 516ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 551ms vless/reality BE 82.152.192.176:52014 ← pattn-verified
- 570ms vless/reality DK 31.77.118.16:52014 ← pattn-verified
- 582ms vless/reality CZ 91.146.124.16:52014 ← pattn-verified
- 524ms vless/reality BE 82.152.192.160:52014 ← barabama
- 501ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 497ms vless/reality RS 87.86.210.7:52014 ← pattn-verified
- 499ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 512ms vless/reality LV 87.82.206.7:52014 ← pattn-verified
- 489ms vless/reality IE 151.245.149.7:52014 ← barabama
- 497ms vless/reality LU 158.173.198.16:52014 ← barabama
- 503ms vless/reality EG 87.83.235.7:52014 ← barabama
