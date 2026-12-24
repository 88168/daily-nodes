# 节点收割报告

- 时间：2026-12-24 18:42 UTC
- TCP 预筛存活：7783 个进池；sing-box 真测通过：1161/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 70, 1: 62, 2: 2558, 3: 5233}；TCP 存活分层：{0: 53, 1: 53, 2: 2015, 3: 4268}
- 未知地区 Reality：geo 前 1742 -> geo 后 86
- 真测候选分层：{0: 48, 1: 49, 2: 1320, 3: 583}；通过分层：{0: 35, 1: 46, 2: 952, 3: 128}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 48, 2: 49, 3: 16, 4: 1304, 5: 583}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 18, 2: 3, 3: 40}；QX 专用 285 个（含 reality+ws 2 个），分层 {0: 21, 1: 18, 2: 165, 3: 81}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 251 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 113，Google+AI 107（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 52, 'trojan': 8, 'ss': 10, 'hysteria2': 1, 'vmess': 9}
- 传输：{'reality': 40, 'tls': 11, 'ws-tls': 13, 'ss': 10, 'hy2': 1, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 32, 'HK': 10, 'SG': 15, 'KR': 6, 'IN': 1, 'TH': 1, 'EE': 1, 'OTHER': 14}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=2，未知 OTHER=14，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 2, ('vless', 'SG'): 13, ('vless', 'KR'): 5, ('vless', 'IN'): 1, ('vless', 'TH'): 1, ('vless', 'EE'): 1, ('trojan', 'JP'): 3, ('trojan', 'HK'): 2, ('trojan', 'SG'): 2, ('vless', 'OTHER'): 11, ('trojan', 'OTHER'): 1, ('ss', 'JP'): 6, ('hysteria2', 'HK'): 1, ('ss', 'KR'): 1, ('vmess', 'JP'): 5, ('vmess', 'HK'): 2, ('ss', 'HK'): 3, ('vmess', 'OTHER'): 2}
- 延迟 ms：min 173 / median 813 / max 5246

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 285 | 285 |  |
| morpheusadam-best | 904 | 619 |  |
| pattn-verified | 881 | 715 |  |
| barry-far | 8273 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 9 | 8 |  |
| pawdroid-en | 20 | 16 |  |
| openproxylist | 150 | 58 |  |
| patterniha | 57 | 47 |  |
| tgparse-mixed | 7779 | 800 |  |
| lemonnova-nodes | 9 | 8 |  |
| free18 | 4 | 3 |  |
| barabama | 3901 | 800 |  |
| ermaozi | 396 | 216 |  |
| peasoft | 356 | 79 |  |
| node-sub-zixf | 1406 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 34 |  |
| passionsu-jp | 9 | 1 |  |
| passionsu-sg | 5 | 1 |  |
| alirewa-sub1 | 100 | 93 |  |
| iboxz-mix | 343 | 258 |  |
| shaoyouvip | 3 | 2 |  |
| wlget | 1 | 1 |  |
| mhdi-mix | 1649 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 214 | 0 |  |
| passionsu-hk | 1 | 0 |  |
| passionsu-tw | 1 | 0 |  |
| passionsu-kr | 0 | 0 |  |
| matin-all | 3974 | 800 |  |
| 4n0nymou3 | 2039 | 800 |  |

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

- 613ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 560ms vless/reality JP 38.207.136.179:443 ← barabama
- 566ms vless/reality JP 158.101.151.157:443 ← barabama
- 567ms vless/reality JP 158.101.151.157:443 ← barabama
- 603ms vless/reality JP 103.137.215.121:443 ← barabama
- 558ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 594ms vless/reality JP 116.206.93.33:443 ← barabama
- 772ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 612ms vless/reality JP 116.206.93.33:443 ← barabama
- 593ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 667ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 879ms vless/reality JP 31.76.91.98:443 ← morpheusadam-best
- 1556ms vless/reality JP 88.216.193.204:443 ← barabama
- 862ms vless/reality JP 31.76.91.98:443 ← tgparse-mixed
- 805ms vless/reality HK 82.24.145.119:443 ← morpheusadam-best
- 633ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 702ms vless/reality JP 82.47.148.16:52014 ← barabama
- 583ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 593ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 817ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 846ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 847ms vless/reality SG 163.128.98.104:443 ← barry-far
- 888ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 852ms vless/reality SG 163.128.99.186:443 ← barry-far
- 759ms vless/reality KR 8.220.198.29:443 ← morpheusadam-best
- 862ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 759ms vless/reality KR 8.220.198.29:443 ← matin-all
- 886ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 881ms vless/reality KR 203.227.191.97:443 ← barry-far
- 847ms vless/reality SG 50.7.21.192:443 ← pattn-verified
- 920ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 933ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 741ms vless/reality KR 221.168.46.13:443 ← tgparse-mixed
- 813ms vless/reality SG 203.27.106.51:443 ← tgparse-mixed
- 1102ms vless/reality SG 103.106.229.177:21003 ← pattn-verified
- 1091ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 2320ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 1010ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 961ms vless/reality TH 119.59.98.52:443 ← tgparse-mixed
- 676ms vless/reality EE 79.182.72.77:443 ← iboxz-mix
- 673ms trojan/tls JP 94.177.131.173:443 ← morpheusadam-lite
- 579ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 918ms trojan/tls HK 185.14.47.138:443 ← pattn-verified
- 1501ms vless/ws-tls HK icook.hk:443 ← tgparse-mixed
- 903ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 853ms trojan/tls SG 45.135.228.80:443 ← pattn-verified
- 823ms trojan/tls SG 43.156.36.253:443 ← tgparse-mixed
- 366ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← alirewa-sub1
- 413ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 442ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 451ms vless/ws-tls OTHER aws27-a0b2.ir-learn.com:443 ← pattn-verified
- 750ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 899ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 900ms trojan/tls OTHER glad-mallard.otter826.click:443 ← pattn-verified
- 1623ms vless/tls OTHER 194.77.69.247:443 ← pattn-verified
- 808ms ss/ss JP 84.247.155.196:443 ← 4n0nymou3
- 751ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 571ms trojan/tls JP 193.123.160.109:8443 ← iboxz-mix
- 321ms vless/ws-tls OTHER lfk45ky1.zibayeman.com:8443 ← alirewa-sub1
- 915ms vless/ws-tls OTHER 188.114.97.6:2083 ← morpheusadam-lite
- 927ms vless/ws-tls OTHER 188.114.99.137:2083 ← morpheusadam-lite
- 803ms ss/ss KR 43.203.181.82:8443 ← peasoft
- 714ms vmess/tls JP 163.8.44.8:1270 ← pattn-verified
- 740ms vmess/tls JP 163.8.44.17:1270 ← pattn-verified
- 578ms vmess/plain JP 161.33.20.255:8880 ← pattn-verified
- 566ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 585ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 645ms ss/ss JP 8.211.174.60:5555 ← ermaozi
- 820ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1496ms vmess/plain HK 156.245.232.239:35043 ← pattn-verified
- 1095ms vmess/plain HK dog-us.kunlun01dns.com:21012 ← matin-all
- 173ms ss/ss HK 151.242.20.27:19999 ← 4n0nymou3
- 439ms ss/ss HK 151.247.88.18:19999 ← 4n0nymou3
- 3098ms vless/ws-tls OTHER 172.66.40.229:2096 ← pattn-verified
- 2870ms ss/ss HK 38.207.142.92:3443 ← ermaozi
- 2653ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 3264ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 3312ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 4889ms vmess/ws-tls OTHER 199.181.197.1:8443 ← morpheusadam-best
- 5246ms vmess/ws-tls OTHER 172.64.80.1:8443 ← matin-all
