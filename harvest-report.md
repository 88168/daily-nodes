# 节点收割报告

- 时间：2026-12-22 00:02 UTC
- TCP 预筛存活：5896 个进池；sing-box 真测通过：817/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 80, 1: 71, 2: 2251, 3: 3598}；TCP 存活分层：{0: 66, 1: 60, 2: 1812, 3: 2929}
- 未知地区 Reality：geo 前 1955 -> geo 后 75
- 真测候选分层：{0: 58, 1: 48, 2: 1094}；通过分层：{0: 41, 1: 46, 2: 730}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 48, 3: 23, 4: 1071}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 18, 2: 43}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 21, 1: 18, 2: 41}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 6, 'KR': 5, 'SG': 13, 'IN': 4, 'PH': 2, 'KH': 1, 'ID': 1, 'GR': 1, 'AT': 2, 'AL': 1, 'SK': 2, 'RO': 2, 'EE': 4, 'BG': 1, 'NE': 1, 'IL': 2, 'LV': 3, 'MX': 2, 'IE': 3, 'LU': 2, 'BE': 3, 'CO': 1, 'EG': 1, 'RS': 1, 'MD': 1, 'LT': 1, 'IS': 1}（近大陆 HK/TW/JP/SG/KR/MO=37，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 6, ('vless', 'KR'): 5, ('vless', 'SG'): 13, ('vless', 'IN'): 4, ('vless', 'PH'): 2, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'GR'): 1, ('vless', 'AT'): 2, ('vless', 'AL'): 1, ('vless', 'SK'): 2, ('vless', 'RO'): 2, ('vless', 'EE'): 4, ('vless', 'BG'): 1, ('vless', 'NE'): 1, ('vless', 'IL'): 2, ('vless', 'LV'): 3, ('vless', 'MX'): 2, ('vless', 'IE'): 3, ('vless', 'LU'): 2, ('vless', 'BE'): 3, ('vless', 'CO'): 1, ('vless', 'EG'): 1, ('vless', 'RS'): 1, ('vless', 'MD'): 1, ('vless', 'LT'): 1, ('vless', 'IS'): 1}
- 延迟 ms：min 213 / median 766 / max 8107

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 959 | 800 |  |
| barry-far | 9073 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 6 | 5 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 133 |  |
| patterniha | 183 | 159 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 381 |  |
| peasoft | 399 | 136 |  |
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

- 578ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 565ms vless/reality JP 116.206.93.33:443 ← barabama
- 571ms vless/reality JP 38.207.136.179:443 ← barabama
- 643ms vless/reality JP 103.137.215.121:443 ← barabama
- 827ms vless/reality HK 82.24.145.119:443 ← barabama
- 571ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 661ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 590ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 717ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 719ms vless/reality JP 82.47.148.16:52014 ← barabama
- 766ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 796ms vless/reality HK 151.247.44.16:52014 ← node-sub-zixf
- 2815ms vless/reality HK 82.24.145.31:443 ← barabama
- 2874ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 743ms vless/reality KR 203.227.191.97:443 ← barry-far
- 752ms vless/reality KR 8.220.198.29:443 ← barabama
- 853ms vless/reality SG 163.128.99.186:443 ← barry-far
- 854ms vless/reality SG 66.90.116.78:443 ← barabama
- 861ms vless/reality SG 66.90.116.135:443 ← barabama
- 900ms vless/reality SG 5.34.177.164:443 ← barry-far
- 837ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1115ms vless/reality SG 140.245.113.33:443 ← barabama
- 933ms vless/reality KR 47.80.19.173:2053 ← barabama
- 1331ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 732ms vless/reality KR 141.164.34.105:52014 ← pattn-verified
- 810ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 808ms vless/reality SG 149.88.106.72:52014 ← barabama
- 808ms vless/reality SG 178.83.114.88:52014 ← barabama
- 810ms vless/reality SG 178.83.114.52:52014 ← barabama
- 805ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 1278ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1290ms vless/reality SG 146.235.18.14:47776 ← barabama
- 4967ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 6577ms vless/reality JP 23.175.24.62:443 ← barry-far
- 5947ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 6262ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 903ms vless/reality IN in.smrtai.top:443 ← barabama
- 923ms vless/reality IN 178.212.35.198:443 ← barabama
- 8107ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 815ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 807ms vless/reality IN 155.117.141.7:52014 ← barabama
- 808ms vless/reality KH 164.37.216.7:52014 ← barabama
- 811ms vless/reality IN 155.117.141.16:52014 ← barabama
- 811ms vless/reality ID 87.229.48.7:52014 ← barabama
- 797ms vless/reality PH 217.119.143.18:52014 ← ghafas-all-plain
- 656ms vless/reality GR 85.90.197.220:443 ← pattn-verified
- 546ms vless/reality AT 62.60.239.64:443 ← barry-far
- 560ms vless/reality AL 144.31.129.48:443 ← barry-far
- 640ms vless/reality SK 196.245.153.104:443 ← barabama
- 667ms vless/reality RO 46.28.67.55:443 ← barabama
- 604ms vless/reality EE 79.182.72.77:443 ← barry-far
- 710ms vless/reality BG 195.123.226.21:443 ← barry-far
- 722ms vless/reality NE 196.196.148.85:443 ← barabama
- 828ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 659ms vless/reality LV 72.56.53.26:443 ← barry-far
- 852ms vless/reality LV 94.183.234.245:443 ← barabama
- 831ms vless/reality EE 185.88.37.245:443 ← barry-far
- 715ms vless/reality RO 79.108.166.145:443 ← barabama
- 1167ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 1022ms vless/reality EE 79.182.72.146:443 ← barabama
- 1745ms vless/reality SK 196.245.153.111:443 ← barabama
- 1713ms vless/reality AT 45.88.183.55:443 ← barabama
- 227ms vless/reality MX 151.242.20.34:52014 ← pattn-verified
- 231ms vless/reality MX 151.242.20.7:52014 ← pattn-verified
- 545ms vless/reality IE 212.80.221.206:3939 ← barry-far
- 503ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 504ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 518ms vless/reality BE 82.152.192.168:52014 ← pattn-verified
- 546ms vless/reality BE 82.152.192.65:52014 ← pattn-verified
- 432ms vless/reality CO 78.105.114.7:52014 ← pattn-verified
- 556ms vless/reality BE 82.152.192.117:52014 ← pattn-verified
- 489ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
- 492ms vless/reality RS 87.86.210.16:52014 ← pattn-verified
- 493ms vless/reality MD 158.173.196.80:52014 ← pattn-verified
- 493ms vless/reality LU 158.173.198.16:52014 ← pattn-verified
- 499ms vless/reality IE 151.245.149.7:52014 ← pattn-verified
- 503ms vless/reality LV 87.82.206.16:52014 ← pattn-verified
- 504ms vless/reality LT 87.86.208.7:52014 ← pattn-verified
- 507ms vless/reality IS 158.173.199.7:52014 ← pattn-verified
- 213ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
