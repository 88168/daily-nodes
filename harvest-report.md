# 节点收割报告

- 时间：2026-12-16 06:43 UTC
- TCP 预筛存活：3485 个进池；sing-box 真测通过：474/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 87, 1: 71, 2: 1280, 3: 2113}；TCP 存活分层：{0: 69, 1: 55, 2: 951, 3: 1615}
- 未知地区 Reality：geo 前 1076 -> geo 后 29
- 真测候选分层：{0: 63, 1: 45, 2: 692}；通过分层：{0: 44, 1: 36, 2: 394}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 63, 2: 45, 3: 22, 4: 670}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 37, 1: 24, 2: 19}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 12, 'SG': 16, 'KR': 8, 'ID': 3, 'IN': 8, 'VN': 3, 'LV': 1, 'AL': 1, 'EE': 1, 'RO': 1, 'IL': 1}（近大陆 HK/TW/JP/SG/KR/MO=61，亚洲其它=14，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 25, ('vless', 'HK'): 12, ('vless', 'SG'): 16, ('vless', 'KR'): 8, ('vless', 'ID'): 3, ('vless', 'IN'): 8, ('vless', 'VN'): 3, ('vless', 'LV'): 1, ('vless', 'AL'): 1, ('vless', 'EE'): 1, ('vless', 'RO'): 1, ('vless', 'IL'): 1}
- 延迟 ms：min 411 / median 734 / max 7143

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 834 | 400 |  |
| barry-far | 8614 | 400 |  |
| ghafas-all-plain | 1489 | 400 |  |
| pawdroid | 11 | 10 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 146 | 131 |  |
| patterniha | 255 | 149 |  |
| tgparse-mixed | 8178 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 205 | 202 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 423 | 276 |  |
| peasoft | 365 | 0 |  |
| node-sub-zixf | 844 | 400 |  |
| free-nodes | 61 | 25 |  |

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

- 433ms vless/reality JP 116.206.93.33:443 ← barry-far
- 413ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 421ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 528ms vless/reality JP 45.63.127.213:443 ← free18
- 411ms vless/reality JP 38.207.136.179:443 ← barabama
- 532ms vless/reality JP 139.162.91.235:443 ← free18
- 419ms vless/reality JP 158.101.151.157:443 ← barabama
- 543ms vless/reality JP 45.76.100.165:443 ← free18
- 552ms vless/reality JP 139.162.91.247:443 ← free18
- 441ms vless/reality JP 103.137.215.121:443 ← barabama
- 442ms vless/reality JP 116.206.93.33:443 ← barabama
- 444ms vless/reality JP 103.137.215.121:443 ← barabama
- 516ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 517ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 587ms vless/reality JP 172.105.197.24:443 ← free18
- 527ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 546ms vless/reality JP 31.76.91.98:443 ← barry-far
- 521ms vless/reality JP 139.162.91.182:443 ← free18
- 515ms vless/reality JP 139.162.91.235:443 ← node-sub-zixf
- 519ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 528ms vless/reality JP 139.162.91.209:443 ← node-sub-zixf
- 560ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 7143ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 698ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 1917ms vless/reality HK 191.223.39.67:443 ← free18
- 661ms vless/reality HK 82.24.145.31:443 ← pattn-verified
- 586ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 3001ms vless/reality HK bdc5a0t.lt4.h1clayd.click:443 ← barabama
- 3135ms vless/reality HK bdc5a0t.lt4.h1clayd.click:443 ← barabama
- 1959ms vless/reality JP 104.192.82.94:443 ← free18
- 6297ms vless/reality HK 82.24.145.46:443 ← node-sub-zixf
- 6412ms vless/reality HK 82.24.145.123:443 ← node-sub-zixf
- 611ms vless/reality HK 8.217.1.203:8443 ← barabama
- 1757ms vless/reality HK 8.210.92.38:443 ← node-sub-zixf
- 1913ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 1299ms vless/reality HK 151.247.44.7:52014 ← pattn-verified
- 1194ms vless/reality HK 151.247.44.7:52014 ← ermaozi
- 740ms vless/reality SG 66.90.116.78:443 ← barry-far
- 1055ms vless/reality SG 163.128.99.186:443 ← barry-far
- 596ms vless/reality KR w.fugui.us:443 ← barabama
- 601ms vless/reality KR 43.155.208.90:443 ← barabama
- 734ms vless/reality SG 66.90.116.78:443 ← free18
- 700ms vless/reality SG 140.245.113.33:443 ← barabama
- 642ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1010ms vless/reality SG 163.128.99.186:443 ← barry-far
- 621ms vless/reality KR 43.155.208.90:443 ← barry-far
- 726ms vless/reality SG 66.90.116.135:443 ← barabama
- 2274ms vless/reality KR 107.149.126.54:443 ← free18
- 2291ms vless/reality SG 107.149.188.211:443 ← free18
- 738ms vless/reality SG 66.90.116.135:443 ← barabama
- 2429ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 1107ms vless/reality SG 163.128.98.245:443 ← barabama
- 1345ms vless/reality SG 163.128.98.245:443 ← barabama
- 5755ms vless/reality SG 5.34.177.164:443 ← barabama
- 4922ms vless/reality SG 5.34.177.164:443 ← barabama
- 6280ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1180ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 673ms vless/reality SG 149.88.106.72:52014 ← barabama
- 689ms vless/reality SG 149.88.106.72:52014 ← barabama
- 961ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 970ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 636ms vless/reality ID 31.59.197.10:443 ← pattn-verified
- 622ms vless/reality ID 31.59.197.38:443 ← pattn-verified
- 642ms vless/reality ID 31.59.197.17:443 ← pattn-verified
- 1687ms vless/reality IN 178.212.35.198:443 ← barabama
- 1528ms vless/reality IN 178.212.35.198:443 ← barabama
- 1320ms vless/reality IN in.smrtai.top:443 ← barabama
- 1315ms vless/reality IN in.smrtai.top:443 ← barabama
- 1296ms vless/reality IN 194.61.31.126:2053 ← barabama
- 1286ms vless/reality IN 194.61.31.126:2053 ← barabama
- 644ms vless/reality IN 155.117.141.7:52014 ← ermaozi
- 5297ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 6940ms vless/reality VN 103.163.24.22:56026 ← barabama
- 6942ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 6942ms vless/reality VN 103.163.24.22:56026 ← node-sub-zixf
- 800ms vless/reality LV 72.56.53.26:443 ← pattn-verified
- 729ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 574ms vless/reality EE 31.58.212.10:443 ← pattn-verified
- 1465ms vless/reality RO 46.28.67.55:443 ← pattn-verified
- 2657ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
