# 节点收割报告

- 时间：2026-12-21 06:43 UTC
- TCP 预筛存活：5727 个进池；sing-box 真测通过：774/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 70, 1: 70, 2: 2205, 3: 3493}；TCP 存活分层：{0: 60, 1: 61, 2: 1731, 3: 3030}
- 未知地区 Reality：geo 前 1868 -> geo 后 67
- 真测候选分层：{0: 55, 1: 52, 2: 1093}；通过分层：{0: 38, 1: 45, 2: 691}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 55, 2: 52, 3: 21, 4: 1072}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 18, 1: 17, 2: 45}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 20, 1: 17, 2: 43}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 12, 'HK': 6, 'SG': 12, 'KR': 5, 'IN': 5, 'KH': 1, 'ID': 1, 'PH': 1, 'AT': 2, 'AL': 1, 'EE': 2, 'RO': 2, 'GR': 1, 'SK': 1, 'LV': 2, 'NE': 1, 'IE': 3, 'MX': 1, 'CO': 1, 'TM': 1, 'TJ': 1, 'RS': 1, 'MD': 1, 'BE': 3, 'NP': 2, 'BG': 1, 'CZ': 1, 'DK': 1, 'HU': 2, 'NO': 2, 'HR': 2, 'AR': 1, 'EG': 1}（近大陆 HK/TW/JP/SG/KR/MO=35，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 12, ('vless', 'HK'): 6, ('vless', 'SG'): 12, ('vless', 'KR'): 5, ('vless', 'IN'): 5, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 1, ('vless', 'AT'): 2, ('vless', 'AL'): 1, ('vless', 'EE'): 2, ('vless', 'RO'): 2, ('vless', 'GR'): 1, ('vless', 'SK'): 1, ('vless', 'LV'): 2, ('vless', 'NE'): 1, ('vless', 'IE'): 3, ('vless', 'MX'): 1, ('vless', 'CO'): 1, ('vless', 'TM'): 1, ('vless', 'TJ'): 1, ('vless', 'RS'): 1, ('vless', 'MD'): 1, ('vless', 'BE'): 3, ('vless', 'NP'): 2, ('vless', 'BG'): 1, ('vless', 'CZ'): 1, ('vless', 'DK'): 1, ('vless', 'HU'): 2, ('vless', 'NO'): 2, ('vless', 'HR'): 2, ('vless', 'AR'): 1, ('vless', 'EG'): 1}
- 延迟 ms：min 170 / median 700 / max 7400

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 917 | 800 |  |
| barry-far | 9175 | 800 |  |
| ghafas-all-plain | 1493 | 800 |  |
| pawdroid | 5 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 129 |  |
| patterniha | 54 | 24 |  |
| tgparse-mixed | 8539 | 800 |  |
| lemonnova-nodes | 40 | 29 |  |
| free18 | 4 | 3 |  |
| barabama | 8316 | 800 |  |
| ermaozi | 471 | 363 |  |
| peasoft | 441 | 183 |  |
| node-sub-zixf | 1419 | 764 |  |
| free-nodes | 61 | 22 |  |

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

- 416ms vless/reality JP 38.207.136.179:443 ← barabama
- 421ms vless/reality JP 158.101.151.157:443 ← barabama
- 430ms vless/reality JP 116.206.93.33:443 ← barabama
- 446ms vless/reality JP 103.137.215.121:443 ← barabama
- 599ms vless/reality HK 210.0.244.253:443 ← barabama
- 633ms vless/reality HK 82.24.145.139:443 ← pattn-verified
- 935ms vless/reality HK 82.24.145.119:443 ← barabama
- 482ms vless/reality JP 82.47.148.7:52014 ← barabama
- 495ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 498ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 656ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 801ms vless/reality JP 140.238.55.215:46935 ← barabama
- 813ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 661ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 674ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 1483ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 707ms vless/reality SG 140.245.113.33:443 ← barabama
- 731ms vless/reality SG 66.90.116.78:443 ← barabama
- 734ms vless/reality SG 66.90.116.135:443 ← barabama
- 743ms vless/reality SG 163.128.99.186:443 ← barabama
- 708ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1442ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 1021ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 795ms vless/reality KR 47.80.19.173:2053 ← barabama
- 1187ms vless/reality KR 141.164.34.105:8443 ← barabama
- 667ms vless/reality SG 178.83.114.34:52014 ← barabama
- 668ms vless/reality SG 149.88.106.72:52014 ← barabama
- 669ms vless/reality SG 178.83.114.88:52014 ← barabama
- 670ms vless/reality SG 178.83.114.52:52014 ← barabama
- 712ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 598ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 981ms vless/reality SG 103.106.229.177:21001 ← node-sub-zixf
- 2455ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 4548ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 7400ms vless/reality JP 23.175.24.78:443 ← barry-far
- 1097ms vless/reality IN 178.212.35.198:443 ← barabama
- 1090ms vless/reality IN in.smrtai.top:443 ← barabama
- 1230ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 637ms vless/reality KH 164.37.216.7:52014 ← barabama
- 640ms vless/reality IN 155.117.141.7:52014 ← barabama
- 643ms vless/reality IN 155.117.141.16:52014 ← barabama
- 643ms vless/reality ID 87.229.48.7:52014 ← barabama
- 647ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 668ms vless/reality AT 62.60.239.64:443 ← barry-far
- 705ms vless/reality AL 144.31.129.48:443 ← barry-far
- 759ms vless/reality AT 50.7.115.37:443 ← pattn-verified
- 730ms vless/reality EE 79.182.72.77:443 ← barabama
- 783ms vless/reality RO 46.28.67.55:443 ← barry-far
- 774ms vless/reality GR 85.90.197.220:443 ← barabama
- 801ms vless/reality SK 196.245.153.104:443 ← barabama
- 843ms vless/reality LV 72.56.53.26:443 ← barry-far
- 824ms vless/reality RO 79.108.166.145:443 ← barabama
- 841ms vless/reality NE 196.196.148.85:443 ← barabama
- 980ms vless/reality LV 94.183.234.245:443 ← barabama
- 170ms vless/reality IE 185.204.92.16:52014 ← pattn-verified
- 188ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 299ms vless/reality MX 151.242.20.34:52014 ← ermaozi
- 560ms vless/reality CO 78.105.114.7:52014 ← pattn-verified
- 597ms vless/reality TM 212.60.154.7:52014 ← pattn-verified
- 598ms vless/reality TJ 186.241.190.16:52014 ← pattn-verified
- 611ms vless/reality RS 87.86.210.7:52014 ← pattn-verified
- 618ms vless/reality MD 158.173.196.80:52014 ← pattn-verified
- 623ms vless/reality BE 82.152.192.16:52014 ← pattn-verified
- 623ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 626ms vless/reality BE 82.152.192.200:52014 ← pattn-verified
- 632ms vless/reality IE 151.245.149.7:52014 ← pattn-verified
- 648ms vless/reality BE 82.152.192.30:52014 ← pattn-verified
- 654ms vless/reality NP 147.136.86.16:52014 ← pattn-verified
- 758ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 675ms vless/reality CZ 91.146.124.16:52014 ← pattn-verified
- 700ms vless/reality DK 31.77.118.16:52014 ← pattn-verified
- 726ms vless/reality HU 87.229.35.16:52014 ← pattn-verified
- 728ms vless/reality NO 82.40.51.7:52014 ← pattn-verified
- 763ms vless/reality HR 82.47.142.16:52014 ← pattn-verified
- 709ms vless/reality HR 82.47.142.7:52014 ← barabama
- 714ms vless/reality HU 87.229.35.7:52014 ← barabama
- 654ms vless/reality NP 147.136.86.7:52014 ← node-sub-zixf
- 727ms vless/reality NO 82.40.51.16:52014 ← barabama
- 797ms vless/reality AR 89.40.166.7:52014 ← pattn-verified
- 609ms vless/reality EG 87.83.235.16:52014 ← ghafas-all-plain
