# 节点收割报告

- 时间：2026-12-30 14:19 UTC
- TCP 预筛存活：8067 个进池；sing-box 真测通过：1114/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 130, 1: 198, 2: 3202, 3: 4688}；TCP 存活分层：{0: 104, 1: 154, 2: 2603, 3: 3814}
- 未知地区 Reality：geo 前 2214 -> geo 后 72
- 真测候选分层：{0: 72, 1: 77, 2: 1273, 3: 578}；通过分层：{0: 53, 1: 68, 2: 786, 3: 207}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 72, 2: 77, 3: 16, 4: 1257, 5: 578}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 17, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 24, 1: 34, 2: 151, 3: 91}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 529 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 122 海外经节点测）：Google 107，Google+AI 98（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 53, 'trojan': 7, 'hysteria2': 3, 'vmess': 7, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 7, 'tls': 15, 'hy2': 3, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 34, 'HK': 9, 'TW': 9, 'SG': 9, 'KR': 6, 'IE': 2, 'OTHER': 7, 'KZ': 1, 'LV': 1, 'BE': 1, 'CZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=0，未知 OTHER=7，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 6, ('vless', 'TW'): 5, ('vless', 'SG'): 8, ('vless', 'KR'): 5, ('trojan', 'SG'): 1, ('trojan', 'KR'): 1, ('vless', 'IE'): 2, ('vless', 'OTHER'): 6, ('vless', 'KZ'): 1, ('hysteria2', 'HK'): 1, ('hysteria2', 'TW'): 2, ('vless', 'LV'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('vless', 'CZ'): 1, ('trojan', 'JP'): 1, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 10, ('trojan', 'HK'): 1}
- 延迟 ms：min 204 / median 487 / max 2740

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 1550 | 800 |  |
| pattn-verified | 10484 | 800 |  |
| barry-far | 8365 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 132 | 86 |  |
| patterniha | 42 | 36 |  |
| tgparse-mixed | 7794 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 11924 | 800 |  |
| ermaozi | 442 | 281 |  |
| peasoft | 355 | 58 |  |
| node-sub-zixf | 1634 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 9 | 9 |  |
| passionsu-jp | 21 | 3 |  |
| passionsu-sg | 7 | 5 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 342 | 280 |  |
| shaoyouvip | 5 | 5 |  |
| wlget | 1 | 1 |  |
| mhdi-mix | 1778 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 225 | 0 |  |
| passionsu-hk | 2 | 2 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3951 | 800 |  |
| 4n0nymou3 | 2402 | 800 |  |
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

- 324ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 336ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 379ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 329ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 324ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 328ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 330ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 331ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 336ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 361ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 365ms vless/reality JP node2.565651.xyz:443 ← pattn-verified
- 402ms vless/reality JP 96.62.214.20:443 ← barabama
- 705ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 373ms vless/reality JP node2.565651.xyz:443 ← barry-far
- 572ms vless/reality HK 8.210.92.38:443 ← ermaozi
- 917ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 204ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 359ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 343ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 357ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 424ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 771ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 799ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 507ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 525ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 536ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 544ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 564ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 487ms vless/reality KR 82.41.188.158:443 ← pattn-verified
- 490ms vless/reality KR 82.41.188.125:443 ← pattn-verified
- 525ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 529ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 535ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 540ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 466ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 455ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 549ms vless/reality SG 142.249.63.51:443 ← barry-far
- 655ms vless/reality SG 46.250.231.137:443 ← iboxz-mix
- 591ms vless/reality KR 89.19.49.175:443 ← 4n0nymou3
- 429ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 528ms vless/ws-tls JP joyfuller-altruists.quick-cdn.net:443 ← ermaozi
- 675ms trojan/tls SG 45.135.228.80:443 ← iboxz-mix
- 742ms trojan/tls KR 43.200.1.210:443 ← ghafas-all-plain
- 831ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 966ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 1535ms vless/ws-tls IE 34.255.236.200:443 ← ghafas-all-plain
- 1019ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 1756ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← ghafas-all-plain
- 1533ms vless/tls OTHER v5p.sabermusic.ir:443 ← mhdi-mix
- 763ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1345ms vless/tls KZ 5.180.52.135:443 ← 4n0nymou3
- 505ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 474ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 502ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 462ms vless/tls TW 151.242.189.2:8443 ← tgparse-mixed
- 822ms vless/ws-tls LV 31.76.104.19:2083 ← 4n0nymou3
- 619ms trojan/tls BE 13.143.171.36:8443 ← ghafas-all-plain
- 663ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 2141ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← ermaozi
- 1912ms vless/tls CZ 81.2.237.88:8443 ← ghafas-all-plain
- 371ms trojan/tls JP 178.157.60.192:8446 ← passionsu-jp
- 526ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 442ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 659ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 345ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 364ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 452ms vmess/plain HK 47.86.198.75:80 ← passionsu-hk
- 372ms vmess/plain JP 8.211.163.140:80 ← node-sub-zixf
- 383ms vmess/plain JP 172.111.146.64:80 ← matin-all
- 226ms ss/ss JP 8.216.6.223:5555 ← ermaozi
- 234ms ss/ss JP 8.216.18.167:5555 ← ermaozi
- 244ms ss/ss JP 8.216.17.189:5555 ← node-sub-zixf
- 227ms ss/ss JP 8.216.18.170:5555 ← ghafas-all-plain
- 230ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 229ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 230ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 233ms ss/ss JP 8.216.17.52:5555 ← openproxylist
- 234ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 237ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 2740ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
