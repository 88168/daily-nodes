# 节点收割报告

- 时间：2026-12-17 05:47 UTC
- TCP 预筛存活：3770 个进池；sing-box 真测通过：404/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 67, 1: 82, 2: 1245, 3: 2440}；TCP 存活分层：{0: 50, 1: 62, 2: 949, 3: 2015}
- 未知地区 Reality：geo 前 1032 -> geo 后 25
- 真测候选分层：{0: 48, 1: 51, 2: 701}；通过分层：{0: 30, 1: 30, 2: 344}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 48, 2: 51, 3: 18, 4: 683}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 25, 1: 20, 2: 35}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 16, 'HK': 9, 'SG': 15, 'KR': 5, 'ID': 1, 'IN': 6, 'VN': 2, 'IL': 2, 'EE': 5, 'RO': 2, 'LV': 1, 'BG': 2, 'AT': 2, 'GE': 4, 'AL': 2, 'LU': 1, 'NE': 2, 'KZ': 1, 'SK': 1, 'NG': 1}（近大陆 HK/TW/JP/SG/KR/MO=45，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'HK'): 9, ('vless', 'SG'): 15, ('vless', 'KR'): 5, ('vless', 'ID'): 1, ('vless', 'IN'): 6, ('vless', 'VN'): 2, ('vless', 'IL'): 2, ('vless', 'EE'): 5, ('vless', 'RO'): 2, ('vless', 'LV'): 1, ('vless', 'BG'): 2, ('vless', 'AT'): 2, ('vless', 'GE'): 4, ('vless', 'AL'): 2, ('vless', 'LU'): 1, ('vless', 'NE'): 2, ('vless', 'KZ'): 1, ('vless', 'SK'): 1, ('vless', 'NG'): 1}
- 延迟 ms：min 439 / median 980 / max 7710

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 828 | 400 |  |
| barry-far | 8904 | 400 |  |
| ghafas-all-plain | 1489 | 400 |  |
| pawdroid | 16 | 16 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 137 |  |
| patterniha | 54 | 24 |  |
| tgparse-mixed | 8340 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 384 | 383 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 440 | 347 |  |
| peasoft | 365 | 77 |  |
| node-sub-zixf | 1007 | 400 |  |
| free-nodes | 61 | 24 |  |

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

- 625ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 593ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 562ms vless/reality JP 158.101.151.157:443 ← barabama
- 564ms vless/reality JP 38.207.136.179:443 ← barabama
- 571ms vless/reality JP 103.137.215.121:443 ← barabama
- 572ms vless/reality JP 116.206.93.33:443 ← barabama
- 579ms vless/reality JP 116.206.93.33:443 ← barabama
- 569ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 694ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 706ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 711ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 714ms vless/reality JP 31.76.91.98:443 ← barry-far
- 696ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 756ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 1026ms vless/reality HK 210.0.244.253:443 ← barry-far
- 704ms vless/reality HK 82.24.145.31:443 ← node-sub-zixf
- 5867ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 4988ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 5302ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 1711ms vless/reality HK 8.217.1.203:8443 ← barabama
- 1435ms vless/reality HK 8.217.1.203:8443 ← morpheusadam-best
- 5189ms vless/reality HK 82.24.145.123:443 ← tgparse-mixed
- 2715ms vless/reality HK 8.210.92.38:443 ← tgparse-mixed
- 564ms vless/reality JP 82.22.26.12:25680 ← free18
- 696ms vless/reality HK 82.24.145.146:25346 ← barry-far
- 943ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 1078ms vless/reality SG 163.128.99.186:443 ← barry-far
- 780ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 747ms vless/reality KR 8.220.198.29:443 ← barabama
- 867ms vless/reality SG 66.90.116.78:443 ← morpheusadam-best
- 911ms vless/reality SG 66.90.116.78:443 ← free18
- 857ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 1162ms vless/reality SG 140.245.113.33:443 ← barabama
- 882ms vless/reality SG 66.90.116.135:443 ← barabama
- 5428ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 5345ms vless/reality SG 5.34.177.164:443 ← barabama
- 5592ms vless/reality SG 5.34.177.164:443 ← barabama
- 5849ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1325ms vless/reality KR 141.164.34.105:8443 ← node-sub-zixf
- 820ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 799ms vless/reality SG 149.88.106.72:52014 ← barabama
- 1108ms vless/reality SG 103.106.229.177:21003 ← ghafas-all-plain
- 1104ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 3001ms vless/reality SG 146.235.18.14:47776 ← morpheusadam-best
- 3642ms vless/reality SG sg.075661.xyz:47776 ← tgparse-mixed
- 515ms vless/reality ID 31.59.197.17:443 ← node-sub-zixf
- 927ms vless/reality IN 178.212.35.198:443 ← barry-far
- 975ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 981ms vless/reality IN 178.212.35.198:443 ← barabama
- 1057ms vless/reality IN in.smrtai.top:443 ← barabama
- 2077ms vless/reality IN 194.61.31.126:2053 ← barabama
- 3793ms vless/reality IN 194.61.31.126:2053 ← barabama
- 5527ms vless/reality VN 103.163.24.22:56026 ← barabama
- 5335ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 1628ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 439ms vless/reality EE 31.58.212.10:443 ← node-sub-zixf
- 695ms vless/reality RO 46.28.67.55:443 ← pattn-verified
- 712ms vless/reality LV 72.56.53.26:443 ← barry-far
- 707ms vless/reality RO 46.28.67.55:443 ← barabama
- 440ms vless/reality EE 31.58.212.162:443 ← node-sub-zixf
- 3415ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1914ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 3991ms vless/reality AT 45.88.183.55:443 ← pawdroid
- 798ms vless/reality GE 185.143.178.113:443 ← barry-far
- 901ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 663ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 980ms vless/reality GE ge.eclipsecore.is:443 ← barry-far
- 5054ms vless/reality LU fi-pool-rw.hpdata.click:443 ← barry-far
- 803ms vless/reality GE 185.143.178.113:443 ← barry-far
- 930ms vless/reality EE 79.182.72.146:443 ← free18
- 832ms vless/reality GE ge.eclipsecore.is:443 ← barry-far
- 1551ms vless/reality BG 195.123.226.21:443 ← barabama
- 4272ms vless/reality AT 45.88.183.55:443 ← barabama
- 3306ms vless/reality NE 196.196.148.187:443 ← barabama
- 3773ms vless/reality KZ 176.12.79.55:443 ← barabama
- 1504ms vless/reality SK 196.245.153.111:443 ← barabama
- 2757ms vless/reality NE 196.196.148.85:443 ← barabama
- 3682ms vless/reality NG 196.196.149.4:443 ← barabama
- 7710ms vless/reality EE 79.182.72.116:443 ← barabama
- 1096ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
