# 节点收割报告

- 时间：2026-12-24 01:25 UTC
- TCP 预筛存活：7811 个进池；sing-box 真测通过：1194/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 51, 1: 62, 2: 2279, 3: 5543}；TCP 存活分层：{0: 33, 1: 53, 2: 1775, 3: 4279}
- 未知地区 Reality：geo 前 1899 -> geo 后 70
- 真测候选分层：{0: 31, 1: 47, 2: 1331, 3: 591}；通过分层：{0: 24, 1: 44, 2: 949, 3: 177}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 31, 2: 47, 3: 18, 4: 1313, 5: 591}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 16, 1: 17, 2: 7, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 18, 1: 17, 2: 152, 3: 113}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 209 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 119，Google+AI 115（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 60, 'trojan': 10, 'vmess': 8, 'ss': 2}
- 传输：{'reality': 40, 'tls': 9, 'ws-tls': 24, 'ss': 2, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 5, 'KR': 4, 'SG': 17, 'IN': 2, 'AL': 2, 'EE': 2, 'NE': 1, 'TW': 1, 'OTHER': 19, 'CR': 1, 'IE': 1}（近大陆 HK/TW/JP/SG/KR/MO=52，亚洲其它=2，未知 OTHER=19，远地区=0）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 1, ('vless', 'KR'): 4, ('vless', 'SG'): 14, ('vless', 'IN'): 2, ('vless', 'AL'): 2, ('vless', 'EE'): 2, ('vless', 'NE'): 1, ('trojan', 'JP'): 2, ('trojan', 'HK'): 3, ('trojan', 'SG'): 3, ('vless', 'TW'): 1, ('vless', 'OTHER'): 17, ('trojan', 'CR'): 1, ('vless', 'IE'): 1, ('vmess', 'OTHER'): 1, ('ss', 'JP'): 2, ('trojan', 'OTHER'): 1, ('vmess', 'JP'): 6, ('vmess', 'HK'): 1}
- 延迟 ms：min 189 / median 728 / max 2827

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 289 | 289 |  |
| morpheusadam-best | 1988 | 800 |  |
| pattn-verified | 913 | 800 |  |
| barry-far | 8192 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 18 | 14 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 98 |  |
| patterniha | 45 | 27 |  |
| tgparse-mixed | 7621 | 800 |  |
| lemonnova-nodes | 5 | 4 |  |
| free18 | 4 | 3 |  |
| barabama | 614 | 555 |  |
| ermaozi | 357 | 186 |  |
| peasoft | 307 | 6 |  |
| node-sub-zixf | 1422 | 800 |  |
| free-nodes | 61 | 23 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 16 | 1 |  |
| passionsu-sg | 5 | 4 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 346 | 268 |  |
| shaoyouvip | 1 | 1 |  |
| wlget | 27 | 24 |  |
| mhdi-mix | 1671 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 4 | 2 |  |
| passionsu-tw | 3 | 1 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3975 | 800 |  |
| 4n0nymou3 | 2599 | 800 |  |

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

- 557ms vless/reality JP 88.216.193.204:443 ← morpheusadam-lite
- 581ms vless/reality JP 103.137.215.121:443 ← barry-far
- 529ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 556ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 793ms vless/reality JP 31.76.91.98:443 ← morpheusadam-lite
- 533ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 534ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 607ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 559ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 645ms vless/reality JP 31.76.91.98:443 ← tgparse-mixed
- 832ms vless/reality HK 82.24.145.119:443 ← morpheusadam-best
- 548ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 561ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 608ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 692ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 2827ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 728ms vless/reality KR 203.227.191.97:443 ← barry-far
- 735ms vless/reality KR 8.220.198.29:443 ← barry-far
- 753ms vless/reality KR 203.227.191.97:443 ← barry-far
- 848ms vless/reality SG 163.128.98.245:443 ← barry-far
- 849ms vless/reality SG 163.128.99.186:443 ← barry-far
- 881ms vless/reality SG 163.128.98.104:443 ← node-sub-zixf
- 724ms vless/reality KR 8.220.198.29:443 ← morpheusadam-best
- 892ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 888ms vless/reality SG 163.128.99.186:443 ← barry-far
- 905ms vless/reality SG 163.128.98.104:443 ← barry-far
- 907ms vless/reality SG 5.34.177.164:443 ← barry-far
- 852ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 861ms vless/reality SG 5.34.177.164:443 ← barry-far
- 864ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 1075ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 1296ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1358ms vless/reality SG sg.075661.xyz:47776 ← 4n0nymou3
- 943ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 947ms vless/reality IN in.smrtai.top:443 ← ghafas-all-plain
- 684ms vless/reality AL 144.31.129.48:443 ← morpheusadam-lite
- 591ms vless/reality EE 79.182.72.98:443 ← barry-far
- 629ms vless/reality EE 79.182.72.77:443 ← morpheusadam-lite
- 738ms vless/reality NE 196.196.148.85:443 ← barabama
- 830ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← morpheusadam-best
- 589ms trojan/tls JP 94.177.131.173:443 ← morpheusadam-lite
- 592ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 895ms trojan/tls HK 185.14.47.138:443 ← ghafas-all-plain
- 1052ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 802ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 1722ms vless/ws-tls TW 85.237.207.141:443 ← morpheusadam-best
- 819ms trojan/tls SG 43.156.36.253:443 ← tgparse-mixed
- 2351ms vless/ws-tls SG www.getlucky.com:443 ← ermaozi
- 486ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 439ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← alirewa-sub1
- 792ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← pattn-verified
- 513ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 619ms trojan/ws-tls CR 190.93.246.83:443 ← morpheusadam-lite
- 721ms vless/ws-tls IE 99.80.253.204:443 ← pattn-verified
- 295ms vless/ws-tls OTHER 15.175.80.35:443 ← matin-all
- 821ms vless/ws-tls OTHER s4.ir-learn.com:443 ← pattn-verified
- 496ms vless/ws-tls OTHER 16.58.235.2:443 ← matin-all
- 971ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← pattn-verified
- 831ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← pattn-verified
- 688ms vless/ws-tls OTHER 18.118.70.147:443 ← matin-all
- 717ms vless/ws-tls OTHER 98.89.14.169:443 ← matin-all
- 980ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 1433ms vmess/ws-tls OTHER 188.114.99.137:443 ← matin-all
- 894ms ss/ss JP 84.247.155.196:443 ← 4n0nymou3
- 189ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-lite
- 539ms vless/ws-tls OTHER 104.18.47.140:2096 ← morpheusadam-lite
- 637ms vless/ws-tls OTHER 104.21.3.133:2083 ← morpheusadam-lite
- 649ms trojan/ws-tls OTHER 172.64.146.66:8443 ← morpheusadam-lite
- 662ms vless/ws-tls OTHER 104.16.149.244:2087 ← morpheusadam-lite
- 681ms vless/ws-tls OTHER 104.26.4.57:2087 ← morpheusadam-lite
- 1586ms vless/ws-tls OTHER 104.17.70.206:8443 ← pattn-verified
- 708ms vmess/tls JP 163.8.44.17:1270 ← 4n0nymou3
- 639ms vmess/tls JP 163.8.44.8:1270 ← 4n0nymou3
- 547ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 565ms vmess/plain JP 161.33.20.255:8880 ← 4n0nymou3
- 573ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 745ms vmess/plain JP 172.111.146.64:80 ← matin-all
- 410ms ss/ss JP 8.216.17.189:5555 ← passionsu-cn
- 1189ms trojan/tls HK 152.175.12.244:55619 ← passionsu-hk
- 1060ms vmess/plain HK 156.245.232.239:35043 ← 4n0nymou3
