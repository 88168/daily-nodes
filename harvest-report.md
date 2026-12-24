# 节点收割报告

- 时间：2026-12-24 10:15 UTC
- TCP 预筛存活：7819 个进池；sing-box 真测通过：1175/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 58, 1: 68, 2: 2260, 3: 5557}；TCP 存活分层：{0: 40, 1: 59, 2: 1755, 3: 4287}
- 未知地区 Reality：geo 前 1875 -> geo 后 66
- 真测候选分层：{0: 38, 1: 49, 2: 1330, 3: 583}；通过分层：{0: 28, 1: 44, 2: 956, 3: 147}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 38, 2: 49, 3: 15, 4: 1315, 5: 583}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 17, 1: 17, 2: 6, 3: 40}；QX 专用 274 个（含 reality+ws 2 个），分层 {0: 19, 1: 17, 2: 139, 3: 99}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 228 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 117，Google+AI 109（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 53, 'trojan': 8, 'vmess': 8, 'hysteria2': 1, 'ss': 10}
- 传输：{'reality': 40, 'tls': 10, 'ws-tls': 14, 'hy2': 1, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 31, 'KR': 7, 'SG': 13, 'IN': 1, 'EE': 1, 'NE': 1, 'AL': 1, 'IL': 1, 'GR': 1, 'HK': 9, 'OTHER': 12, 'IE': 1, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=60，亚洲其它=1，未知 OTHER=12，远地区=0）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'KR'): 7, ('vless', 'SG'): 10, ('vless', 'IN'): 1, ('vless', 'EE'): 1, ('vless', 'NE'): 1, ('vless', 'AL'): 1, ('vless', 'IL'): 1, ('vless', 'GR'): 1, ('vless', 'HK'): 1, ('trojan', 'JP'): 3, ('trojan', 'HK'): 2, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 12, ('vless', 'IE'): 1, ('vmess', 'KZ'): 1, ('hysteria2', 'HK'): 1, ('vmess', 'JP'): 6, ('ss', 'HK'): 4, ('ss', 'JP'): 6, ('vmess', 'HK'): 1}
- 延迟 ms：min 189 / median 792 / max 8241

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 293 | 293 |  |
| morpheusadam-best | 1977 | 800 |  |
| pattn-verified | 981 | 800 |  |
| barry-far | 8271 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 112 |  |
| patterniha | 45 | 27 |  |
| tgparse-mixed | 7702 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 614 | 559 |  |
| ermaozi | 357 | 194 |  |
| peasoft | 341 | 53 |  |
| node-sub-zixf | 1406 | 800 |  |
| free-nodes | 61 | 23 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 13 | 1 |  |
| passionsu-sg | 5 | 3 |  |
| alirewa-sub1 | 100 | 86 |  |
| iboxz-mix | 348 | 276 |  |
| shaoyouvip | 1 | 1 |  |
| wlget | 27 | 25 |  |
| mhdi-mix | 1680 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 222 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 2 | 1 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3973 | 800 |  |
| 4n0nymou3 | 2082 | 800 |  |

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

- 667ms vless/reality JP 88.216.193.204:443 ← morpheusadam-lite
- 765ms vless/reality JP 31.76.91.98:443 ← morpheusadam-lite
- 678ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 680ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 667ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 811ms vless/reality JP 103.137.215.121:443 ← barry-far
- 665ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 749ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 710ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 730ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 771ms vless/reality JP 31.76.91.98:443 ← tgparse-mixed
- 698ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 660ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 787ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 871ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 3394ms vless/reality JP 23.175.24.62:443 ← 4n0nymou3
- 640ms vless/reality KR 4d4f0et.ee5.tidalnest.shop:443 ← morpheusadam-best
- 858ms vless/reality KR 8.220.198.29:443 ← morpheusadam-best
- 942ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1188ms vless/reality SG 163.128.98.104:443 ← node-sub-zixf
- 1087ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1185ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1171ms vless/reality SG 163.128.98.104:443 ← barry-far
- 895ms vless/reality KR d3c3bdt.de38.lindqvist.icu:443 ← morpheusadam-best
- 1682ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 952ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 1214ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 1001ms vless/reality SG 163.128.99.186:443 ← 4n0nymou3
- 2482ms vless/reality KR 55661dt.nl26.hopnode.icu:443 ← barry-far
- 2373ms vless/reality KR 55661dt.nl26.hopnode.icu:443 ← barry-far
- 1171ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1959ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1188ms vless/reality SG 103.106.229.177:21003 ← 4n0nymou3
- 1324ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 517ms vless/reality EE 79.182.72.77:443 ← morpheusadam-lite
- 623ms vless/reality NE 196.196.148.85:443 ← morpheusadam-best
- 841ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← morpheusadam-lite
- 652ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← morpheusadam-lite
- 565ms vless/reality GR 85.90.197.220:443 ← barry-far
- 8241ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 792ms trojan/tls JP 94.177.131.173:443 ← morpheusadam-lite
- 689ms trojan/tls JP logical-kodiak.otter826.click:443 ← ghafas-all-plain
- 1160ms trojan/tls HK 185.14.47.138:443 ← ghafas-all-plain
- 1145ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 1001ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 894ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 189ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← alirewa-sub1
- 230ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 531ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 670ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← pattn-verified
- 354ms vless/ws-tls OTHER aws25-1c33.ir-learn.com:443 ← pattn-verified
- 575ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 803ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 595ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← pattn-verified
- 627ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← pattn-verified
- 672ms vless/ws-tls OTHER aws21-d83b.ir-learn.com:443 ← pattn-verified
- 673ms vless/ws-tls IE 52.210.159.34:443 ← pattn-verified
- 1122ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← pattn-verified
- 1348ms vmess/ws-tls KZ 89.44.193.52:443 ← wlget
- 864ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 731ms vmess/tls JP 163.8.44.17:1270 ← matin-all
- 782ms vmess/tls JP 163.8.44.8:1270 ← 4n0nymou3
- 657ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 669ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 819ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 347ms ss/ss HK 202.50.253.9:2999 ← barabama
- 921ms ss/ss JP 8.216.14.14:5555 ← ermaozi
- 726ms ss/ss JP 47.74.40.243:5555 ← ghafas-all-plain
- 711ms ss/ss JP 8.216.8.185:5555 ← 4n0nymou3
- 712ms ss/ss JP 8.211.174.191:5555 ← 4n0nymou3
- 1741ms ss/ss JP 8.211.130.59:5555 ← ermaozi
- 1355ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 941ms trojan/tls JP sclass-c2.catcat321.com:20003 ← peasoft
- 1629ms trojan/tls SG 45.129.228.124:20003 ← ghafas-all-plain
- 233ms ss/ss HK 185.122.130.9:19999 ← barabama
- 1703ms vmess/plain HK 156.245.232.239:35043 ← 4n0nymou3
- 942ms vmess/plain JP 141.11.139.102:32515 ← 4n0nymou3
- 189ms ss/ss HK 151.242.20.9:19999 ← 4n0nymou3
- 362ms ss/ss HK 151.247.88.9:19999 ← 4n0nymou3
- 2606ms vless/ws-tls OTHER 104.17.70.206:8443 ← pattn-verified
