# 节点收割报告

- 时间：2026-12-22 16:43 UTC
- TCP 预筛存活：5896 个进池；sing-box 真测通过：857/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 85, 2: 2417, 3: 3430}；TCP 存活分层：{0: 57, 1: 77, 2: 1969, 3: 2743}
- 未知地区 Reality：geo 前 1993 -> geo 后 67
- 真测候选分层：{0: 51, 1: 63, 2: 1086}；通过分层：{0: 36, 1: 55, 2: 766}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 51, 2: 63, 3: 16, 4: 1070}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 15, 1: 29, 2: 36}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 17, 1: 29, 2: 34}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 11, 'HK': 4, 'KR': 12, 'SG': 16, 'TW': 1, 'IN': 4, 'KH': 1, 'PH': 2, 'ID': 1, 'EE': 3, 'AT': 1, 'RO': 2, 'IL': 1, 'NE': 2, 'LV': 2, 'BG': 1, 'SK': 1, 'AL': 2, 'GR': 1, 'BE': 3, 'MX': 2, 'IE': 2, 'BY': 1, 'DK': 1, 'EG': 1, 'LU': 1, 'LT': 1}（近大陆 HK/TW/JP/SG/KR/MO=44，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 11, ('vless', 'HK'): 4, ('vless', 'KR'): 12, ('vless', 'SG'): 16, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'ID'): 1, ('vless', 'EE'): 3, ('vless', 'AT'): 1, ('vless', 'RO'): 2, ('vless', 'IL'): 1, ('vless', 'NE'): 2, ('vless', 'LV'): 2, ('vless', 'BG'): 1, ('vless', 'SK'): 1, ('vless', 'AL'): 2, ('vless', 'GR'): 1, ('vless', 'BE'): 3, ('vless', 'MX'): 2, ('vless', 'IE'): 2, ('vless', 'BY'): 1, ('vless', 'DK'): 1, ('vless', 'EG'): 1, ('vless', 'LU'): 1, ('vless', 'LT'): 1}
- 延迟 ms：min 252 / median 900 / max 5397

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 994 | 800 |  |
| barry-far | 8798 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 1 | 1 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 139 |  |
| patterniha | 183 | 175 |  |
| tgparse-mixed | 8233 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 450 | 321 |  |
| peasoft | 397 | 80 |  |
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

- 755ms vless/reality JP 103.137.215.121:443 ← barabama
- 758ms vless/reality JP 38.207.136.179:443 ← barabama
- 761ms vless/reality JP 158.101.151.157:443 ← barabama
- 745ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 825ms vless/reality JP 116.206.93.33:443 ← barabama
- 1825ms vless/reality HK 82.24.145.119:443 ← barabama
- 690ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 741ms vless/reality JP 82.47.148.25:52014 ← barabama
- 750ms vless/reality JP 82.47.148.7:52014 ← barabama
- 906ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 1098ms vless/reality JP 140.238.55.215:46935 ← barabama
- 674ms vless/reality KR 4d4f0et.ee5.tidalnest.shop:443 ← barabama
- 883ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 962ms vless/reality SG 66.90.116.135:443 ← barabama
- 963ms vless/reality SG 66.90.116.78:443 ← barabama
- 1045ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1118ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1174ms vless/reality SG 140.245.113.33:443 ← barabama
- 2741ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1171ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1717ms vless/reality KR 55661dt.nl26.hopnode.icu:443 ← barry-far
- 1557ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 900ms vless/reality KR 158.247.233.85:52014 ← pattn-verified
- 926ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 934ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 943ms vless/reality KR 158.247.239.153:52014 ← pattn-verified
- 918ms vless/reality SG 149.88.106.72:52014 ← barabama
- 985ms vless/reality KR 158.247.197.93:52014 ← pattn-verified
- 909ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 938ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 947ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 947ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 970ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 948ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 948ms vless/reality SG 178.83.114.79:52014 ← pattn-verified
- 953ms vless/reality KR 64.176.226.66:52014 ← pattn-verified
- 759ms vless/reality TW 136.176.200.7:52014 ← ghafas-all-plain
- 865ms vless/reality SG 155.117.215.16:52014 ← node-sub-zixf
- 1399ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 940ms vless/reality SG 149.88.107.35:52014 ← node-sub-zixf
- 1239ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 5000ms vless/reality JP 23.175.24.62:443 ← barry-far
- 5397ms vless/reality HK 82.24.145.31:443 ← barabama
- 5007ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 872ms vless/reality IN in.smrtai.top:443 ← barabama
- 854ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 863ms vless/reality IN 155.117.141.7:52014 ← barabama
- 864ms vless/reality IN 155.117.141.16:52014 ← barabama
- 867ms vless/reality KH 164.37.216.7:52014 ← barabama
- 867ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 876ms vless/reality PH 217.119.143.18:52014 ← node-sub-zixf
- 875ms vless/reality ID 87.229.48.7:52014 ← barabama
- 507ms vless/reality EE 79.182.72.98:443 ← barry-far
- 519ms vless/reality EE 79.182.72.77:443 ← barabama
- 572ms vless/reality AT 62.60.239.64:443 ← barry-far
- 572ms vless/reality RO 46.28.67.55:443 ← barabama
- 575ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 619ms vless/reality RO 79.108.166.145:443 ← barabama
- 627ms vless/reality NE 196.196.148.85:443 ← barabama
- 537ms vless/reality LV 72.56.53.26:443 ← barry-far
- 905ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1166ms vless/reality SK 196.245.153.104:443 ← barabama
- 1732ms vless/reality LV 94.183.234.245:443 ← barabama
- 894ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1950ms vless/reality GR 85.90.197.220:443 ← barabama
- 452ms vless/reality BE 82.152.192.7:52014 ← pattn-verified
- 254ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 1831ms vless/reality EE 79.182.72.146:443 ← barabama
- 297ms vless/reality IE 185.204.92.7:52014 ← pattn-verified
- 1054ms vless/reality BY by-01.hidy.dev:443 ← ghafas-all-plain
- 252ms vless/reality MX 151.242.20.34:52014 ← barabama
- 438ms vless/reality DK 31.77.118.16:52014 ← pattn-verified
- 2070ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 364ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 369ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 1888ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 303ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 424ms vless/reality BE 82.152.192.192:52014 ← pattn-verified
- 435ms vless/reality BE 82.152.192.176:52014 ← pattn-verified
- 362ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
