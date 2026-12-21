# 节点收割报告

- 时间：2026-12-21 22:05 UTC
- TCP 预筛存活：5895 个进池；sing-box 真测通过：811/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 78, 1: 69, 2: 2251, 3: 3602}；TCP 存活分层：{0: 63, 1: 59, 2: 1816, 3: 2912}
- 未知地区 Reality：geo 前 1939 -> geo 后 74
- 真测候选分层：{0: 56, 1: 47, 2: 1097}；通过分层：{0: 37, 1: 45, 2: 729}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 56, 2: 47, 3: 22, 4: 1075}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 16, 1: 18, 2: 46}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 18, 1: 18, 2: 44}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 10, 'HK': 6, 'KR': 5, 'SG': 13, 'IN': 4, 'PH': 1, 'KH': 1, 'ID': 1, 'AT': 1, 'AL': 1, 'RO': 1, 'EE': 5, 'IL': 2, 'NE': 1, 'BG': 1, 'SK': 3, 'BA': 1, 'LV': 2, 'IE': 6, 'BE': 3, 'MX': 2, 'LU': 2, 'LT': 1, 'RS': 1, 'IS': 1, 'EG': 1, 'CO': 1, 'MD': 1, 'CZ': 1, 'NO': 1}（近大陆 HK/TW/JP/SG/KR/MO=34，亚洲其它=7，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 10, ('vless', 'HK'): 6, ('vless', 'KR'): 5, ('vless', 'SG'): 13, ('vless', 'IN'): 4, ('vless', 'PH'): 1, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'AT'): 1, ('vless', 'AL'): 1, ('vless', 'RO'): 1, ('vless', 'EE'): 5, ('vless', 'IL'): 2, ('vless', 'NE'): 1, ('vless', 'BG'): 1, ('vless', 'SK'): 3, ('vless', 'BA'): 1, ('vless', 'LV'): 2, ('vless', 'IE'): 6, ('vless', 'BE'): 3, ('vless', 'MX'): 2, ('vless', 'LU'): 2, ('vless', 'LT'): 1, ('vless', 'RS'): 1, ('vless', 'IS'): 1, ('vless', 'EG'): 1, ('vless', 'CO'): 1, ('vless', 'MD'): 1, ('vless', 'CZ'): 1, ('vless', 'NO'): 1}
- 延迟 ms：min 249 / median 777 / max 7358

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 959 | 800 |  |
| barry-far | 9072 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 5 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 134 |  |
| patterniha | 183 | 167 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 380 |  |
| peasoft | 372 | 98 |  |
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

- 662ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 663ms vless/reality JP 38.207.136.179:443 ← barabama
- 666ms vless/reality JP 116.206.93.33:443 ← barabama
- 733ms vless/reality HK 82.24.145.119:443 ← barabama
- 782ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 887ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 1653ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 691ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 702ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 702ms vless/reality JP 82.47.148.16:52014 ← barabama
- 693ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 905ms vless/reality HK 151.247.44.7:52014 ← barabama
- 892ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 820ms vless/reality KR 203.227.191.97:443 ← barry-far
- 832ms vless/reality KR 8.220.198.29:443 ← barabama
- 942ms vless/reality SG 163.128.99.186:443 ← barabama
- 955ms vless/reality SG 66.90.116.135:443 ← barabama
- 963ms vless/reality SG 66.90.116.78:443 ← barabama
- 1157ms vless/reality SG 140.245.113.33:443 ← barabama
- 958ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1027ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1402ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 998ms vless/reality KR 47.80.19.173:2053 ← barabama
- 797ms vless/reality KR 141.164.34.105:52014 ← pattn-verified
- 918ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 907ms vless/reality SG 178.83.114.52:52014 ← barabama
- 909ms vless/reality SG 149.88.106.72:52014 ← barabama
- 921ms vless/reality SG 178.83.114.88:52014 ← barabama
- 916ms vless/reality SG 149.88.107.38:52014 ← ghafas-all-plain
- 1427ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1344ms vless/reality SG 146.235.18.14:47776 ← barabama
- 6117ms vless/reality HK 82.24.145.31:443 ← barabama
- 6559ms vless/reality JP 140.238.55.215:46935 ← barabama
- 828ms vless/reality IN 178.212.35.198:443 ← barabama
- 842ms vless/reality IN in.smrtai.top:443 ← barabama
- 7358ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 907ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 901ms vless/reality KH 164.37.216.7:52014 ← barabama
- 909ms vless/reality IN 155.117.141.7:52014 ← barabama
- 910ms vless/reality ID 87.229.48.7:52014 ← barabama
- 922ms vless/reality IN 155.117.141.16:52014 ← barabama
- 432ms vless/reality AT 62.60.239.64:443 ← barry-far
- 482ms vless/reality AL 144.31.129.48:443 ← barry-far
- 569ms vless/reality RO 46.28.67.55:443 ← barabama
- 497ms vless/reality EE 79.182.72.77:443 ← barry-far
- 665ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 724ms vless/reality NE 196.196.148.85:443 ← barabama
- 771ms vless/reality BG 195.123.226.21:443 ← barabama
- 706ms vless/reality EE 79.182.72.116:443 ← barabama
- 930ms vless/reality SK 196.245.153.104:443 ← barabama
- 875ms vless/reality EE 79.182.72.146:443 ← barry-far
- 777ms vless/reality BA 45.8.147.155:443 ← barry-far
- 952ms vless/reality LV 94.183.234.245:443 ← barabama
- 1127ms vless/reality EE 185.88.37.245:443 ← barry-far
- 1067ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 383ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 401ms vless/reality IE 212.80.221.206:3939 ← barry-far
- 445ms vless/reality BE 82.152.192.168:52014 ← pattn-verified
- 249ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 261ms vless/reality MX 151.242.20.34:52014 ← pattn-verified
- 379ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 505ms vless/reality BE 82.152.192.85:52014 ← pattn-verified
- 439ms vless/reality BE 82.152.192.65:52014 ← pattn-verified
- 379ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 384ms vless/reality RS 87.86.210.16:52014 ← pattn-verified
- 387ms vless/reality IS 158.173.199.7:52014 ← pattn-verified
- 388ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 388ms vless/reality LU 158.173.198.16:52014 ← pattn-verified
- 391ms vless/reality CO 78.105.114.7:52014 ← pattn-verified
- 403ms vless/reality MD 158.173.196.80:52014 ← pattn-verified
- 407ms vless/reality IE 151.245.149.7:52014 ← pattn-verified
- 410ms vless/reality LV 87.82.206.16:52014 ← pattn-verified
- 318ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 330ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 535ms vless/reality IE zibanabz.jonsonvip.ir:3939 ← barry-far
- 490ms vless/reality CZ 91.146.124.16:52014 ← pattn-verified
- 525ms vless/reality NO 82.40.51.7:52014 ← pattn-verified
- 525ms vless/reality SK 178.83.150.16:52014 ← pattn-verified
- 2277ms vless/reality SK 196.245.153.111:443 ← barabama
- 603ms vless/reality IE zibanabz.jonsonvip.ir:8080 ← barry-far
