# 节点收割报告

- 时间：2026-12-22 04:05 UTC
- TCP 预筛存活：5784 个进池；sing-box 真测通过：789/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 77, 1: 89, 2: 1985, 3: 3746}；TCP 存活分层：{0: 62, 1: 79, 2: 1558, 3: 3067}
- 未知地区 Reality：geo 前 1682 -> geo 后 59
- 真测候选分层：{0: 57, 1: 62, 2: 1081}；通过分层：{0: 40, 1: 56, 2: 693}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 62, 3: 21, 4: 1060}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 29, 2: 30}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 23, 1: 29, 2: 28}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 15, 'HK': 6, 'KR': 11, 'SG': 17, 'TW': 1, 'IN': 4, 'ID': 1, 'KH': 1, 'PH': 2, 'IL': 1, 'AT': 2, 'AL': 2, 'EE': 3, 'LV': 2, 'GR': 1, 'RO': 2, 'BG': 2, 'NE': 2, 'BA': 1, 'SK': 1, 'IE': 2, 'MX': 1}（近大陆 HK/TW/JP/SG/KR/MO=50，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 6, ('vless', 'KR'): 11, ('vless', 'SG'): 17, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'ID'): 1, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'IL'): 1, ('vless', 'AT'): 2, ('vless', 'AL'): 2, ('vless', 'EE'): 3, ('vless', 'LV'): 2, ('vless', 'GR'): 1, ('vless', 'RO'): 2, ('vless', 'BG'): 2, ('vless', 'NE'): 2, ('vless', 'BA'): 1, ('vless', 'SK'): 1, ('vless', 'IE'): 2, ('vless', 'MX'): 1}
- 延迟 ms：min 269 / median 893 / max 7495

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 882 | 800 |  |
| barry-far | 9073 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 18 | 17 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 128 |  |
| patterniha | 183 | 111 |  |
| tgparse-mixed | 8427 | 800 |  |
| lemonnova-nodes | 12 | 9 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 455 | 336 |  |
| peasoft | 399 | 0 |  |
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

- 637ms vless/reality JP 116.206.93.33:443 ← barabama
- 646ms vless/reality JP 38.207.136.179:443 ← barabama
- 648ms vless/reality JP 158.101.151.157:443 ← barabama
- 717ms vless/reality HK 82.24.145.119:443 ← barabama
- 719ms vless/reality JP 103.137.215.121:443 ← barabama
- 663ms vless/reality JP 23.175.24.62:443 ← barry-far
- 680ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 715ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1198ms vless/reality JP 104.192.82.52:443 ← node-sub-zixf
- 2100ms vless/reality JP 23.175.24.78:443 ← barry-far
- 679ms vless/reality JP 82.47.148.7:52014 ← barabama
- 695ms vless/reality JP 82.47.148.25:52014 ← barabama
- 698ms vless/reality JP 82.47.148.16:52014 ← barabama
- 891ms vless/reality HK 151.247.44.7:52014 ← barabama
- 1064ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1003ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 886ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 1745ms vless/reality HK 87191.sdwan.digitaldashcloud.com:50175 ← tgparse-mixed
- 2560ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 810ms vless/reality KR 8.220.198.29:443 ← barabama
- 852ms vless/reality KR 203.227.191.97:443 ← barry-far
- 951ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 966ms vless/reality SG 163.128.98.104:443 ← barry-far
- 951ms vless/reality SG 140.245.113.33:443 ← barabama
- 966ms vless/reality SG 66.90.116.78:443 ← barabama
- 987ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1255ms vless/reality SG 5.34.177.164:443 ← barabama
- 959ms vless/reality SG 163.128.98.245:443 ← tgparse-mixed
- 1329ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1262ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 703ms vless/reality TW 136.176.200.7:52014 ← node-sub-zixf
- 912ms vless/reality SG 178.83.114.88:52014 ← barabama
- 912ms vless/reality SG 178.83.114.52:52014 ← barabama
- 914ms vless/reality SG 178.83.114.34:52014 ← barabama
- 800ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 801ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 802ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 964ms vless/reality SG 149.88.106.72:52014 ← barabama
- 808ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 828ms vless/reality KR 141.164.34.105:52014 ← ghafas-all-plain
- 823ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 831ms vless/reality KR 158.247.197.93:52014 ← node-sub-zixf
- 1667ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 951ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 960ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 977ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 1748ms vless/reality SG 146.235.18.14:47776 ← barabama
- 5395ms vless/reality HK 82.24.145.31:443 ← barabama
- 2950ms vless/reality KR 47.80.19.173:2053 ← barabama
- 7495ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 984ms vless/reality IN in.smrtai.top:443 ← barabama
- 1030ms vless/reality IN 178.212.35.198:443 ← barabama
- 893ms vless/reality IN 155.117.141.16:52014 ← barabama
- 897ms vless/reality ID 87.229.48.7:52014 ← barabama
- 905ms vless/reality IN 155.117.141.7:52014 ← barabama
- 908ms vless/reality KH 164.37.216.7:52014 ← barabama
- 924ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 916ms vless/reality PH 217.119.143.18:52014 ← ghafas-all-plain
- 386ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 441ms vless/reality AT 62.60.239.64:443 ← barry-far
- 472ms vless/reality AL 144.31.129.48:443 ← barry-far
- 475ms vless/reality EE 79.182.72.77:443 ← barabama
- 564ms vless/reality LV 72.56.53.26:443 ← barry-far
- 583ms vless/reality GR 85.90.197.220:443 ← barry-far
- 574ms vless/reality RO 46.28.67.55:443 ← barabama
- 606ms vless/reality BG 195.123.226.21:443 ← barry-far
- 622ms vless/reality NE 196.196.148.85:443 ← barabama
- 597ms vless/reality RO 79.108.166.145:443 ← barry-far
- 730ms vless/reality EE 185.88.37.245:443 ← barry-far
- 971ms vless/reality LV 94.183.234.245:443 ← pattn-verified
- 1502ms vless/reality EE 79.182.72.146:443 ← barabama
- 592ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← tgparse-mixed
- 782ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1789ms vless/reality SK 196.245.153.111:443 ← barabama
- 2226ms vless/reality AT 45.88.183.55:443 ← barabama
- 410ms vless/reality IE 212.80.221.206:3939 ← tgparse-mixed
- 269ms vless/reality MX 151.242.20.7:52014 ← node-sub-zixf
- 2324ms vless/reality NE 196.196.148.187:443 ← barry-far
- 315ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 541ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
