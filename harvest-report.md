# 节点收割报告

- 时间：2026-12-21 14:36 UTC
- TCP 预筛存活：5755 个进池；sing-box 真测通过：800/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 75, 1: 75, 2: 2047, 3: 3669}；TCP 存活分层：{0: 62, 1: 66, 2: 1597, 3: 3175}
- 未知地区 Reality：geo 前 1749 -> geo 后 59
- 真测候选分层：{0: 57, 1: 51, 2: 1092}；通过分层：{0: 41, 1: 45, 2: 714}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 51, 3: 21, 4: 1071}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 16, 2: 44}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 22, 1: 16, 2: 42}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 7, 'SG': 12, 'KR': 4, 'IN': 5, 'KH': 1, 'ID': 1, 'PH': 1, 'EE': 2, 'AT': 1, 'AL': 1, 'RO': 2, 'NE': 1, 'LV': 2, 'GR': 1, 'SK': 2, 'IL': 1, 'IE': 4, 'BG': 1, 'HU': 1, 'NP': 2, 'BE': 3, 'NO': 3, 'CZ': 1, 'HR': 2, 'TJ': 1, 'TM': 2, 'LT': 2, 'IS': 1}（近大陆 HK/TW/JP/SG/KR/MO=36，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 7, ('vless', 'SG'): 12, ('vless', 'KR'): 4, ('vless', 'IN'): 5, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 1, ('vless', 'EE'): 2, ('vless', 'AT'): 1, ('vless', 'AL'): 1, ('vless', 'RO'): 2, ('vless', 'NE'): 1, ('vless', 'LV'): 2, ('vless', 'GR'): 1, ('vless', 'SK'): 2, ('vless', 'IL'): 1, ('vless', 'IE'): 4, ('vless', 'BG'): 1, ('vless', 'HU'): 1, ('vless', 'NP'): 2, ('vless', 'BE'): 3, ('vless', 'NO'): 3, ('vless', 'CZ'): 1, ('vless', 'HR'): 2, ('vless', 'TJ'): 1, ('vless', 'TM'): 2, ('vless', 'LT'): 2, ('vless', 'IS'): 1}
- 延迟 ms：min 118 / median 753 / max 5584

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 837 | 800 |  |
| barry-far | 9102 | 800 |  |
| ghafas-all-plain | 1500 | 800 |  |
| pawdroid | 9 | 7 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 113 |  |
| patterniha | 117 | 117 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 371 |  |
| peasoft | 372 | 105 |  |
| node-sub-zixf | 1419 | 800 |  |
| free-nodes | 61 | 34 |  |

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

- 473ms vless/reality JP 158.101.151.157:443 ← barabama
- 476ms vless/reality JP 116.206.93.33:443 ← barabama
- 494ms vless/reality JP 38.207.136.179:443 ← barabama
- 700ms vless/reality JP 23.175.24.80:443 ← pattn-verified
- 714ms vless/reality HK 210.0.244.253:443 ← barabama
- 669ms vless/reality JP 23.175.24.62:443 ← barry-far
- 1050ms vless/reality HK 82.24.145.119:443 ← barabama
- 1838ms vless/reality JP 103.137.215.121:443 ← barabama
- 720ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 2022ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 426ms vless/reality JP 82.41.50.104:20057 ← barabama
- 646ms vless/reality HK 151.247.44.7:52014 ← barabama
- 540ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 629ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 539ms vless/reality JP 82.47.148.16:52014 ← barabama
- 537ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 933ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 679ms vless/reality KR 8.220.198.29:443 ← barabama
- 780ms vless/reality SG 66.90.116.78:443 ← barabama
- 790ms vless/reality SG 66.90.116.135:443 ← barabama
- 948ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 1096ms vless/reality SG 140.245.113.33:443 ← barabama
- 1441ms vless/reality KR 203.227.191.97:443 ← barabama
- 1353ms vless/reality KR 141.164.34.105:8443 ← barabama
- 735ms vless/reality SG 178.83.114.88:52014 ← barabama
- 792ms vless/reality SG 178.83.114.34:52014 ← barabama
- 794ms vless/reality SG 178.83.114.52:52014 ← barabama
- 797ms vless/reality SG 149.88.106.72:52014 ← barabama
- 743ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 1000ms vless/reality SG 103.106.229.177:21001 ← node-sub-zixf
- 898ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 4574ms vless/reality HK 82.24.145.31:443 ← barabama
- 5496ms vless/reality JP 140.238.55.215:46935 ← barabama
- 5584ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 5348ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 3067ms vless/reality SG 146.235.18.14:47776 ← barabama
- 1526ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 1359ms vless/reality IN 178.212.35.198:443 ← barabama
- 1137ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 628ms vless/reality KH 164.37.216.7:52014 ← barabama
- 631ms vless/reality IN 155.117.141.16:52014 ← barabama
- 636ms vless/reality IN 155.117.141.7:52014 ← barabama
- 640ms vless/reality ID 87.229.48.7:52014 ← barabama
- 638ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 661ms vless/reality EE 79.182.72.77:443 ← barabama
- 756ms vless/reality AT 62.60.239.64:443 ← pattn-verified
- 780ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 892ms vless/reality RO 79.108.166.145:443 ← pattn-verified
- 857ms vless/reality NE 196.196.148.85:443 ← barabama
- 886ms vless/reality RO 46.28.67.55:443 ← barabama
- 914ms vless/reality LV 72.56.53.26:443 ← barry-far
- 921ms vless/reality GR 85.90.197.220:443 ← barry-far
- 992ms vless/reality SK 196.245.153.104:443 ← barabama
- 925ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 118ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 120ms vless/reality IE 185.204.92.7:52014 ← tgparse-mixed
- 645ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 753ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 767ms vless/reality HU 87.229.35.7:52014 ← pattn-verified
- 691ms vless/reality IE 151.245.149.7:52014 ← barabama
- 645ms vless/reality NP 147.136.86.7:52014 ← node-sub-zixf
- 645ms vless/reality NP 147.136.86.16:52014 ← node-sub-zixf
- 720ms vless/reality BE 82.152.192.30:52014 ← barabama
- 739ms vless/reality NO 82.40.51.16:52014 ← barabama
- 722ms vless/reality IE 212.80.221.206:3939 ← tgparse-mixed
- 632ms vless/reality LV 87.82.206.16:52014 ← ghafas-all-plain
- 809ms vless/reality CZ 91.146.124.16:52014 ← barabama
- 721ms vless/reality BE 82.152.192.224:52014 ← barabama
- 731ms vless/reality BE 82.152.192.176:52014 ← barabama
- 842ms vless/reality HR 82.47.142.16:52014 ← barabama
- 846ms vless/reality HR 82.47.142.7:52014 ← barabama
- 853ms vless/reality NO 82.40.51.7:52014 ← barabama
- 854ms vless/reality SK 178.83.150.16:52014 ← barabama
- 756ms vless/reality NO 84.75.165.25:52014 ← barabama
- 620ms vless/reality TJ 186.241.190.7:52014 ← tgparse-mixed
- 628ms vless/reality TM 212.60.154.7:52014 ← tgparse-mixed
- 632ms vless/reality LT 87.86.208.7:52014 ← tgparse-mixed
- 632ms vless/reality TM 212.60.154.16:52014 ← tgparse-mixed
- 637ms vless/reality IS 158.173.199.7:52014 ← tgparse-mixed
- 638ms vless/reality LT 87.86.208.16:52014 ← tgparse-mixed
