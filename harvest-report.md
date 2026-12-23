# 节点收割报告

- 时间：2026-12-23 01:05 UTC
- TCP 预筛存活：5843 个进池；sing-box 真测通过：824/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 63, 1: 69, 2: 2178, 3: 3636}；TCP 存活分层：{0: 52, 1: 59, 2: 1771, 3: 2828}
- 未知地区 Reality：geo 前 1727 -> geo 后 63
- 真测候选分层：{0: 49, 1: 50, 2: 1101}；通过分层：{0: 38, 1: 48, 2: 738}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 49, 2: 50, 3: 19, 4: 1082}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 26, 2: 35}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 20, 1: 26, 2: 34}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 12, 'HK': 7, 'KR': 9, 'SG': 17, 'IN': 4, 'KH': 1, 'PH': 2, 'ID': 1, 'VN': 1, 'AL': 2, 'EE': 3, 'RO': 1, 'SK': 1, 'BG': 1, 'NE': 2, 'IL': 1, 'GR': 1, 'LV': 2, 'BA': 1, 'MX': 2, 'IE': 3, 'MD': 1, 'BE': 3, 'EG': 1, 'LU': 1}（近大陆 HK/TW/JP/SG/KR/MO=45，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 12, ('vless', 'HK'): 7, ('vless', 'KR'): 9, ('vless', 'SG'): 17, ('vless', 'IN'): 4, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'ID'): 1, ('vless', 'VN'): 1, ('vless', 'AL'): 2, ('vless', 'EE'): 3, ('vless', 'RO'): 1, ('vless', 'SK'): 1, ('vless', 'BG'): 1, ('vless', 'NE'): 2, ('vless', 'IL'): 1, ('vless', 'GR'): 1, ('vless', 'LV'): 2, ('vless', 'BA'): 1, ('vless', 'MX'): 2, ('vless', 'IE'): 3, ('vless', 'MD'): 1, ('vless', 'BE'): 3, ('vless', 'EG'): 1, ('vless', 'LU'): 1}
- 延迟 ms：min 272 / median 800 / max 5041

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8597 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 4 | 1 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 125 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 8051 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 316 |  |
| peasoft | 395 | 0 |  |
| node-sub-zixf | 1403 | 800 |  |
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

- 636ms vless/reality JP 38.207.136.179:443 ← barabama
- 643ms vless/reality JP 158.101.151.157:443 ← barabama
- 659ms vless/reality JP 103.137.215.121:443 ← barabama
- 664ms vless/reality JP 116.206.93.33:443 ← barabama
- 718ms vless/reality HK 82.24.145.119:443 ← barabama
- 668ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 833ms vless/reality HK 82.24.145.31:443 ← barabama
- 662ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 868ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 655ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 696ms vless/reality JP 82.47.148.7:52014 ← barabama
- 706ms vless/reality JP 82.47.148.25:52014 ← barabama
- 635ms vless/reality JP 82.41.50.104:20057 ← barabama
- 701ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 904ms vless/reality HK 151.247.44.7:52014 ← barabama
- 1032ms vless/reality JP 140.238.55.215:46935 ← barabama
- 771ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 887ms vless/reality KR 8.220.198.29:443 ← barabama
- 954ms vless/reality SG 66.90.116.135:443 ← barabama
- 969ms vless/reality SG 66.90.116.78:443 ← barabama
- 1028ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1017ms vless/reality SG 163.128.98.245:443 ← barry-far
- 995ms vless/reality SG 140.245.113.33:443 ← barabama
- 1111ms vless/reality KR 203.227.191.97:443 ← barabama
- 969ms vless/reality SG 163.128.98.104:443 ← barry-far
- 3026ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 797ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 798ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 800ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 911ms vless/reality SG 149.88.107.54:52014 ← barry-far
- 898ms vless/reality SG 178.83.114.34:52014 ← barabama
- 916ms vless/reality SG 149.88.106.72:52014 ← barabama
- 921ms vless/reality SG 178.83.114.88:52014 ← barabama
- 820ms vless/reality KR 64.176.226.66:52014 ← ghafas-all-plain
- 906ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 827ms vless/reality KR 158.247.197.93:52014 ← ghafas-all-plain
- 909ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 910ms vless/reality SG 178.83.114.79:52014 ← node-sub-zixf
- 915ms vless/reality SG 149.88.107.35:52014 ← node-sub-zixf
- 1434ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 921ms vless/reality SG 155.117.215.16:52014 ← node-sub-zixf
- 819ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 985ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 1216ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 5041ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 853ms vless/reality IN in.smrtai.top:443 ← barabama
- 833ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 903ms vless/reality KH 164.37.216.7:52014 ← barabama
- 906ms vless/reality IN 155.117.141.7:52014 ← barabama
- 908ms vless/reality IN 155.117.141.16:52014 ← barabama
- 898ms vless/reality PH 217.119.143.18:52014 ← node-sub-zixf
- 961ms vless/reality ID 87.229.48.7:52014 ← barabama
- 929ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 1241ms vless/reality VN 171.244.3.2:52014 ← node-sub-zixf
- 473ms vless/reality AL 144.31.129.48:443 ← barry-far
- 488ms vless/reality EE 79.182.72.98:443 ← barry-far
- 486ms vless/reality EE 79.182.72.77:443 ← barabama
- 558ms vless/reality RO 46.28.67.55:443 ← barabama
- 571ms vless/reality SK 196.245.153.104:443 ← barabama
- 615ms vless/reality BG 195.123.226.21:443 ← barry-far
- 529ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 611ms vless/reality NE 196.196.148.85:443 ← barabama
- 640ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 692ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 566ms vless/reality GR 85.90.197.220:443 ← barabama
- 517ms vless/reality LV 72.56.53.26:443 ← barry-far
- 758ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1887ms vless/reality EE 79.182.72.146:443 ← barabama
- 272ms vless/reality MX 151.242.20.34:52014 ← barabama
- 274ms vless/reality MX 151.242.20.7:52014 ← barabama
- 309ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 381ms vless/reality MD 158.173.196.80:52014 ← barabama
- 326ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 429ms vless/reality BE 82.152.192.7:52014 ← barabama
- 435ms vless/reality BE 82.152.192.176:52014 ← barabama
- 438ms vless/reality BE 82.152.192.192:52014 ← barabama
- 376ms vless/reality EG 87.83.235.7:52014 ← barabama
- 386ms vless/reality LU 158.173.198.16:52014 ← barabama
- 411ms vless/reality IE 151.245.149.7:52014 ← barabama
- 375ms vless/reality LV 87.82.206.16:52014 ← tgparse-mixed
