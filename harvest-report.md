# 节点收割报告

- 时间：2026-12-22 08:39 UTC
- TCP 预筛存活：5863 个进池；sing-box 真测通过：813/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 79, 1: 93, 2: 1988, 3: 3816}；TCP 存活分层：{0: 64, 1: 83, 2: 1578, 3: 3137}
- 未知地区 Reality：geo 前 1703 -> geo 后 56
- 真测候选分层：{0: 58, 1: 62, 2: 1080}；通过分层：{0: 39, 1: 56, 2: 718}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 62, 3: 22, 4: 1058}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 17, 1: 27, 2: 36}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 19, 1: 27, 2: 34}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 12, 'HK': 5, 'KR': 11, 'SG': 15, 'TW': 1, 'IN': 4, 'KH': 1, 'ID': 1, 'PH': 2, 'AT': 2, 'AL': 2, 'SK': 1, 'RO': 1, 'NE': 2, 'LV': 2, 'IL': 2, 'EE': 2, 'BA': 1, 'GR': 1, 'IE': 3, 'MX': 2, 'BG': 1, 'BE': 3, 'LU': 1, 'CZ': 1, 'HR': 1}（近大陆 HK/TW/JP/SG/KR/MO=44，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 12, ('vless', 'HK'): 5, ('vless', 'KR'): 11, ('vless', 'SG'): 15, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 2, ('vless', 'AT'): 2, ('vless', 'AL'): 2, ('vless', 'SK'): 1, ('vless', 'RO'): 1, ('vless', 'NE'): 2, ('vless', 'LV'): 2, ('vless', 'IL'): 2, ('vless', 'EE'): 2, ('vless', 'BA'): 1, ('vless', 'GR'): 1, ('vless', 'IE'): 3, ('vless', 'MX'): 2, ('vless', 'BG'): 1, ('vless', 'BE'): 3, ('vless', 'LU'): 1, ('vless', 'CZ'): 1, ('vless', 'HR'): 1}
- 延迟 ms：min 205 / median 803 / max 5453

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 882 | 800 |  |
| barry-far | 8994 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 16 | 16 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 129 |  |
| patterniha | 183 | 111 |  |
| tgparse-mixed | 8427 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 455 | 329 |  |
| peasoft | 388 | 92 |  |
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

- 563ms vless/reality JP 158.101.151.157:443 ← barabama
- 568ms vless/reality JP 38.207.136.179:443 ← barabama
- 570ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 571ms vless/reality JP 116.206.93.33:443 ← barabama
- 694ms vless/reality HK 82.24.145.31:443 ← barabama
- 803ms vless/reality HK 82.24.145.119:443 ← barabama
- 771ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 1614ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 601ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 701ms vless/reality JP 82.47.148.16:52014 ← barabama
- 722ms vless/reality JP 82.47.148.25:52014 ← barabama
- 789ms vless/reality HK 151.247.44.7:52014 ← barabama
- 762ms vless/reality HK 151.247.44.16:52014 ← node-sub-zixf
- 628ms vless/reality JP 82.47.148.7:52014 ← barabama
- 925ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 929ms vless/reality JP 140.238.55.215:46935 ← barabama
- 760ms vless/reality KR 8.220.198.29:443 ← barabama
- 803ms vless/reality KR 203.227.191.97:443 ← barabama
- 889ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 879ms vless/reality SG 66.90.116.78:443 ← barabama
- 954ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1209ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1129ms vless/reality SG 140.245.113.33:443 ← barabama
- 928ms vless/reality SG 163.128.98.245:443 ← barry-far
- 1310ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1177ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 646ms vless/reality TW 136.176.200.7:52014 ← node-sub-zixf
- 2020ms vless/reality KR 47.80.19.173:2053 ← barabama
- 734ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 735ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 738ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 741ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 741ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 808ms vless/reality SG 178.83.114.34:52014 ← barabama
- 814ms vless/reality SG 178.83.114.88:52014 ← barabama
- 814ms vless/reality SG 178.83.114.52:52014 ← barabama
- 816ms vless/reality SG 149.88.106.72:52014 ← barabama
- 776ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 791ms vless/reality KR 158.247.197.93:52014 ← node-sub-zixf
- 825ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 826ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 887ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 5453ms vless/reality JP 23.175.24.62:443 ← barry-far
- 905ms vless/reality IN 178.212.35.198:443 ← barabama
- 3244ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1074ms vless/reality IN in.smrtai.top:443 ← barabama
- 810ms vless/reality KH 164.37.216.7:52014 ← barabama
- 816ms vless/reality IN 155.117.141.16:52014 ← barabama
- 820ms vless/reality IN 155.117.141.7:52014 ← barabama
- 829ms vless/reality ID 87.229.48.7:52014 ← barabama
- 826ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 829ms vless/reality PH 217.119.143.18:52014 ← node-sub-zixf
- 556ms vless/reality AT 62.60.239.64:443 ← barry-far
- 623ms vless/reality AL 144.31.129.48:443 ← barry-far
- 658ms vless/reality SK 196.245.153.104:443 ← barabama
- 581ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 680ms vless/reality RO 46.28.67.55:443 ← barabama
- 713ms vless/reality NE 196.196.148.85:443 ← barabama
- 806ms vless/reality LV 72.56.53.26:443 ← barry-far
- 850ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 989ms vless/reality LV 94.183.234.245:443 ← pattn-verified
- 1384ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 1168ms vless/reality EE 79.182.72.98:443 ← barry-far
- 1168ms vless/reality EE 79.182.72.77:443 ← barabama
- 898ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 1717ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1805ms vless/reality AT 45.88.183.55:443 ← ermaozi
- 1701ms vless/reality GR 85.90.197.220:443 ← barabama
- 525ms vless/reality IE 212.80.221.206:3939 ← barry-far
- 205ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 215ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 222ms vless/reality MX 151.242.20.34:52014 ← node-sub-zixf
- 230ms vless/reality MX 151.242.20.7:52014 ← node-sub-zixf
- 663ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 515ms vless/reality BE 82.152.192.7:52014 ← barabama
- 523ms vless/reality BE 82.152.192.160:52014 ← barabama
- 536ms vless/reality BE 82.152.192.176:52014 ← barabama
- 518ms vless/reality LU leviko-lu9294.shopingggg.ir:52014 ← ghafas-all-plain
- 573ms vless/reality CZ 91.146.124.16:52014 ← barabama
- 580ms vless/reality HR 82.47.142.7:52014 ← barabama
