# 节点收割报告

- 时间：2026-12-23 07:05 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：640/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 73, 2: 2449, 3: 3410}；TCP 存活分层：{0: 50, 1: 63, 2: 1993, 3: 2487}
- 未知地区 Reality：geo 前 1959 -> geo 后 71
- 真测候选分层：{0: 44, 1: 25, 2: 781, 3: 350}；通过分层：{0: 34, 1: 21, 2: 478, 3: 107}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 44, 2: 25, 3: 12, 4: 769, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 10, 2: 9, 3: 40}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 23, 1: 10, 2: 7, 3: 40}
- 协议：{'vless': 46, 'trojan': 15, 'hysteria2': 3, 'vmess': 6, 'ss': 10}
- 传输：{'reality': 40, 'tls': 15, 'ws-tls': 7, 'hy2': 3, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 39, 'HK': 15, 'KR': 3, 'SG': 9, 'IN': 2, 'EE': 2, 'NE': 1, 'AL': 1, 'RO': 1, 'GR': 1, 'SK': 1, 'OTHER': 4, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=2，未知 OTHER=4，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 5, ('vless', 'KR'): 3, ('vless', 'SG'): 8, ('vless', 'IN'): 2, ('vless', 'EE'): 2, ('vless', 'NE'): 1, ('vless', 'AL'): 1, ('vless', 'RO'): 1, ('vless', 'GR'): 1, ('vless', 'SK'): 1, ('trojan', 'JP'): 5, ('trojan', 'HK'): 6, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 2, ('trojan', 'OTHER'): 2, ('hysteria2', 'HK'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('ss', 'JP'): 10, ('vmess', 'HK'): 1}
- 延迟 ms：min 478 / median 877 / max 4581

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 905 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 7 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 106 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 311 |  |
| peasoft | 389 | 72 |  |
| node-sub-zixf | 1410 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 21 | 2 |  |
| passionsu-sg | 7 | 1 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 346 | 274 |  |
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

- 632ms vless/reality JP 38.207.136.179:443 ← barabama
- 639ms vless/reality JP 158.101.151.157:443 ← barabama
- 649ms vless/reality JP 116.206.93.33:443 ← barabama
- 658ms vless/reality JP 158.101.151.157:443 ← barabama
- 679ms vless/reality JP 103.137.215.121:443 ← barabama
- 681ms vless/reality JP 103.137.215.121:443 ← barabama
- 646ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 719ms vless/reality HK 82.24.145.119:443 ← barabama
- 639ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 810ms vless/reality HK 82.24.145.31:443 ← barabama
- 716ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1583ms vless/reality HK 82.24.145.31:443 ← barabama
- 862ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 690ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 641ms vless/reality JP 82.41.50.104:20057 ← barabama
- 695ms vless/reality JP 82.47.148.16:52014 ← barabama
- 1022ms vless/reality JP 140.238.55.215:46935 ← barabama
- 936ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 843ms vless/reality KR 8.220.198.29:443 ← barabama
- 968ms vless/reality SG 163.128.99.186:443 ← barry-far
- 971ms vless/reality SG 163.128.99.186:443 ← barry-far
- 957ms vless/reality SG 140.245.113.33:443 ← barabama
- 975ms vless/reality SG 66.90.116.78:443 ← barabama
- 1041ms vless/reality SG 163.128.98.245:443 ← barry-far
- 951ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1022ms vless/reality SG 163.128.98.104:443 ← barry-far
- 2182ms vless/reality KR 203.227.191.97:443 ← barabama
- 2779ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 2841ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1219ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 4581ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 999ms vless/reality IN in.smrtai.top:443 ← barabama
- 975ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 503ms vless/reality EE 79.182.72.98:443 ← barry-far
- 544ms vless/reality EE 79.182.72.77:443 ← barabama
- 615ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 676ms vless/reality AL 144.31.129.48:443 ← barry-far
- 559ms vless/reality RO 46.28.67.55:443 ← barabama
- 581ms vless/reality GR 85.90.197.220:443 ← barry-far
- 568ms vless/reality SK 196.245.153.104:443 ← barabama
- 696ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 660ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 627ms trojan/tls JP 94.177.131.173:443 ← barabama
- 651ms trojan/tls JP 94.177.131.173:443 ← barabama
- 1039ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 1031ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 1009ms trojan/tls HK 185.14.47.138:443 ← barabama
- 2009ms trojan/tls HK 185.14.47.138:443 ← barabama
- 916ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 538ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 575ms vless/ws-tls OTHER s4.ir-learn.com:443 ← alirewa-sub1
- 1318ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 1249ms trojan/ws-tls OTHER 172.67.155.224:443 ← morpheusadam-best
- 894ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 904ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 1041ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 708ms vmess/tls JP 82.47.148.26:1270 ← pattn-verified
- 717ms vmess/tls JP 163.8.44.17:1270 ← ghafas-all-plain
- 1085ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 643ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 659ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 489ms ss/ss JP 8.209.249.190:5555 ← openproxylist
- 478ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 481ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 478ms ss/ss JP 47.245.32.129:5555 ← ghafas-all-plain
- 685ms ss/ss JP 47.91.18.202:5555 ← ghafas-all-plain
- 1214ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1148ms ss/ss JP 47.74.18.249:5555 ← ghafas-all-plain
- 1308ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 1820ms ss/ss JP 47.74.9.21:5555 ← ghafas-all-plain
- 856ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 919ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1063ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1244ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1140ms trojan/tls JP sclass-c2.catcat321.com:20003 ← pawdroid
- 1816ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 487ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 877ms vless/plain KR 152.69.226.63:25555 ← ermaozi
- 3733ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 3029ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
