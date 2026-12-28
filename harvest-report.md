# 节点收割报告

- 时间：2026-12-28 22:23 UTC
- TCP 预筛存活：8091 个进池；sing-box 真测通过：1150/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 116, 1: 168, 2: 3156, 3: 4764}；TCP 存活分层：{0: 92, 1: 158, 2: 2572, 3: 4036}
- 未知地区 Reality：geo 前 2322 -> geo 后 77
- 真测候选分层：{0: 64, 1: 102, 2: 1255, 3: 579}；通过分层：{0: 46, 1: 95, 2: 793, 3: 216}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 64, 2: 102, 3: 27, 4: 1228, 5: 579}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 25, 1: 15, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 26, 1: 32, 2: 150, 3: 92}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 481 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 123 海外经节点测）：Google 114，Google+AI 98（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 56, 'trojan': 7, 'vmess': 8, 'hysteria2': 1, 'ss': 8}
- 传输：{'reality': 40, 'tls': 13, 'ws-tls': 13, 'hy2': 1, 'plain': 5, 'ss': 8}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 26, 'HK': 14, 'KR': 6, 'TW': 4, 'SG': 11, 'OTHER': 14, 'IE': 2, 'KZ': 2, 'CZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=61，亚洲其它=0，未知 OTHER=14，远地区=0）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'HK'): 12, ('vless', 'KR'): 4, ('vless', 'TW'): 2, ('vless', 'SG'): 9, ('trojan', 'KR'): 2, ('trojan', 'SG'): 2, ('vless', 'OTHER'): 11, ('vless', 'IE'): 2, ('trojan', 'OTHER'): 2, ('vmess', 'KZ'): 1, ('vmess', 'OTHER'): 1, ('vless', 'KZ'): 1, ('hysteria2', 'TW'): 1, ('trojan', 'JP'): 1, ('vless', 'CZ'): 1, ('vmess', 'HK'): 2, ('vmess', 'TW'): 1, ('vmess', 'JP'): 3, ('ss', 'JP'): 8}
- 延迟 ms：min 44 / median 617 / max 2953

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 269 | 269 |  |
| morpheusadam-best | 895 | 626 |  |
| pattn-verified | 8769 | 800 |  |
| barry-far | 8103 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 108 |  |
| patterniha | 45 | 44 |  |
| tgparse-mixed | 7531 | 800 |  |
| lemonnova-nodes | 6 | 6 |  |
| free18 | 4 | 3 |  |
| barabama | 7685 | 800 |  |
| ermaozi | 392 | 262 |  |
| peasoft | 330 | 67 |  |
| node-sub-zixf | 1617 | 800 |  |
| free-nodes | 61 | 38 |  |
| passionsu-cn | 37 | 35 |  |
| passionsu-jp | 11 | 1 |  |
| passionsu-sg | 9 | 9 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 341 | 275 |  |
| shaoyouvip | 14 | 13 |  |
| wlget | 9 | 9 |  |
| mhdi-mix | 2076 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 225 | 0 |  |
| passionsu-hk | 7 | 7 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3954 | 800 |  |
| 4n0nymou3 | 1482 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 55 | 52 |  |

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

- 480ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 483ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 497ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 479ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 470ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 470ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 472ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 480ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 613ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 878ms vless/reality HK 213.110.70.181:443 ← passionsu-hk
- 679ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 1145ms vless/reality JP 103.115.18.42:443 ← iboxz-mix
- 1157ms vless/reality HK 85.155.149.171:443 ← barabama
- 1122ms vless/reality HK 85.155.149.171:443 ← barry-far
- 813ms vless/reality HK 213.110.70.181:443 ← ghafas-all-plain
- 44ms vless/reality HK 157.254.25.25:52014 ← barabama
- 480ms vless/reality JP 82.41.50.104:20057 ← barabama
- 515ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 518ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 641ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 485ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 973ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 944ms vless/reality HK 103.238.227.211:21003 ← pattn-verified
- 2006ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 313ms vless/reality KR 82.41.188.246:443 ← lemonnova-nodes
- 312ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 638ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 687ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 688ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 703ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 708ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 683ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 704ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 758ms vless/reality KR 89.19.49.175:443 ← barry-far
- 680ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 738ms vless/reality SG 140.245.113.33:443 ← node-sub-zixf
- 1609ms vless/reality KR 203.227.191.97:443 ← barry-far
- 2953ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 589ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 990ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 741ms trojan/tls KR 43.200.1.210:443 ← alirewa-sub1
- 587ms trojan/tls KR 3.38.185.207:443 ← node-sub-zixf
- 811ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 412ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 321ms vless/ws-tls OTHER adheres-scruple.quick-cdn.net:443 ← alirewa-sub1
- 485ms vless/ws-tls OTHER joyfuller-altruists.quick-cdn.net:443 ← ghafas-all-plain
- 775ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 824ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 412ms vless/ws-tls IE 63.33.112.153:443 ← ghafas-all-plain
- 588ms vless/ws-tls IE 34.255.236.200:443 ← matin-all
- 745ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← matin-all
- 786ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 1233ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← ghafas-all-plain
- 1089ms vmess/ws-tls KZ 89.44.193.52:443 ← 4n0nymou3
- 1116ms vmess/ws-tls OTHER guanwang.awsno.com:443 ← ghafas-all-plain
- 653ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 746ms vless/tls OTHER 85d7c15fb5b2.xorvia.ir:443 ← matin-all
- 1147ms vless/tls KZ 5.180.52.135:443 ← 4n0nymou3
- 617ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 474ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 753ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 408ms trojan/tls OTHER be1.vpnjantit.com:8443 ← iboxz-mix
- 576ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← ermaozi
- 1677ms vless/ws-tls OTHER news.zoom.us:2096 ← matin-all
- 739ms vless/tls CZ 81.2.237.88:8443 ← ghafas-all-plain
- 246ms vmess/tls HK 157.254.25.17:1270 ← passionsu-hk
- 534ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 500ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 505ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 519ms vmess/plain JP 126.25.69.241:2082 ← ghafas-all-plain
- 626ms vmess/plain HK 47.86.198.75:80 ← wlget
- 317ms ss/ss JP 8.216.9.42:5555 ← ermaozi
- 318ms ss/ss JP 8.216.15.30:5555 ← ermaozi
- 319ms ss/ss JP 8.216.17.52:5555 ← ermaozi
- 326ms ss/ss JP 8.216.16.102:5555 ← ermaozi
- 334ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 343ms ss/ss JP 8.216.6.19:5555 ← ermaozi
- 351ms ss/ss JP 8.216.14.14:5555 ← ermaozi
- 315ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 470ms vless/plain JP 140.245.91.236:52923 ← passionsu-jp
