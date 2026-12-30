# 节点收割报告

- 时间：2026-12-30 06:14 UTC
- TCP 预筛存活：8171 个进池；sing-box 真测通过：1151/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 124, 1: 191, 2: 3211, 3: 4791}；TCP 存活分层：{0: 97, 1: 177, 2: 2618, 3: 3964}
- 未知地区 Reality：geo 前 2223 -> geo 后 74
- 真测候选分层：{0: 73, 1: 79, 2: 1269, 3: 579}；通过分层：{0: 53, 1: 71, 2: 808, 3: 219}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 73, 2: 79, 3: 14, 4: 1255, 5: 579}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 17, 3: 40}；QX 专用 300 个（含 reality+ws 3 个），分层 {0: 25, 1: 34, 2: 147, 3: 94}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 525 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 116，Google+AI 103（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 55, 'trojan': 7, 'ss': 10, 'hysteria2': 2, 'vmess': 6}
- 传输：{'reality': 40, 'tls': 14, 'ws-tls': 9, 'ss': 10, 'hy2': 2, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 35, 'HK': 7, 'KR': 8, 'SG': 10, 'TW': 7, 'IE': 2, 'OTHER': 7, 'KZ': 2, 'BE': 1, 'CZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=0，未知 OTHER=7，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 7, ('vless', 'KR'): 7, ('vless', 'SG'): 8, ('vless', 'TW'): 3, ('trojan', 'KR'): 1, ('trojan', 'SG'): 2, ('vless', 'IE'): 2, ('vless', 'OTHER'): 7, ('vless', 'KZ'): 2, ('ss', 'JP'): 10, ('hysteria2', 'TW'): 2, ('trojan', 'JP'): 2, ('trojan', 'BE'): 1, ('vless', 'CZ'): 1, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1}
- 延迟 ms：min 222 / median 491 / max 2123

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 294 | 294 |  |
| morpheusadam-best | 1615 | 800 |  |
| pattn-verified | 9549 | 800 |  |
| barry-far | 8522 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 8 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 134 |  |
| patterniha | 42 | 36 |  |
| tgparse-mixed | 7955 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 10933 | 800 |  |
| ermaozi | 418 | 259 |  |
| peasoft | 387 | 95 |  |
| node-sub-zixf | 1635 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 9 | 9 |  |
| passionsu-jp | 21 | 3 |  |
| passionsu-sg | 7 | 5 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 334 | 271 |  |
| shaoyouvip | 19 | 18 |  |
| wlget | 2 | 1 |  |
| mhdi-mix | 1879 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 216 | 0 |  |
| passionsu-hk | 2 | 2 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3956 | 800 |  |
| 4n0nymou3 | 2679 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 0 | 0 |  |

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

- 339ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 373ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 419ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 343ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 336ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 339ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 347ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 347ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 348ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 356ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 674ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 578ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 531ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 372ms vless/reality JP 129.225.216.246:2053 ← barry-far
- 1326ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 222ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 412ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 422ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 360ms vless/reality JP 129.225.187.42:20000 ← barry-far
- 349ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 357ms vless/reality JP 129.225.187.42:20000 ← tgparse-mixed
- 782ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 804ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 511ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 455ms vless/reality KR 82.41.188.158:443 ← pattn-verified
- 589ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 491ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 634ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 549ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 671ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 695ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 595ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 588ms vless/reality SG 142.249.63.51:443 ← barry-far
- 629ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 434ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 635ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 611ms vless/reality KR 82.41.188.171:443 ← pattn-verified
- 606ms vless/reality SG 5.34.177.164:443 ← barry-far
- 624ms vless/reality KR 89.19.49.175:443 ← 4n0nymou3
- 424ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 576ms trojan/tls KR 43.200.1.210:443 ← mhdi-mix
- 621ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 1513ms vless/ws-tls IE 34.255.236.200:443 ← iboxz-mix
- 811ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 1550ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 587ms vless/ws-tls IE 63.33.112.153:443 ← ghafas-all-plain
- 801ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← matin-all
- 1016ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← ghafas-all-plain
- 1168ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 1078ms vless/tls KZ 5.180.52.135:443 ← 4n0nymou3
- 241ms ss/ss JP 43.130.226.85:443 ← openproxylist
- 2123ms vless/tls OTHER 1565446e5c.xorvia.ir:443 ← alirewa-sub3
- 474ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 583ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 366ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 675ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 529ms vless/tls TW 151.242.189.2:8443 ← tgparse-mixed
- 588ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 1134ms vless/ws-tls KZ 38.107.234.57:8443 ← ghafas-all-plain
- 1405ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← alirewa-sub3
- 1117ms vless/tls CZ 81.2.237.88:8443 ← ghafas-all-plain
- 366ms trojan/tls JP 178.157.60.192:8446 ← passionsu-jp
- 471ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 418ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 734ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 360ms vmess/plain JP 168.138.43.75:80 ← node-sub-zixf
- 371ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 417ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 355ms vmess/plain JP 8.211.163.140:80 ← ermaozi
- 233ms ss/ss JP 8.211.174.60:5555 ← ermaozi
- 234ms ss/ss JP 8.216.18.170:5555 ← ghafas-all-plain
- 243ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 240ms ss/ss JP 8.209.253.213:5555 ← node-sub-zixf
- 235ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 236ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 237ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 239ms ss/ss JP 8.216.9.42:5555 ← openproxylist
- 240ms ss/ss JP 8.209.221.90:5555 ← openproxylist
- 618ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 403ms vless/plain JP 132.145.119.56:21467 ← ghafas-all-plain
