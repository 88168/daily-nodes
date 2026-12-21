# 节点收割报告

- 时间：2026-12-21 14:47 UTC
- TCP 预筛存活：5727 个进池；sing-box 真测通过：809/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 77, 1: 78, 2: 2217, 3: 3466}；TCP 存活分层：{0: 64, 1: 69, 2: 1792, 3: 2979}
- 未知地区 Reality：geo 前 1925 -> geo 后 59
- 真测候选分层：{0: 57, 1: 52, 2: 1091}；通过分层：{0: 43, 1: 45, 2: 721}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 52, 3: 21, 4: 1070}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 17, 2: 43}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 22, 1: 17, 2: 41}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 7, 'KR': 4, 'SG': 13, 'IN': 5, 'PH': 1, 'KH': 1, 'ID': 1, 'AT': 1, 'EE': 2, 'AL': 1, 'SK': 2, 'NE': 1, 'RO': 2, 'IL': 2, 'BA': 1, 'LV': 2, 'IE': 4, 'ZA': 1, 'LU': 1, 'BE': 3, 'CZ': 1, 'MX': 2, 'LT': 1, 'IS': 1, 'HR': 2, 'NO': 2, 'HU': 1, 'RS': 1, 'BG': 1}（近大陆 HK/TW/JP/SG/KR/MO=37，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 7, ('vless', 'KR'): 4, ('vless', 'SG'): 13, ('vless', 'IN'): 5, ('vless', 'PH'): 1, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'AT'): 1, ('vless', 'EE'): 2, ('vless', 'AL'): 1, ('vless', 'SK'): 2, ('vless', 'NE'): 1, ('vless', 'RO'): 2, ('vless', 'IL'): 2, ('vless', 'BA'): 1, ('vless', 'LV'): 2, ('vless', 'IE'): 4, ('vless', 'ZA'): 1, ('vless', 'LU'): 1, ('vless', 'BE'): 3, ('vless', 'CZ'): 1, ('vless', 'MX'): 2, ('vless', 'LT'): 1, ('vless', 'IS'): 1, ('vless', 'HR'): 2, ('vless', 'NO'): 2, ('vless', 'HU'): 1, ('vless', 'RS'): 1, ('vless', 'BG'): 1}
- 延迟 ms：min 254 / median 760 / max 5146

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 959 | 800 |  |
| barry-far | 9102 | 800 |  |
| ghafas-all-plain | 1500 | 800 |  |
| pawdroid | 9 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 132 |  |
| patterniha | 117 | 61 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 386 |  |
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

- 642ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 639ms vless/reality JP 38.207.136.179:443 ← barabama
- 657ms vless/reality JP 116.206.93.33:443 ← barabama
- 760ms vless/reality HK 82.24.145.119:443 ← barabama
- 692ms vless/reality JP 23.175.24.62:443 ← barry-far
- 864ms vless/reality HK 210.0.244.253:443 ← barabama
- 958ms vless/reality JP 103.137.215.121:443 ← barabama
- 716ms vless/reality JP 23.175.24.78:443 ← barry-far
- 873ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 2487ms vless/reality HK 82.24.145.31:443 ← barabama
- 693ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 648ms vless/reality JP 82.41.50.104:20057 ← barabama
- 657ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 706ms vless/reality JP 82.47.148.16:52014 ← barabama
- 674ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 867ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 941ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 1006ms vless/reality JP 140.238.55.215:46935 ← barabama
- 891ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 824ms vless/reality KR 8.220.198.29:443 ← barabama
- 849ms vless/reality KR 203.227.191.97:443 ← barry-far
- 964ms vless/reality SG 66.90.116.78:443 ← barabama
- 966ms vless/reality SG 66.90.116.135:443 ← barabama
- 1047ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1396ms vless/reality SG 140.245.113.33:443 ← barabama
- 943ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1419ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 800ms vless/reality KR 141.164.34.105:52014 ← pattn-verified
- 899ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 904ms vless/reality SG 149.88.106.72:52014 ← barabama
- 907ms vless/reality SG 178.83.114.88:52014 ← barabama
- 926ms vless/reality SG 178.83.114.52:52014 ← barabama
- 1211ms vless/reality SG 103.106.229.177:21001 ← node-sub-zixf
- 932ms vless/reality SG 149.88.107.38:52014 ← ghafas-all-plain
- 1643ms vless/reality SG 146.235.18.14:47776 ← barabama
- 1662ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 5146ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 826ms vless/reality IN 178.212.35.198:443 ← barabama
- 1063ms vless/reality IN in.smrtai.top:443 ← barabama
- 1068ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 922ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 897ms vless/reality KH 164.37.216.7:52014 ← barabama
- 907ms vless/reality IN 155.117.141.16:52014 ← barabama
- 914ms vless/reality IN 155.117.141.7:52014 ← barabama
- 907ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 458ms vless/reality AT 62.60.239.64:443 ← barry-far
- 468ms vless/reality EE 79.182.72.77:443 ← barabama
- 479ms vless/reality AL 144.31.129.48:443 ← barry-far
- 561ms vless/reality SK 196.245.153.104:443 ← barabama
- 618ms vless/reality NE 196.196.148.85:443 ← barabama
- 628ms vless/reality RO 46.28.67.55:443 ← barabama
- 633ms vless/reality RO 79.108.166.145:443 ← barabama
- 767ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 870ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1274ms vless/reality LV 94.183.234.245:443 ← barabama
- 395ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 378ms vless/reality LV 87.82.206.16:52014 ← pattn-verified
- 387ms vless/reality IE 151.245.149.7:52014 ← pattn-verified
- 1445ms vless/reality ZA 129.232.175.90:8443 ← pattn-verified
- 407ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 410ms vless/reality IE 212.80.221.206:3939 ← tgparse-mixed
- 300ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 432ms vless/reality BE 82.152.192.176:52014 ← pattn-verified
- 436ms vless/reality BE 82.152.192.152:52014 ← pattn-verified
- 441ms vless/reality CZ 91.146.124.16:52014 ← pattn-verified
- 441ms vless/reality BE 82.152.192.224:52014 ← pattn-verified
- 328ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 254ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 269ms vless/reality MX 151.242.20.34:52014 ← pattn-verified
- 377ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 411ms vless/reality IS 158.173.199.7:52014 ← pattn-verified
- 514ms vless/reality HR 82.47.142.16:52014 ← pattn-verified
- 2264ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 524ms vless/reality NO 82.40.51.7:52014 ← pattn-verified
- 530ms vless/reality SK 178.83.150.16:52014 ← pattn-verified
- 498ms vless/reality HR 82.47.142.7:52014 ← barabama
- 507ms vless/reality HU 87.229.35.7:52014 ← barabama
- 376ms vless/reality RS 87.86.210.16:52014 ← pattn-verified
- 683ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 524ms vless/reality NO 82.40.51.16:52014 ← barabama
