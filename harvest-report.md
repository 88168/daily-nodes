# 节点收割报告

- 时间：2026-12-23 20:39 UTC
- TCP 预筛存活：8019 个进池；sing-box 真测通过：998/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 48, 1: 71, 2: 2005, 3: 6024}；TCP 存活分层：{0: 29, 1: 62, 2: 1527, 3: 4414}
- 未知地区 Reality：geo 前 1702 -> geo 后 71
- 真测候选分层：{0: 26, 1: 52, 2: 1187, 3: 735}；通过分层：{0: 19, 1: 39, 2: 789, 3: 151}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 26, 2: 52, 3: 17, 4: 1170, 5: 735}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 11, 1: 13, 2: 16, 3: 40}；QX 专用 219 个（含 reality+ws 2 个），分层 {0: 13, 1: 13, 2: 97, 3: 96}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 179 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 112，Google+AI 105（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 49, 'trojan': 9, 'ss': 10, 'hysteria2': 4, 'vmess': 8}
- 传输：{'reality': 40, 'tls': 12, 'ws-tls': 9, 'ss': 10, 'hy2': 4, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 28, 'SG': 14, 'KR': 2, 'IN': 2, 'EE': 1, 'NE': 2, 'AL': 2, 'BY': 1, 'KZ': 1, 'BA': 1, 'US': 6, 'HK': 9, 'OTHER': 9, 'IE': 1, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=54，亚洲其它=2，未知 OTHER=9，远地区=6）
- 协议×地区：{('vless', 'JP'): 11, ('vless', 'SG'): 11, ('vless', 'KR'): 2, ('vless', 'IN'): 2, ('vless', 'EE'): 1, ('vless', 'NE'): 2, ('vless', 'AL'): 2, ('vless', 'BY'): 1, ('vless', 'KZ'): 1, ('vless', 'BA'): 1, ('vless', 'US'): 6, ('trojan', 'JP'): 3, ('trojan', 'HK'): 2, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 8, ('vless', 'IE'): 1, ('ss', 'JP'): 7, ('hysteria2', 'HK'): 4, ('vmess', 'JP'): 7, ('trojan', 'TW'): 1, ('ss', 'HK'): 3, ('vmess', 'OTHER'): 1}
- 延迟 ms：min 112 / median 780 / max 6017

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 908 | 800 |  |
| barry-far | 8192 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 7 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 120 |  |
| patterniha | 45 | 36 |  |
| tgparse-mixed | 7621 | 800 |  |
| lemonnova-nodes | 5 | 4 |  |
| free18 | 4 | 3 |  |
| barabama | 614 | 564 |  |
| ermaozi | 442 | 284 |  |
| peasoft | 323 | 47 |  |
| node-sub-zixf | 1417 | 800 |  |
| free-nodes | 61 | 21 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 11 | 1 |  |
| passionsu-sg | 8 | 3 |  |
| alirewa-sub1 | 100 | 82 |  |
| iboxz-mix | 346 | 272 |  |
| shaoyouvip | 1 | 1 |  |
| wlget | 1 | 1 |  |
| mhdi-mix | 1684 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 3 | 2 |  |
| passionsu-tw | 3 | 1 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3973 | 800 |  |
| 4n0nymou3 | 2062 | 800 |  |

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

- 580ms vless/reality JP 103.137.215.121:443 ← barry-far
- 558ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 566ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 567ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 560ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 663ms vless/reality JP 31.76.91.98:443 ← tgparse-mixed
- 844ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 648ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 705ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 1530ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1588ms vless/reality JP 177.3.88.104:46977 ← 4n0nymou3
- 848ms vless/reality SG 163.128.98.104:443 ← node-sub-zixf
- 863ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 747ms vless/reality KR 8.220.198.29:443 ← barry-far
- 850ms vless/reality SG 163.128.98.104:443 ← barry-far
- 860ms vless/reality SG 163.128.98.245:443 ← barry-far
- 887ms vless/reality SG 163.128.99.186:443 ← barry-far
- 894ms vless/reality SG 163.128.99.186:443 ← barry-far
- 859ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 882ms vless/reality SG 66.90.116.135:443 ← 4n0nymou3
- 1254ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1049ms vless/reality SG 5.34.177.164:443 ← barry-far
- 2041ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1099ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 942ms vless/reality IN 178.212.35.198:443 ← morpheusadam-best
- 924ms vless/reality IN in.smrtai.top:443 ← morpheusadam-best
- 619ms vless/reality EE 79.182.72.98:443 ← barry-far
- 764ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 780ms vless/reality AL 144.31.129.48:443 ← barry-far
- 717ms vless/reality BY by-01.hidy.dev:443 ← barry-far
- 823ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 1057ms vless/reality KZ 176.12.79.55:443 ← pawdroid
- 1091ms vless/reality NE 196.196.148.227:443 ← passionsu-cn
- 959ms vless/reality BA 45.8.147.155:443 ← matin-all
- 112ms vless/reality US 5.161.29.23:443 ← pattn-verified
- 118ms vless/reality US 5.161.16.83:443 ← pattn-verified
- 192ms vless/reality US 185.95.231.156:443 ← pattn-verified
- 326ms vless/reality US 45.144.112.55:443 ← pattn-verified
- 146ms vless/reality US 47.253.226.114:443 ← pattn-verified
- 415ms vless/reality US 207.244.243.12:443 ← pattn-verified
- 615ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 601ms trojan/tls JP 94.177.131.173:443 ← ghafas-all-plain
- 922ms trojan/tls HK 185.14.47.138:443 ← ghafas-all-plain
- 824ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 810ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 419ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 649ms vless/ws-tls IE 99.80.253.204:443 ← ermaozi
- 773ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 538ms vless/ws-tls OTHER aws5-0a94.ir-learn.com:443 ← ghafas-all-plain
- 608ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← 4n0nymou3
- 2145ms vless/tls OTHER 194.77.69.247:443 ← pattn-verified
- 2366ms vless/ws-tls OTHER 172.67.156.147:443 ← matin-all
- 1606ms ss/ss JP 84.247.155.196:443 ← 4n0nymou3
- 761ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 763ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 920ms trojan/tls SG 86.38.247.109:2087 ← 4n0nymou3
- 1435ms vless/ws-tls OTHER 104.17.70.206:8443 ← pattn-verified
- 1386ms vless/ws-tls OTHER 172.66.40.229:2096 ← pattn-verified
- 798ms hysteria2/hy2 HK fre.guren1.me:8443 ← ghafas-all-plain
- 591ms vmess/tls JP 163.8.44.17:1270 ← 4n0nymou3
- 796ms vmess/tls JP 82.47.148.26:1270 ← matin-all
- 1029ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 557ms vmess/plain JP 172.111.146.64:80 ← matin-all
- 592ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 601ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 793ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 446ms ss/ss HK 202.50.253.9:2999 ← barabama
- 423ms ss/ss JP 47.91.18.202:5555 ← ghafas-all-plain
- 445ms ss/ss JP 8.209.198.176:5555 ← ghafas-all-plain
- 428ms ss/ss JP 8.216.9.190:5555 ← 4n0nymou3
- 426ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 815ms ss/ss JP 8.216.6.223:5555 ← ermaozi
- 468ms ss/ss JP 8.209.196.11:5555 ← ghafas-all-plain
- 1318ms hysteria2/hy2 HK 103.73.67.112:8402 ← passionsu-hk
- 889ms trojan/tls JP sclass-c2.catcat321.com:20003 ← pawdroid
- 1065ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 433ms vmess/plain JP 141.11.139.102:32515 ← 4n0nymou3
- 225ms ss/ss HK 185.122.130.9:19999 ← barabama
- 177ms ss/ss HK 151.242.20.9:19999 ← 4n0nymou3
- 6017ms vmess/ws-tls OTHER 188.114.96.3:8443 ← matin-all
