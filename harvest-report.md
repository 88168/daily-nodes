# 节点收割报告

- 时间：2027-01-01 23:33 UTC
- TCP 预筛存活：8106 个进池；sing-box 真测通过：1146/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 183, 1: 181, 2: 2921, 3: 4961}；TCP 存活分层：{0: 149, 1: 154, 2: 2393, 3: 4004}
- 未知地区 Reality：geo 前 1982 -> geo 后 65
- 真测候选分层：{0: 103, 1: 44, 2: 1277, 3: 576}；通过分层：{0: 83, 1: 36, 2: 846, 3: 181}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 103, 2: 44, 3: 11, 4: 1266, 5: 576}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 36, 1: 4, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 46, 1: 32, 2: 142, 3: 80}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 579 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 125 海外经节点测）：Google 118，Google+AI 99（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 51, 'trojan': 4, 'vmess': 10, 'hysteria2': 5, 'ss': 10}
- 传输：{'reality': 40, 'tls': 9, 'ws-tls': 11, 'plain': 5, 'hy2': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 40, 'HK': 16, 'TW': 6, 'SG': 3, 'OTHER': 11, 'KZ': 2, 'KR': 2}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=0，未知 OTHER=11，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 14, ('vless', 'TW'): 4, ('trojan', 'SG'): 2, ('vless', 'OTHER'): 9, ('vmess', 'JP'): 5, ('vmess', 'OTHER'): 2, ('vless', 'KZ'): 2, ('hysteria2', 'HK'): 1, ('hysteria2', 'JP'): 2, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 10, ('hysteria2', 'KR'): 2, ('trojan', 'JP'): 1, ('vmess', 'SG'): 1}
- 延迟 ms：min 212 / median 514 / max 2682

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 295 | 295 |  |
| morpheusadam-best | 1199 | 800 |  |
| pattn-verified | 12052 | 800 |  |
| barry-far | 7073 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 12 | 9 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 111 |  |
| patterniha | 21 | 20 |  |
| tgparse-mixed | 6498 | 800 |  |
| lemonnova-nodes | 5 | 5 |  |
| free18 | 4 | 3 |  |
| barabama | 8852 | 800 |  |
| ermaozi | 412 | 282 |  |
| peasoft | 328 | 29 |  |
| node-sub-zixf | 1563 | 800 |  |
| free-nodes | 20 | 16 |  |
| passionsu-cn | 11 | 11 |  |
| passionsu-jp | 8 | 2 |  |
| passionsu-sg | 8 | 6 |  |
| alirewa-sub1 | 100 | 84 |  |
| iboxz-mix | 343 | 274 |  |
| shaoyouvip | 26 | 24 |  |
| wlget | 18 | 17 |  |
| mhdi-mix | 1543 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 96 |  |
| iboxz-vless | 223 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 1 | 1 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3960 | 800 |  |
| 4n0nymou3 | 1706 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 7 | 5 |  |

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

- 375ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 381ms vless/reality JP 158.101.151.157:443 ← morpheusadam-lite
- 394ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 396ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 438ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 380ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 371ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 374ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 382ms vless/reality JP 45.192.207.238:443 ← pattn-verified
- 534ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 376ms vless/reality JP 129.203.128.199:443 ← pattn-verified
- 492ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 441ms vless/reality JP node2.565651.xyz:443 ← barabama
- 405ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 508ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 510ms vless/reality HK 209.9.201.184:443 ← pattn-verified
- 551ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 512ms vless/reality HK 39.109.101.59:443 ← pattn-verified
- 530ms vless/reality HK 82.24.145.26:443 ← pattn-verified
- 724ms vless/reality JP 38.174.216.225:443 ← pattn-verified
- 768ms vless/reality HK 82.24.145.119:443 ← shaoyouvip
- 774ms vless/reality HK 103.38.83.82:443 ← pattn-verified
- 1174ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 1430ms vless/reality JP 161.33.147.111:443 ← pattn-verified
- 397ms vless/reality JP 209.248.46.191:8443 ← node-sub-zixf
- 464ms vless/reality JP node1.565651.xyz:2053 ← barabama
- 527ms vless/reality HK 39.109.101.59:8443 ← pattn-verified
- 387ms vless/reality JP 35.213.73.162:8443 ← 4n0nymou3
- 504ms vless/reality HK 16.106.48.199:2053 ← 4n0nymou3
- 798ms vless/reality JP 129.225.216.246:2053 ← barabama
- 1865ms vless/reality HK 8.217.1.203:8443 ← barry-far
- 212ms vless/reality HK 157.254.25.25:52014 ← barabama
- 748ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 816ms vless/reality HK 103.238.227.211:21001 ← morpheusadam-best
- 880ms vless/reality HK 103.238.227.211:21002 ← morpheusadam-best
- 2682ms vless/reality JP 69.8.130.157:443 ← pattn-verified
- 508ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 514ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 708ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 526ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 585ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 842ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 536ms vless/ws-tls OTHER aws27-a0b2.ir-learn.com:443 ← morpheusadam-best
- 251ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 725ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← morpheusadam-best
- 683ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← 4n0nymou3
- 1076ms vmess/ws-tls OTHER guanwang.awsno.com:443 ← matin-all
- 851ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← tgparse-mixed
- 703ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1180ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← tgparse-mixed
- 929ms vless/tls KZ 5.180.52.135:443 ← node-sub-zixf
- 2040ms vmess/ws-tls OTHER cf.0sm.com:443 ← matin-all
- 553ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 751ms trojan/tls SG 86.38.247.109:2087 ← 4n0nymou3
- 1631ms vless/ws-tls OTHER 3h-kazakhstan1.09vpn.com:8443 ← alirewa-sub3
- 1624ms vless/ws-tls KZ 38.107.234.57:8443 ← matin-all
- 2079ms vless/tls OTHER sw3.abyssguard.online:8443 ← matin-all
- 394ms hysteria2/hy2 JP 129.225.181.46:8443 ← ghafas-all-plain
- 676ms vmess/tls JP 82.47.148.17:1270 ← barabama
- 487ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 807ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 399ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 398ms vmess/plain JP 172.111.146.64:80 ← ghafas-all-plain
- 401ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 503ms vmess/plain HK 47.86.198.75:80 ← matin-all
- 257ms ss/ss JP 8.211.174.60:5555 ← ermaozi
- 268ms ss/ss JP 8.216.16.102:5555 ← ermaozi
- 262ms ss/ss JP 8.209.249.190:5555 ← ermaozi
- 263ms ss/ss JP 8.216.7.10:6666 ← openproxylist
- 272ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 283ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 284ms ss/ss JP 8.216.17.52:5555 ← openproxylist
- 263ms ss/ss JP 8.216.10.204:5555 ← iboxz-mix
- 251ms ss/ss JP 8.216.9.151:5555 ← openproxylist
- 418ms ss/ss JP jp.sth-outline.giize.com:1081 ← ghafas-all-plain
- 526ms hysteria2/hy2 KR 151.245.106.49:8444 ← lemonnova-nodes
- 398ms hysteria2/hy2 JP 156.231.116.252:10646 ← ghafas-all-plain
- 517ms hysteria2/hy2 KR 193.122.106.29:20000 ← morpheusadam-best
- 2589ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 2541ms vmess/ws-tls SG sg2.spread-dev.com:8443 ← ermaozi
