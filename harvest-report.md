# 节点收割报告

- 时间：2026-12-22 19:05 UTC
- TCP 预筛存活：5904 个进池；sing-box 真测通过：811/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 80, 2: 2435, 3: 3417}；TCP 存活分层：{0: 57, 1: 72, 2: 2007, 3: 2723}
- 未知地区 Reality：geo 前 2000 -> geo 后 68
- 真测候选分层：{0: 52, 1: 61, 2: 1087}；通过分层：{0: 36, 1: 55, 2: 720}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 52, 2: 61, 3: 17, 4: 1070}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 15, 1: 28, 2: 37}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 17, 1: 28, 2: 35}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 11, 'HK': 4, 'KR': 11, 'SG': 16, 'TW': 1, 'IN': 4, 'KH': 1, 'PH': 2, 'ID': 1, 'EE': 3, 'AT': 1, 'RO': 2, 'NE': 2, 'SK': 1, 'LV': 2, 'IL': 1, 'BG': 1, 'IE': 2, 'MX': 2, 'BE': 3, 'DK': 1, 'BA': 1, 'LT': 1, 'LU': 1, 'EG': 1, 'AR': 1, 'RS': 1, 'TM': 1, 'LK': 1}（近大陆 HK/TW/JP/SG/KR/MO=43，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 11, ('vless', 'HK'): 4, ('vless', 'KR'): 11, ('vless', 'SG'): 16, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'ID'): 1, ('vless', 'EE'): 3, ('vless', 'AT'): 1, ('vless', 'RO'): 2, ('vless', 'NE'): 2, ('vless', 'SK'): 1, ('vless', 'LV'): 2, ('vless', 'IL'): 1, ('vless', 'BG'): 1, ('vless', 'IE'): 2, ('vless', 'MX'): 2, ('vless', 'BE'): 3, ('vless', 'DK'): 1, ('vless', 'BA'): 1, ('vless', 'LT'): 1, ('vless', 'LU'): 1, ('vless', 'EG'): 1, ('vless', 'AR'): 1, ('vless', 'RS'): 1, ('vless', 'TM'): 1, ('vless', 'LK'): 1}
- 延迟 ms：min 175 / median 665 / max 6792

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 994 | 800 |  |
| barry-far | 8801 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 3 | 1 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 141 |  |
| patterniha | 42 | 40 |  |
| tgparse-mixed | 8233 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 450 | 322 |  |
| peasoft | 397 | 77 |  |
| node-sub-zixf | 1457 | 800 |  |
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

- 415ms vless/reality JP 38.207.136.179:443 ← barabama
- 425ms vless/reality JP 158.101.151.157:443 ← barabama
- 440ms vless/reality JP 116.206.93.33:443 ← barabama
- 514ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 857ms vless/reality JP 103.137.215.121:443 ← barry-far
- 999ms vless/reality HK 82.24.145.119:443 ← barabama
- 492ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 498ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 480ms vless/reality JP 82.47.148.25:52014 ← barabama
- 682ms vless/reality HK 151.247.44.7:52014 ← barry-far
- 668ms vless/reality HK 151.247.44.16:52014 ← node-sub-zixf
- 791ms vless/reality JP 140.238.55.215:46935 ← barabama
- 888ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 620ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 713ms vless/reality SG 140.245.113.33:443 ← barabama
- 721ms vless/reality SG 66.90.116.78:443 ← barabama
- 752ms vless/reality SG 66.90.116.135:443 ← barabama
- 788ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1502ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1165ms vless/reality KR 4d4f0et.ee5.tidalnest.shop:443 ← barabama
- 1344ms vless/reality KR 1907f0t.pl14.hopnode.icu:443 ← barry-far
- 3518ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1137ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 589ms vless/reality KR 158.247.239.153:52014 ← pattn-verified
- 591ms vless/reality KR 158.247.233.85:52014 ← pattn-verified
- 618ms vless/reality KR 158.247.197.93:52014 ← pattn-verified
- 672ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 674ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 394ms vless/reality TW 136.176.200.7:52014 ← ghafas-all-plain
- 588ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 617ms vless/reality KR 64.176.226.66:52014 ← pattn-verified
- 599ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 670ms vless/reality SG 149.88.106.72:52014 ← barabama
- 665ms vless/reality SG 178.83.114.79:52014 ← pattn-verified
- 662ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 666ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 596ms vless/reality KR 141.164.54.56:52014 ← ghafas-all-plain
- 642ms vless/reality SG 155.117.215.16:52014 ← node-sub-zixf
- 663ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 667ms vless/reality SG 149.88.107.35:52014 ← node-sub-zixf
- 1128ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 958ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 6792ms vless/reality JP 23.175.24.62:443 ← barry-far
- 936ms vless/reality IN in.smrtai.top:443 ← barabama
- 918ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 631ms vless/reality IN 155.117.141.7:52014 ← barabama
- 636ms vless/reality KH 164.37.216.7:52014 ← barabama
- 636ms vless/reality IN 155.117.141.16:52014 ← barabama
- 637ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 642ms vless/reality ID 87.229.48.7:52014 ← barabama
- 641ms vless/reality PH 217.119.143.18:52014 ← ghafas-all-plain
- 726ms vless/reality EE 79.182.72.98:443 ← barry-far
- 747ms vless/reality EE 79.182.72.77:443 ← barabama
- 671ms vless/reality AT 62.60.239.64:443 ← barry-far
- 789ms vless/reality RO 46.28.67.55:443 ← barabama
- 843ms vless/reality NE 196.196.148.85:443 ← barabama
- 880ms vless/reality RO 79.108.166.145:443 ← barabama
- 990ms vless/reality SK 196.245.153.104:443 ← barabama
- 1228ms vless/reality LV 94.183.234.245:443 ← barabama
- 1127ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 1344ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 1018ms vless/reality BG 195.123.226.21:443 ← barry-far
- 175ms vless/reality IE 185.204.92.7:52014 ← pattn-verified
- 294ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 176ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 297ms vless/reality MX 151.242.20.34:52014 ← barabama
- 2157ms vless/reality EE 79.182.72.146:443 ← barry-far
- 646ms vless/reality BE 82.152.192.7:52014 ← pattn-verified
- 649ms vless/reality DK 31.77.118.16:52014 ← pattn-verified
- 2159ms vless/reality BA 45.8.147.155:443 ← barry-far
- 650ms vless/reality BE 82.152.192.192:52014 ← pattn-verified
- 606ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 608ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 618ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 663ms vless/reality BE 82.152.192.176:52014 ← pattn-verified
- 790ms vless/reality AR 89.40.166.7:52014 ← pattn-verified
- 596ms vless/reality RS 87.86.210.7:52014 ← pattn-verified
- 607ms vless/reality LV 87.82.206.16:52014 ← pattn-verified
- 617ms vless/reality TM 212.60.154.16:52014 ← pattn-verified
- 646ms vless/reality LK 95.134.118.7:52014 ← pattn-verified
