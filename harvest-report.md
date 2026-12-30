# 节点收割报告

- 时间：2026-12-30 21:19 UTC
- TCP 预筛存活：8134 个进池；sing-box 真测通过：1117/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 136, 1: 200, 2: 3409, 3: 4524}；TCP 存活分层：{0: 112, 1: 160, 2: 2800, 3: 3662}
- 未知地区 Reality：geo 前 2314 -> geo 后 73
- 真测候选分层：{0: 77, 1: 39, 2: 1306, 3: 578}；通过分层：{0: 59, 1: 29, 2: 812, 3: 217}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 77, 2: 39, 3: 16, 4: 1290, 5: 578}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 25, 1: 15, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 27, 1: 27, 2: 158, 3: 88}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 532 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 110，Google+AI 101（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 50, 'trojan': 9, 'vmess': 7, 'hysteria2': 4, 'ss': 10}
- 传输：{'reality': 40, 'tls': 12, 'ws-tls': 9, 'hy2': 4, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 36, 'HK': 8, 'TW': 9, 'SG': 11, 'KR': 3, 'MY': 1, 'OTHER': 7, 'IE': 2, 'KZ': 1, 'LV': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=1，未知 OTHER=7，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 7, ('vless', 'TW'): 5, ('vless', 'SG'): 9, ('vless', 'KR'): 2, ('trojan', 'SG'): 2, ('trojan', 'KR'): 1, ('trojan', 'MY'): 1, ('vless', 'OTHER'): 5, ('vless', 'IE'): 2, ('trojan', 'OTHER'): 2, ('vmess', 'KZ'): 1, ('hysteria2', 'HK'): 1, ('hysteria2', 'TW'): 2, ('vless', 'LV'): 1, ('trojan', 'BE'): 1, ('hysteria2', 'JP'): 1, ('trojan', 'JP'): 1, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 196 / median 510 / max 2593

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 295 | 295 |  |
| morpheusadam-best | 2206 | 800 |  |
| pattn-verified | 10275 | 800 |  |
| barry-far | 8338 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 125 |  |
| patterniha | 42 | 36 |  |
| tgparse-mixed | 7794 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 11924 | 800 |  |
| ermaozi | 442 | 291 |  |
| peasoft | 335 | 52 |  |
| node-sub-zixf | 1634 | 800 |  |
| free-nodes | 20 | 19 |  |
| passionsu-cn | 18 | 18 |  |
| passionsu-jp | 14 | 1 |  |
| passionsu-sg | 8 | 6 |  |
| alirewa-sub1 | 100 | 86 |  |
| iboxz-mix | 344 | 276 |  |
| shaoyouvip | 8 | 8 |  |
| wlget | 16 | 13 |  |
| mhdi-mix | 1744 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 239 | 0 |  |
| passionsu-hk | 2 | 2 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3954 | 800 |  |
| 4n0nymou3 | 2359 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 1 | 0 |  |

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

- 369ms vless/reality JP 38.207.136.179:443 ← morpheusadam-lite
- 372ms vless/reality JP 158.101.151.157:443 ← morpheusadam-lite
- 441ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 443ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 370ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 372ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 375ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 490ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 402ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 431ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 463ms vless/reality JP 96.62.214.20:443 ← barabama
- 541ms vless/reality HK 85.155.149.171:443 ← pattn-verified
- 496ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 579ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 1488ms vless/reality JP node2.565651.xyz:443 ← pattn-verified
- 1116ms vless/reality HK 8.210.92.38:443 ← ermaozi
- 2477ms vless/reality JP 129.225.216.246:2053 ← pattn-verified
- 196ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 388ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 395ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 432ms vless/reality JP 82.41.50.104:20057 ← barabama
- 697ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 519ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 800ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 806ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 527ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 541ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 562ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 570ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 622ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 629ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 543ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 651ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 560ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 571ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 572ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 580ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 510ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 661ms vless/reality SG 46.250.231.137:443 ← 4n0nymou3
- 501ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 565ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 576ms trojan/tls KR 43.200.1.210:443 ← ghafas-all-plain
- 599ms trojan/tls MY 47.250.84.25:443 ← morpheusadam-best
- 314ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← matin-all
- 868ms vless/ws-tls IE 34.255.236.200:443 ← iboxz-mix
- 753ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← ghafas-all-plain
- 805ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-best
- 1221ms vmess/ws-tls KZ 89.44.193.52:443 ← matin-all
- 1048ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← matin-all
- 737ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 574ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 505ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 696ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 464ms vless/tls TW 151.242.189.2:8443 ← tgparse-mixed
- 618ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 680ms vless/ws-tls LV 31.76.104.19:2083 ← free-nodes
- 476ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 610ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 1768ms vless/ws-tls OTHER news.zoom.us:2096 ← morpheusadam-best
- 435ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 408ms trojan/tls JP 178.157.60.192:8446 ← passionsu-jp
- 478ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 435ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 770ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 374ms vmess/plain JP 8.211.163.140:80 ← node-sub-zixf
- 384ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 457ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 398ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 258ms ss/ss JP 8.216.18.170:5555 ← ghafas-all-plain
- 268ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 266ms ss/ss JP 8.209.221.90:5555 ← node-sub-zixf
- 267ms ss/ss JP 8.216.17.189:5555 ← node-sub-zixf
- 249ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 251ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 254ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 258ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 263ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 263ms ss/ss JP 8.216.9.151:5555 ← openproxylist
- 379ms vless/plain JP 140.245.91.236:52923 ← node-sub-zixf
- 2593ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
