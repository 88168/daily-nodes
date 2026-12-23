# 节点收割报告

- 时间：2026-12-23 03:58 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：655/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 66, 1: 74, 2: 2219, 3: 3641}；TCP 存活分层：{0: 54, 1: 62, 2: 1771, 3: 2736}
- 未知地区 Reality：geo 前 1730 -> geo 后 71
- 真测候选分层：{0: 46, 1: 21, 2: 783, 3: 350}；通过分层：{0: 32, 1: 19, 2: 492, 3: 112}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 46, 2: 21, 3: 13, 4: 770, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 11, 2: 9, 3: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 21, 1: 11, 2: 8, 3: 40}
- 协议：{'vless': 51, 'trojan': 11, 'hysteria2': 3, 'vmess': 5, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 12, 'tls': 10, 'hy2': 3, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 33, 'HK': 13, 'KR': 5, 'SG': 17, 'IN': 2, 'EE': 2, 'SK': 1, 'AL': 1, 'GR': 1, 'RO': 1, 'NE': 1, 'OTHER': 1, 'CR': 1, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=69，亚洲其它=2，未知 OTHER=1，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 7, ('vless', 'KR'): 5, ('vless', 'SG'): 11, ('vless', 'IN'): 2, ('vless', 'EE'): 2, ('vless', 'SK'): 1, ('vless', 'AL'): 1, ('vless', 'GR'): 1, ('vless', 'RO'): 1, ('vless', 'NE'): 1, ('trojan', 'JP'): 2, ('trojan', 'HK'): 3, ('trojan', 'SG'): 3, ('trojan', 'OTHER'): 1, ('trojan', 'CR'): 1, ('hysteria2', 'HK'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('ss', 'JP'): 7, ('ss', 'SG'): 3}
- 延迟 ms：min 105 / median 784 / max 6338

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 12 | 12 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 115 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 313 |  |
| peasoft | 389 | 75 |  |
| node-sub-zixf | 1403 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 16 | 2 |  |
| passionsu-sg | 8 | 4 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 346 | 277 |  |
| shaoyouvip | 46 | 36 |  |
| wlget | 24 | 20 |  |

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

- 530ms vless/reality JP 38.207.136.179:443 ← barabama
- 537ms vless/reality JP 158.101.151.157:443 ← barabama
- 539ms vless/reality JP 116.206.93.33:443 ← barabama
- 539ms vless/reality JP 158.101.151.157:443 ← barabama
- 540ms vless/reality JP 103.137.215.121:443 ← barabama
- 544ms vless/reality JP 103.137.215.121:443 ← barabama
- 526ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 551ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 568ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 760ms vless/reality HK 82.24.145.31:443 ← barabama
- 828ms vless/reality HK 82.24.145.119:443 ← barabama
- 970ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 683ms vless/reality JP 82.47.148.7:52014 ← barabama
- 681ms vless/reality JP 82.47.148.16:52014 ← barabama
- 915ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1554ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1393ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 2811ms vless/reality HK 82.24.145.31:443 ← barabama
- 734ms vless/reality KR 8.220.198.29:443 ← barabama
- 875ms vless/reality SG 163.128.98.245:443 ← barry-far
- 899ms vless/reality SG 163.128.99.186:443 ← barry-far
- 908ms vless/reality SG 66.90.116.78:443 ← barabama
- 924ms vless/reality SG 140.245.113.33:443 ← barabama
- 855ms vless/reality SG 163.128.98.104:443 ← barry-far
- 893ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1144ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1647ms vless/reality KR 203.227.191.97:443 ← barabama
- 1098ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 1971ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 6338ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 1017ms vless/reality IN in.smrtai.top:443 ← barabama
- 1028ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 575ms vless/reality EE 79.182.72.98:443 ← barry-far
- 564ms vless/reality EE 79.182.72.77:443 ← barabama
- 646ms vless/reality SK 196.245.153.104:443 ← barabama
- 682ms vless/reality AL 144.31.129.48:443 ← barry-far
- 684ms vless/reality GR 85.90.197.220:443 ← barry-far
- 661ms vless/reality RO 46.28.67.55:443 ← barabama
- 737ms vless/reality NE 196.196.148.85:443 ← barry-far
- 6308ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 693ms vless/ws-tls JP 45.32.250.130:443 ← barabama
- 1194ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 1219ms vless/ws-tls HK 124.244.55.157:443 ← barabama
- 535ms trojan/tls JP 94.177.131.173:443 ← barabama
- 558ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 859ms trojan/tls HK 185.14.47.138:443 ← barabama
- 959ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 1491ms vless/ws-tls SG 43.174.195.1:443 ← barabama
- 1813ms vless/ws-tls KR 123.111.169.70:443 ← barabama
- 784ms trojan/tls SG 45.135.228.80:443 ← barabama
- 622ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 710ms trojan/ws-tls CR 190.93.246.83:443 ← morpheusadam-best
- 772ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 774ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 675ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-best
- 811ms trojan/tls SG 86.38.247.109:2087 ← barabama
- 821ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 596ms vmess/tls JP 82.47.148.26:1270 ← node-sub-zixf
- 681ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 1420ms vless/ws-tls SG 142.91.101.39:627 ← barabama
- 1089ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← barabama
- 528ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 544ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 1545ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 410ms ss/ss JP 8.216.18.170:5555 ← openproxylist
- 105ms vless/plain SG 104.26.13.31:8080 ← ermaozi
- 1408ms ss/ss JP 8.216.17.86:6666 ← ghafas-all-plain
- 1495ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1642ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 746ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 798ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1318ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 1426ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 398ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 743ms vless/plain KR 152.69.226.63:25555 ← ermaozi
- 662ms ss/ss SG 149.88.107.74:19999 ← ermaozi
- 672ms ss/ss SG 149.88.107.47:19999 ← ermaozi
- 608ms ss/ss SG 155.117.215.18:19999 ← ghafas-all-plain
- 2728ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 4349ms ss/ss JP 47.74.17.125:5555 ← ermaozi
