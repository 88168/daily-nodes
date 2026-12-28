# 节点收割报告

- 时间：2026-12-28 01:02 UTC
- TCP 预筛存活：8329 个进池；sing-box 真测通过：1203/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 81, 1: 73, 2: 3266, 3: 5031}；TCP 存活分层：{0: 72, 1: 65, 2: 2673, 3: 4035}
- 未知地区 Reality：geo 前 2243 -> geo 后 2243
- 真测候选分层：{0: 51, 1: 8, 2: 1359, 3: 582}；通过分层：{0: 42, 1: 5, 2: 954, 3: 202}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 51, 1: 1355, 2: 8, 3: 4, 5: 582}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 4, 2: 16, 3: 40}；QX 专用 300 个（含 reality+ws 3 个），分层 {0: 23, 1: 4, 2: 188, 3: 85}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 454 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 127 海外经节点测）：Google 119，Google+AI 104（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 55, 'trojan': 10, 'vmess': 7, 'ss': 8}
- 传输：{'reality': 40, 'ws-tls': 18, 'tls': 9, 'plain': 5, 'ss': 8}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 28, 'HK': 11, 'TW': 4, 'SG': 11, 'IN': 2, 'OTHER': 22, 'KR': 2}（近大陆 HK/TW/JP/SG/KR/MO=56，亚洲其它=2，未知 OTHER=22，远地区=0）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 9, ('vless', 'TW'): 1, ('vless', 'SG'): 7, ('vless', 'IN'): 2, ('vless', 'OTHER'): 21, ('trojan', 'HK'): 1, ('trojan', 'KR'): 2, ('trojan', 'SG'): 4, ('trojan', 'OTHER'): 1, ('trojan', 'JP'): 1, ('vmess', 'TW'): 2, ('trojan', 'TW'): 1, ('vmess', 'JP'): 4, ('ss', 'JP'): 8, ('vmess', 'HK'): 1}
- 延迟 ms：min 30 / median 478 / max 2303

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 270 | 270 |  |
| morpheusadam-best | 1668 | 800 |  |
| pattn-verified | 8431 | 800 |  |
| barry-far | 8162 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 20 | 19 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 134 |  |
| patterniha | 33 | 29 |  |
| tgparse-mixed | 7577 | 800 |  |
| lemonnova-nodes | 6 | 4 |  |
| free18 | 4 | 3 |  |
| barabama | 6537 | 800 |  |
| ermaozi | 436 | 293 |  |
| peasoft | 392 | 78 |  |
| node-sub-zixf | 1488 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 10 | 0 |  |
| passionsu-sg | 12 | 12 |  |
| alirewa-sub1 | 100 | 89 |  |
| iboxz-mix | 337 | 268 |  |
| shaoyouvip | 51 | 47 |  |
| wlget | 36 | 31 |  |
| mhdi-mix | 1802 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 4 | 3 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3950 | 800 |  |
| 4n0nymou3 | 1041 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 45 | 38 |  |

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

- 460ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 443ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 469ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 506ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 437ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 441ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 468ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 482ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 646ms vless/reality HK 163.128.99.186:443 ← pattn-verified
- 654ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 635ms vless/reality JP jp10.mtf.llc:443 ← barry-far
- 1054ms vless/reality HK 85.155.149.171:443 ← ghafas-all-plain
- 2303ms vless/reality JP 176.12.79.55:443 ← barabama
- 82ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 584ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 427ms vless/reality JP 82.41.50.104:20057 ← barabama
- 587ms vless/reality HK 187.54.52.254:15670 ← ghafas-all-plain
- 956ms vless/reality HK 103.238.227.211:21002 ← passionsu-hk
- 935ms vless/reality HK 103.238.227.211:21002 ← node-sub-zixf
- 1058ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← pattn-verified
- 596ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 936ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 1149ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 1095ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 705ms vless/reality IN 217.217.250.170:443 ← pattn-verified
- 613ms vless/reality IN 103.227.210.196:443 ← ermaozi
- 147ms vless/reality OTHER 23.238.110.6:443 ← morpheusadam-lite
- 57ms vless/reality OTHER 207.244.243.12:443 ← pattn-verified
- 61ms vless/reality OTHER 5.161.16.83:443 ← pattn-verified
- 95ms vless/reality OTHER 47.253.226.114:443 ← barry-far
- 62ms vless/reality OTHER 154.40.137.87:443 ← node-sub-zixf
- 63ms vless/reality OTHER 121.127.34.133:443 ← barry-far
- 96ms vless/reality OTHER 185.95.231.156:443 ← node-sub-zixf
- 237ms vless/reality OTHER 38.145.220.193:443 ← morpheusadam-best
- 107ms vless/reality OTHER 140.174.186.5:443 ← node-sub-zixf
- 209ms vless/reality OTHER 195.123.240.202:443 ← barry-far
- 218ms vless/reality OTHER 98.142.251.115:443 ← barry-far
- 183ms vless/reality OTHER 140.174.60.5:443 ← morpheusadam-best
- 30ms vless/reality OTHER 195.211.98.43:443 ← barry-far
- 270ms vless/reality OTHER 45.144.112.55:443 ← barry-far
- 666ms vless/ws-tls JP 104.18.40.199:443 ← barry-far
- 474ms vless/ws-tls JP 188.114.99.0:443 ← patterniha
- 1824ms trojan/ws-tls HK hk3.wuotanz.xyz:443 ← morpheusadam-best
- 646ms trojan/tls KR 43.200.1.210:443 ← passionsu-kr
- 569ms trojan/tls KR 3.38.185.207:443 ← ermaozi
- 779ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 848ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 385ms vless/ws-tls OTHER barbered-mattocks.video-streams.org:443 ← alirewa-sub1
- 564ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 265ms vless/ws-tls OTHER 104.16.251.179:443 ← morpheusadam-best
- 389ms vless/ws-tls OTHER joyfuller-altruists.quick-cdn.net:443 ← matin-all
- 746ms vless/ws-tls OTHER 147.90.14.132:443 ← free18
- 743ms trojan/ws-tls OTHER 104.21.13.111:443 ← morpheusadam-best
- 1176ms vless/ws-tls OTHER 188.114.97.6:443 ← node-sub-zixf
- 1113ms vless/ws-tls OTHER 104.21.33.59:443 ← node-sub-zixf
- 228ms vless/ws-tls JP 104.16.218.131:2083 ← barabama
- 1495ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 159ms trojan/ws-tls SG www.wto.org:8443 ← ermaozi
- 86ms vless/ws-tls SG 172.64.150.13:8443 ← shaoyouvip
- 127ms vless/ws-tls SG 188.164.248.123:8443 ← shaoyouvip
- 1336ms vless/ws-tls SG news.zoom.us:2096 ← passionsu-sg
- 1039ms vless/ws-tls SG cf.090227.xyz:8443 ← shaoyouvip
- 749ms trojan/tls SG 86.38.247.109:2087 ← 4n0nymou3
- 496ms vmess/tls TW 136.176.200.8:1270 ← matin-all
- 478ms vmess/tls TW 136.176.200.17:1270 ← matin-all
- 901ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 481ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 485ms vmess/plain JP 126.25.69.241:2082 ← matin-all
- 455ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 460ms vmess/plain JP 172.111.146.64:80 ← ghafas-all-plain
- 295ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 298ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 306ms ss/ss JP 8.216.16.102:5555 ← ghafas-all-plain
- 296ms ss/ss JP 8.216.17.189:5555 ← openproxylist
- 300ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 306ms ss/ss JP 8.216.15.30:5555 ← openproxylist
- 340ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 303ms ss/ss JP 8.209.253.213:5555 ← openproxylist
- 632ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 604ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
