# 节点收割报告

- 时间：2027-01-01 17:21 UTC
- TCP 预筛存活：7920 个进池；sing-box 真测通过：1117/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 171, 1: 185, 2: 2974, 3: 4736}；TCP 存活分层：{0: 135, 1: 158, 2: 2429, 3: 3888}
- 未知地区 Reality：geo 前 2047 -> geo 后 82
- 真测候选分层：{0: 99, 1: 48, 2: 1279, 3: 574}；通过分层：{0: 88, 1: 36, 2: 792, 3: 201}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 99, 2: 48, 3: 16, 4: 1263, 5: 574}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 36, 1: 4, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 52, 1: 32, 2: 141, 3: 75}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 573 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 125 海外经节点测）：Google 110，Google+AI 91（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 46, 'trojan': 4, 'vmess': 9, 'hysteria2': 11, 'ss': 10}
- 传输：{'reality': 40, 'tls': 8, 'ws-tls': 6, 'plain': 5, 'hy2': 11, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 41, 'HK': 16, 'TW': 8, 'SG': 4, 'OTHER': 7, 'BE': 1, 'KR': 2, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=71，亚洲其它=0，未知 OTHER=7，远地区=0）
- 协议×地区：{('vless', 'JP'): 24, ('vless', 'HK'): 12, ('vless', 'TW'): 4, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 5, ('vmess', 'JP'): 5, ('vmess', 'OTHER'): 1, ('hysteria2', 'HK'): 3, ('hysteria2', 'TW'): 2, ('hysteria2', 'SG'): 2, ('vmess', 'SG'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'JP'): 2, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 10, ('hysteria2', 'KR'): 2, ('vless', 'KZ'): 1}
- 延迟 ms：min 226 / median 486 / max 2994

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 977 | 681 |  |
| pattn-verified | 11926 | 800 |  |
| barry-far | 7252 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 8 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 103 |  |
| patterniha | 12 | 10 |  |
| tgparse-mixed | 6498 | 800 |  |
| lemonnova-nodes | 9 | 9 |  |
| free18 | 4 | 3 |  |
| barabama | 8852 | 800 |  |
| ermaozi | 412 | 268 |  |
| peasoft | 306 | 7 |  |
| node-sub-zixf | 1600 | 800 |  |
| free-nodes | 20 | 19 |  |
| passionsu-cn | 11 | 11 |  |
| passionsu-jp | 8 | 2 |  |
| passionsu-sg | 8 | 6 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 345 | 270 |  |
| shaoyouvip | 0 | 0 |  |
| wlget | 3 | 3 |  |
| mhdi-mix | 1677 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 1 | 1 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3957 | 800 |  |
| 4n0nymou3 | 2030 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 1 | 1 |  |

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

- 343ms vless/reality JP 158.101.151.157:443 ← morpheusadam-lite
- 351ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 363ms vless/reality JP 38.207.136.179:443 ← morpheusadam-lite
- 369ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 388ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 375ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 358ms vless/reality JP 116.206.93.33:443 ← morpheusadam-best
- 429ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 490ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 506ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 363ms vless/reality JP 129.203.128.199:443 ← pattn-verified
- 412ms vless/reality JP node2.565651.xyz:443 ← barabama
- 382ms vless/reality JP 69.8.130.157:443 ← pattn-verified
- 396ms vless/reality JP 45.192.207.238:443 ← pattn-verified
- 544ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 459ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 486ms vless/reality HK 39.109.101.59:443 ← pattn-verified
- 812ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 515ms vless/reality HK 103.38.83.82:443 ← pattn-verified
- 570ms vless/reality JP 38.174.216.225:443 ← pattn-verified
- 790ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 779ms vless/reality JP 35.213.73.162:443 ← lemonnova-nodes
- 789ms vless/reality JP 217.156.49.65:443 ← lemonnova-nodes
- 1415ms vless/reality JP 45.143.234.187:443 ← passionsu-jp
- 513ms vless/reality HK 209.9.201.184:443 ← tgparse-mixed
- 488ms vless/reality HK 16.106.48.199:2053 ← iboxz-mix
- 385ms vless/reality JP 129.225.216.246:2053 ← barabama
- 602ms vless/reality JP node1.565651.xyz:2053 ← barabama
- 1371ms vless/reality HK 8.217.1.203:8443 ← barry-far
- 887ms vless/reality JP 209.248.46.191:8443 ← node-sub-zixf
- 477ms vless/reality JP node2.565651.xyz:22 ← pattn-verified
- 285ms vless/reality HK 157.254.25.25:52014 ← barabama
- 357ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 357ms vless/reality JP 82.41.50.104:20057 ← barabama
- 804ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 817ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 445ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 512ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 512ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 425ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 730ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 757ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 239ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 1844ms vless/ws-tls OTHER leviko-se0632.shopingggg.ir:443 ← alirewa-sub1
- 799ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← ghafas-all-plain
- 1207ms vmess/ws-tls OTHER guanwang.awsno.com:443 ← matin-all
- 704ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 513ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 449ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 481ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 605ms hysteria2/hy2 SG c4f4c444-tmkao0-tnnrly-g43g.sg7.hyhuawei.com:443 ← ghafas-all-plain
- 1030ms vmess/ws-tls SG sg2.spread-dev.com:8443 ← passionsu-sg
- 583ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 1174ms vless/ws-tls OTHER 3h-kazakhstan1.09vpn.com:8443 ← alirewa-sub3
- 619ms trojan/tls OTHER be1.vpnjantit.com:8443 ← 4n0nymou3
- 366ms hysteria2/hy2 JP 129.225.181.46:8443 ← morpheusadam-best
- 478ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 405ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 718ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 376ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 390ms vmess/plain JP 172.111.146.64:80 ← matin-all
- 502ms vmess/plain HK 47.86.198.75:80 ← matin-all
- 364ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 226ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 235ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 244ms ss/ss JP 8.216.16.102:5555 ← openproxylist
- 244ms ss/ss JP 8.216.17.52:5555 ← openproxylist
- 250ms ss/ss JP 8.216.14.14:5555 ← openproxylist
- 261ms ss/ss JP 8.216.7.10:6666 ← openproxylist
- 263ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 269ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 271ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 291ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 696ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 494ms hysteria2/hy2 KR 151.245.106.49:8444 ← lemonnova-nodes
- 505ms hysteria2/hy2 HK 31.57.248.176:50160 ← morpheusadam-best
- 2282ms hysteria2/hy2 JP 156.231.116.252:10646 ← ghafas-all-plain
- 482ms hysteria2/hy2 KR 193.122.106.29:20000 ← morpheusadam-best
- 615ms hysteria2/hy2 SG 168.138.161.153:16435 ← ghafas-all-plain
- 2994ms vless/tls KZ 5.180.52.135:443 ← node-sub-zixf
