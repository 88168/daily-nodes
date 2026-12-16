# 节点收割报告

- 时间：2026-12-16 22:37 UTC
- TCP 预筛存活：3471 个进池；sing-box 真测通过：401/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 77, 1: 85, 2: 1255, 3: 2120}；TCP 存活分层：{0: 58, 1: 59, 2: 954, 3: 1671}
- 未知地区 Reality：geo 前 1027 -> geo 后 27
- 真测候选分层：{0: 57, 1: 49, 2: 694}；通过分层：{0: 37, 1: 29, 2: 335}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 49, 3: 21, 4: 673}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 32, 1: 18, 2: 30}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 22, 'HK': 10, 'KR': 4, 'SG': 14, 'IN': 8, 'ID': 2, 'VN': 2, 'IL': 4, 'BG': 1, 'EE': 4, 'LU': 2, 'LV': 1, 'AL': 1, 'RO': 2, 'NE': 1, 'AT': 1, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=50，亚洲其它=12，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 10, ('vless', 'KR'): 4, ('vless', 'SG'): 14, ('vless', 'IN'): 8, ('vless', 'ID'): 2, ('vless', 'VN'): 2, ('vless', 'IL'): 4, ('vless', 'BG'): 1, ('vless', 'EE'): 4, ('vless', 'LU'): 2, ('vless', 'LV'): 1, ('vless', 'AL'): 1, ('vless', 'RO'): 2, ('vless', 'NE'): 1, ('vless', 'AT'): 1, ('vless', 'KZ'): 1}
- 延迟 ms：min 483 / median 867 / max 7471

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 736 | 400 |  |
| barry-far | 8917 | 400 |  |
| ghafas-all-plain | 1489 | 400 |  |
| pawdroid | 10 | 10 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 136 |  |
| patterniha | 54 | 30 |  |
| tgparse-mixed | 8359 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 205 | 199 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 417 | 294 |  |
| peasoft | 377 | 83 |  |
| node-sub-zixf | 1007 | 400 |  |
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

- 573ms vless/reality JP 139.162.91.247:443 ← free18
- 574ms vless/reality JP 45.76.100.165:443 ← free18
- 579ms vless/reality JP 45.63.127.213:443 ← free18
- 483ms vless/reality JP 116.206.93.33:443 ← barabama
- 483ms vless/reality JP 158.101.151.157:443 ← barabama
- 488ms vless/reality JP 116.206.93.33:443 ← barabama
- 610ms vless/reality JP 172.105.197.24:443 ← free18
- 491ms vless/reality JP 103.137.215.121:443 ← barabama
- 496ms vless/reality JP 103.137.215.121:443 ← barabama
- 567ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 528ms vless/reality JP 31.76.91.98:443 ← barry-far
- 638ms vless/reality JP 139.162.91.235:443 ← free18
- 544ms vless/reality JP 158.101.151.157:443 ← barabama
- 622ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 624ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 587ms vless/reality JP 38.207.136.179:443 ← barabama
- 533ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 576ms vless/reality JP 139.162.91.182:443 ← free18
- 567ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 575ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 1027ms vless/reality HK 210.0.244.253:443 ← barry-far
- 3402ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1950ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 5888ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 2543ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 2402ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 1147ms vless/reality HK 82.24.145.31:443 ← node-sub-zixf
- 4225ms vless/reality HK 8.217.1.203:8443 ← barabama
- 2404ms vless/reality HK 82.24.145.123:443 ← tgparse-mixed
- 612ms vless/reality HK 151.247.44.7:52014 ← pattn-verified
- 620ms vless/reality HK 151.247.44.7:52014 ← pattn-verified
- 907ms vless/reality HK 38.207.178.28:20086 ← pattn-verified
- 4231ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 914ms vless/reality SG 163.128.99.186:443 ← barry-far
- 639ms vless/reality KR 8.220.198.29:443 ← barabama
- 760ms vless/reality SG 66.90.116.78:443 ← free18
- 762ms vless/reality SG 66.90.116.78:443 ← free18
- 885ms vless/reality SG 163.128.99.186:443 ← barry-far
- 763ms vless/reality SG 140.245.113.33:443 ← barabama
- 756ms vless/reality SG 66.90.116.135:443 ← barabama
- 767ms vless/reality SG 66.90.116.135:443 ← barabama
- 1661ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 6486ms vless/reality SG 5.34.177.164:443 ← barabama
- 5828ms vless/reality SG 5.34.177.164:443 ← barabama
- 1276ms vless/reality KR 141.164.34.105:8443 ← node-sub-zixf
- 800ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 804ms vless/reality SG 149.88.106.72:52014 ← barabama
- 1004ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1002ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1252ms vless/reality SG 146.235.18.14:47776 ← morpheusadam-best
- 1098ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 696ms vless/reality ID 31.59.197.17:443 ← node-sub-zixf
- 1108ms vless/reality IN 178.212.35.198:443 ← barry-far
- 1085ms vless/reality IN 178.212.35.198:443 ← barabama
- 1042ms vless/reality IN in.smrtai.top:443 ← barabama
- 708ms vless/reality ID 31.59.197.38:443 ← pattn-verified
- 1085ms vless/reality IN 194.61.31.126:2053 ← barabama
- 1106ms vless/reality IN 194.61.31.126:2053 ← barabama
- 634ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 639ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 6823ms vless/reality VN 103.163.24.22:56026 ← barabama
- 7471ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 1927ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 1244ms vless/reality BG 195.123.226.21:443 ← pattn-verified
- 624ms vless/reality EE 31.58.212.10:443 ← node-sub-zixf
- 885ms vless/reality LU 85.234.84.227:443 ← barry-far
- 766ms vless/reality LV 72.56.53.26:443 ← barry-far
- 840ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 867ms vless/reality RO 46.28.67.55:443 ← barabama
- 884ms vless/reality RO 46.28.67.55:443 ← barabama
- 1625ms vless/reality EE 8cc3e3t.us12.safetunn.shop:443 ← pawdroid
- 1647ms vless/reality EE 8cc3e3t.us12.safetunn.shop:443 ← pawdroid
- 617ms vless/reality EE 31.58.212.162:443 ← node-sub-zixf
- 2100ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 885ms vless/reality LU 85.234.84.227:443 ← barry-far
- 855ms vless/reality IL 109.66.98.59:443 ← lemonnova-nodes
- 2225ms vless/reality NE 196.196.148.187:443 ← free18
- 1781ms vless/reality AT 45.88.183.55:443 ← free18
- 2040ms vless/reality KZ 176.12.79.55:443 ← free18
- 857ms vless/reality IL 109.66.98.59:443 ← free18
