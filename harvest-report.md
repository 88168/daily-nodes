# 节点收割报告

- 时间：2026-12-21 16:05 UTC
- TCP 预筛存活：5727 个进池；sing-box 真测通过：796/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 79, 1: 73, 2: 2256, 3: 3432}；TCP 存活分层：{0: 67, 1: 63, 2: 1824, 3: 2924}
- 未知地区 Reality：geo 前 1938 -> geo 后 61
- 真测候选分层：{0: 59, 1: 51, 2: 1090}；通过分层：{0: 43, 1: 41, 2: 712}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 59, 2: 51, 3: 22, 4: 1068}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 14, 2: 45}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 23, 1: 14, 2: 43}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 8, 'KR': 4, 'SG': 10, 'IN': 5, 'PH': 1, 'ID': 1, 'KH': 1, 'AT': 1, 'RO': 1, 'SK': 3, 'NE': 1, 'AL': 1, 'IL': 1, 'EE': 3, 'BG': 1, 'MX': 2, 'ZA': 1, 'GR': 1, 'IE': 3, 'BE': 3, 'RS': 1, 'LT': 1, 'IS': 1, 'LV': 1, 'LU': 2, 'HR': 2, 'NO': 2, 'EG': 1, 'MD': 1, 'CZ': 1, 'HU': 1, 'CO': 1}（近大陆 HK/TW/JP/SG/KR/MO=35，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 8, ('vless', 'KR'): 4, ('vless', 'SG'): 10, ('vless', 'IN'): 5, ('vless', 'PH'): 1, ('vless', 'ID'): 1, ('vless', 'KH'): 1, ('vless', 'AT'): 1, ('vless', 'RO'): 1, ('vless', 'SK'): 3, ('vless', 'NE'): 1, ('vless', 'AL'): 1, ('vless', 'IL'): 1, ('vless', 'EE'): 3, ('vless', 'BG'): 1, ('vless', 'MX'): 2, ('vless', 'ZA'): 1, ('vless', 'GR'): 1, ('vless', 'IE'): 3, ('vless', 'BE'): 3, ('vless', 'RS'): 1, ('vless', 'LT'): 1, ('vless', 'IS'): 1, ('vless', 'LV'): 1, ('vless', 'LU'): 2, ('vless', 'HR'): 2, ('vless', 'NO'): 2, ('vless', 'EG'): 1, ('vless', 'MD'): 1, ('vless', 'CZ'): 1, ('vless', 'HU'): 1, ('vless', 'CO'): 1}
- 延迟 ms：min 167 / median 721 / max 6292

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 959 | 800 |  |
| barry-far | 9102 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 9 | 6 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 128 |  |
| patterniha | 117 | 61 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 395 |  |
| peasoft | 372 | 105 |  |
| node-sub-zixf | 1524 | 800 |  |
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

- 548ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 527ms vless/reality JP 38.207.136.179:443 ← barabama
- 547ms vless/reality JP 116.206.93.33:443 ← barabama
- 748ms vless/reality HK 210.0.244.253:443 ← barabama
- 534ms vless/reality JP 8.216.39.138:443 ← node-sub-zixf
- 845ms vless/reality HK 82.24.145.119:443 ← barabama
- 1421ms vless/reality JP 103.137.215.121:443 ← barabama
- 1315ms vless/reality JP 23.175.24.78:443 ← barry-far
- 1277ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 599ms vless/reality JP 82.47.148.7:52014 ← barabama
- 696ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 624ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 687ms vless/reality JP 82.47.148.16:52014 ← barabama
- 741ms vless/reality HK 151.247.44.7:52014 ← barabama
- 752ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 861ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 948ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 1644ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 2621ms vless/reality HK 82.24.145.31:443 ← barabama
- 3048ms vless/reality JP 23.175.24.62:443 ← barry-far
- 733ms vless/reality KR 203.227.191.97:443 ← barry-far
- 721ms vless/reality KR 8.220.198.29:443 ← barabama
- 861ms vless/reality SG 66.90.116.78:443 ← barabama
- 862ms vless/reality SG 66.90.116.135:443 ← barabama
- 886ms vless/reality SG 163.128.99.186:443 ← barry-far
- 960ms vless/reality SG 140.245.113.33:443 ← barabama
- 888ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1331ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 691ms vless/reality KR 141.164.34.105:52014 ← pattn-verified
- 803ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 798ms vless/reality SG 178.83.114.52:52014 ← barabama
- 803ms vless/reality SG 178.83.114.88:52014 ← barabama
- 808ms vless/reality SG 149.88.106.72:52014 ← barabama
- 831ms vless/reality SG 149.88.107.38:52014 ← ghafas-all-plain
- 6292ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 979ms vless/reality IN 178.212.35.198:443 ← barabama
- 985ms vless/reality IN in.smrtai.top:443 ← barabama
- 969ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 806ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 805ms vless/reality IN 155.117.141.16:52014 ← barabama
- 817ms vless/reality ID 87.229.48.7:52014 ← barabama
- 823ms vless/reality IN 155.117.141.7:52014 ← barabama
- 849ms vless/reality KH 164.37.216.7:52014 ← barabama
- 594ms vless/reality AT 62.60.239.64:443 ← barry-far
- 676ms vless/reality RO 46.28.67.55:443 ← barabama
- 677ms vless/reality SK 196.245.153.104:443 ← barabama
- 738ms vless/reality NE 196.196.148.85:443 ← barabama
- 658ms vless/reality AL 144.31.129.48:443 ← barry-far
- 843ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 769ms vless/reality EE 79.182.72.77:443 ← barry-far
- 675ms vless/reality SK 196.245.153.111:443 ← barabama
- 586ms vless/reality EE 185.88.37.245:443 ← tgparse-mixed
- 879ms vless/reality BG 195.123.226.21:443 ← barry-far
- 167ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 178ms vless/reality MX 151.242.20.34:52014 ← pattn-verified
- 1552ms vless/reality ZA 129.232.175.90:8443 ← pattn-verified
- 2126ms vless/reality GR 85.90.197.220:443 ← barry-far
- 522ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 203ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 209ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 532ms vless/reality BE 82.152.192.152:52014 ← pattn-verified
- 544ms vless/reality BE 82.152.192.168:52014 ← pattn-verified
- 497ms vless/reality RS 87.86.210.16:52014 ← pattn-verified
- 498ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 500ms vless/reality IS 158.173.199.7:52014 ← pattn-verified
- 515ms vless/reality LV 87.82.206.16:52014 ← pattn-verified
- 516ms vless/reality IE 151.245.149.7:52014 ← pattn-verified
- 533ms vless/reality BE 82.152.192.85:52014 ← pattn-verified
- 484ms vless/reality LU 158.173.198.16:52014 ← pattn-verified
- 591ms vless/reality HR 82.47.142.16:52014 ← pattn-verified
- 595ms vless/reality NO 82.40.51.7:52014 ← pattn-verified
- 496ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 499ms vless/reality MD 158.173.196.80:52014 ← pattn-verified
- 647ms vless/reality SK 178.83.150.16:52014 ← pattn-verified
- 588ms vless/reality CZ 91.146.124.16:52014 ← barabama
- 609ms vless/reality NO 82.40.51.16:52014 ← barabama
- 618ms vless/reality HU 87.229.35.7:52014 ← barabama
- 628ms vless/reality HR 82.47.142.7:52014 ← barabama
- 510ms vless/reality LU leviko-lu9294.shopingggg.ir:52014 ← pattn-verified
- 618ms vless/reality CO 78.105.114.7:52014 ← pattn-verified
