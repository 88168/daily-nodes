# 节点收割报告

- 时间：2026-12-27 19:43 UTC
- TCP 预筛存活：8138 个进池；sing-box 真测通过：1203/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 143, 1: 153, 2: 3394, 3: 4656}；TCP 存活分层：{0: 102, 1: 143, 2: 2825, 3: 3878}
- 未知地区 Reality：geo 前 2233 -> geo 后 92
- 真测候选分层：{0: 58, 1: 97, 2: 1265, 3: 580}；通过分层：{0: 43, 1: 83, 2: 812, 3: 265}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 97, 3: 28, 4: 1237, 5: 580}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 19, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 23, 1: 29, 2: 149, 3: 99}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 416 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 122 海外经节点测）：Google 114，Google+AI 106（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 57, 'trojan': 6, 'vmess': 9, 'hysteria2': 1, 'ss': 7}
- 传输：{'reality': 40, 'ws-tls': 17, 'tls': 10, 'hy2': 1, 'plain': 5, 'ss': 7}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 29, 'HK': 7, 'SG': 17, 'KR': 4, 'TW': 5, 'OTHER': 14, 'IE': 3, 'CR': 1}（近大陆 HK/TW/JP/SG/KR/MO=62，亚洲其它=0，未知 OTHER=14，远地区=0）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'HK'): 6, ('vless', 'SG'): 14, ('vless', 'KR'): 3, ('vless', 'TW'): 2, ('trojan', 'KR'): 1, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 13, ('vless', 'IE'): 3, ('vmess', 'CR'): 1, ('vmess', 'OTHER'): 1, ('hysteria2', 'TW'): 1, ('trojan', 'JP'): 1, ('vmess', 'HK'): 1, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'JP'): 5, ('ss', 'JP'): 7}
- 延迟 ms：min 259 / median 566 / max 1816

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 270 | 270 |  |
| morpheusadam-best | 1388 | 800 |  |
| pattn-verified | 7497 | 800 |  |
| barry-far | 8127 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 20 | 16 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 54 | 40 |  |
| patterniha | 33 | 30 |  |
| tgparse-mixed | 7609 | 800 |  |
| lemonnova-nodes | 7 | 5 |  |
| free18 | 4 | 3 |  |
| barabama | 6537 | 800 |  |
| ermaozi | 419 | 300 |  |
| peasoft | 386 | 125 |  |
| node-sub-zixf | 1575 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 10 | 0 |  |
| passionsu-sg | 13 | 13 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 338 | 272 |  |
| shaoyouvip | 33 | 30 |  |
| wlget | 5 | 5 |  |
| mhdi-mix | 1823 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 216 | 0 |  |
| passionsu-hk | 5 | 4 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3948 | 800 |  |
| 4n0nymou3 | 799 | 704 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 52 | 43 |  |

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

- 374ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 371ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 378ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 379ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 371ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 371ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 375ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 377ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 549ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 631ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 665ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 443ms vless/reality JP 96.62.214.20:443 ← barry-far
- 451ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 509ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 482ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 411ms vless/reality JP 82.41.50.104:20057 ← barabama
- 806ms vless/reality HK 103.238.227.211:21003 ← pawdroid
- 808ms vless/reality HK 103.238.227.211:21002 ← passionsu-hk
- 810ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 665ms vless/reality JP 140.238.55.215:46935 ← 4n0nymou3
- 1816ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 592ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 590ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 566ms vless/reality SG 163.128.98.104:443 ← morpheusadam-best
- 569ms vless/reality SG 163.128.98.245:443 ← morpheusadam-best
- 561ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 563ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 775ms vless/reality SG 38.127.216.82:443 ← pattn-verified
- 616ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 620ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 662ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 629ms vless/reality KR 89.19.49.175:443 ← barry-far
- 577ms vless/reality SG 142.249.63.51:443 ← node-sub-zixf
- 731ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 1550ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 832ms vless/reality SG 5.34.177.164:443 ← barry-far
- 540ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 874ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 1142ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 877ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 977ms vless/ws-tls JP x.jimobenpao.com:443 ← passionsu-kr
- 538ms trojan/tls KR 43.200.1.210:443 ← alirewa-sub1
- 579ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 566ms trojan/tls SG 43.156.36.253:443 ← morpheusadam-best
- 323ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 336ms vless/ws-tls OTHER barbered-mattocks.video-streams.org:443 ← alirewa-sub1
- 577ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 712ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 694ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 409ms vless/ws-tls OTHER joyfuller-altruists.quick-cdn.net:443 ← matin-all
- 413ms vmess/ws-tls CR 190.93.245.170:443 ← matin-all
- 750ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 582ms vless/ws-tls IE 34.255.236.200:443 ← matin-all
- 809ms vless/ws-tls OTHER aws17-c3e7.ir-learn.com:443 ← matin-all
- 1735ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← alirewa-sub1
- 864ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← matin-all
- 892ms vmess/ws-tls OTHER openai.com:443 ← matin-all
- 988ms vless/ws-tls OTHER xx.jimobenpao.com:443 ← matin-all
- 1656ms vless/ws-tls IE 40.180.36.153:443 ← ghafas-all-plain
- 1337ms vless/tls OTHER 85d7c15fb5b2.xorvia.ir:443 ← matin-all
- 495ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 397ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 778ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 544ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← iboxz-mix
- 1329ms vless/ws-tls OTHER news.zoom.us:2096 ← matin-all
- 309ms vmess/tls HK 157.254.25.8:1270 ← passionsu-hk
- 492ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 913ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 380ms vmess/plain JP 168.110.63.247:8081 ← node-sub-zixf
- 389ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 422ms vmess/plain JP 126.25.69.241:2082 ← matin-all
- 395ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 434ms vmess/plain JP 172.111.146.64:80 ← 4n0nymou3
- 259ms ss/ss JP 8.216.15.30:5555 ← ermaozi
- 271ms ss/ss JP 8.209.245.25:5555 ← ermaozi
- 284ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 286ms ss/ss JP 8.216.18.167:5555 ← ermaozi
- 287ms ss/ss JP 8.216.6.19:5555 ← ermaozi
- 290ms ss/ss JP 8.216.17.189:5555 ← ermaozi
- 316ms ss/ss JP 8.216.18.189:5555 ← ermaozi
