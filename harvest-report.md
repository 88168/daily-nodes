# 节点收割报告

- 时间：2026-12-29 06:59 UTC
- TCP 预筛存活：8043 个进池；sing-box 真测通过：1144/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 114, 1: 186, 2: 3230, 3: 4631}；TCP 存活分层：{0: 94, 1: 176, 2: 2679, 3: 3823}
- 未知地区 Reality：geo 前 2232 -> geo 后 73
- 真测候选分层：{0: 66, 1: 69, 2: 1286, 3: 579}；通过分层：{0: 48, 1: 62, 2: 800, 3: 234}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 66, 2: 69, 3: 16, 4: 1270, 5: 579}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 26, 1: 14, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 27, 1: 32, 2: 146, 3: 95}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 492 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 111，Google+AI 97（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 56, 'trojan': 7, 'vmess': 7, 'ss': 10}
- 传输：{'reality': 40, 'tls': 16, 'ws-tls': 9, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 32, 'HK': 11, 'KR': 7, 'TW': 5, 'SG': 10, 'OTHER': 12, 'IE': 1, 'KZ': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=65，亚洲其它=0，未知 OTHER=12，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 9, ('vless', 'KR'): 5, ('vless', 'TW'): 3, ('vless', 'SG'): 8, ('trojan', 'KR'): 2, ('trojan', 'SG'): 2, ('vless', 'OTHER'): 10, ('vless', 'IE'): 1, ('vless', 'KZ'): 1, ('vmess', 'OTHER'): 1, ('trojan', 'OTHER'): 1, ('trojan', 'BE'): 1, ('vmess', 'HK'): 2, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'JP'): 3, ('ss', 'JP'): 10}
- 延迟 ms：min 96 / median 555 / max 2966

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 270 | 270 |  |
| morpheusadam-best | 1429 | 800 |  |
| pattn-verified | 9084 | 800 |  |
| barry-far | 8567 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 13 | 12 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 105 |  |
| patterniha | 45 | 39 |  |
| tgparse-mixed | 8000 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7685 | 800 |  |
| ermaozi | 384 | 212 |  |
| peasoft | 392 | 123 |  |
| node-sub-zixf | 1638 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 11 | 1 |  |
| passionsu-sg | 9 | 7 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 334 | 267 |  |
| shaoyouvip | 28 | 26 |  |
| wlget | 49 | 48 |  |
| mhdi-mix | 1959 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 221 | 0 |  |
| passionsu-hk | 7 | 7 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3953 | 800 |  |
| 4n0nymou3 | 1524 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 5 | 4 |  |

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

- 441ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 483ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 426ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 416ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 418ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 426ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 430ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 446ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 591ms vless/reality HK 213.110.70.181:443 ← passionsu-hk
- 574ms vless/reality HK 213.110.70.181:443 ← pattn-verified
- 612ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 454ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 416ms vless/reality JP 83.168.124.21:443 ← barry-far
- 438ms vless/reality JP 23.175.24.62:443 ← barry-far
- 450ms vless/reality JP 83.168.124.21:443 ← barry-far
- 1033ms vless/reality HK 85.155.149.171:443 ← pattn-verified
- 902ms vless/reality JP 172.81.96.4:443 ← barry-far
- 2265ms vless/reality JP 103.115.18.42:443 ← 4n0nymou3
- 96ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 601ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 513ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 510ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 443ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 927ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 933ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 788ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 395ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 624ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 661ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 672ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 364ms vless/reality KR 82.41.188.246:443 ← barry-far
- 366ms vless/reality KR 82.41.188.158:443 ← barry-far
- 716ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 720ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 630ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 674ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 710ms vless/reality SG 38.127.216.82:443 ← pattn-verified
- 708ms vless/reality KR 89.19.49.175:443 ← barry-far
- 1395ms vless/reality SG 142.249.63.51:443 ← barry-far
- 506ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 621ms trojan/tls KR 43.200.1.210:443 ← passionsu-kr
- 659ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 665ms trojan/tls KR 3.38.185.207:443 ← matin-all
- 1004ms vless/tls SG of.interviewpig.xyz:443 ← ermaozi
- 348ms vless/ws-tls OTHER barbered-mattocks.video-streams.org:443 ← alirewa-sub1
- 631ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 751ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 287ms vless/ws-tls OTHER aws21-d83b.ir-learn.com:443 ← matin-all
- 797ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 506ms vless/ws-tls IE 63.33.112.153:443 ← ghafas-all-plain
- 733ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← matin-all
- 654ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1348ms vless/tls OTHER v5p.sabermusic.ir:443 ← mhdi-mix
- 1085ms vless/tls KZ 5.180.52.135:443 ← 4n0nymou3
- 2254ms vmess/ws-tls OTHER openai.com:443 ← matin-all
- 717ms trojan/tls SG 86.38.247.109:2087 ← ghafas-all-plain
- 450ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 707ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← alirewa-sub3
- 616ms trojan/tls BE 13.143.171.36:8443 ← iboxz-mix
- 670ms vless/tls OTHER sw3.abyssguard.online:8443 ← alirewa-sub3
- 268ms vmess/tls HK 157.254.25.17:1270 ← passionsu-hk
- 462ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 870ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 427ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 484ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 460ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 555ms vmess/plain HK 47.86.198.75:80 ← ermaozi
- 305ms ss/ss JP 8.209.236.2:5555 ← node-sub-zixf
- 307ms ss/ss JP 8.216.18.189:5555 ← ermaozi
- 282ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 282ms ss/ss JP 8.216.17.52:5555 ← openproxylist
- 286ms ss/ss JP 8.216.9.42:5555 ← openproxylist
- 287ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 291ms ss/ss JP 8.216.15.30:5555 ← openproxylist
- 297ms ss/ss JP 8.211.130.59:5555 ← openproxylist
- 303ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 316ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 697ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 426ms vless/plain JP 140.245.91.236:52923 ← passionsu-jp
- 2966ms vless/tls TW prem-n1.go-cdn.dev:34038 ← peasoft
