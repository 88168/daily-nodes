# 节点收割报告

- 时间：2026-12-28 11:20 UTC
- TCP 预筛存活：8274 个进池；sing-box 真测通过：1116/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 117, 1: 164, 2: 3158, 3: 5025}；TCP 存活分层：{0: 91, 1: 154, 2: 2594, 3: 4057}
- 未知地区 Reality：geo 前 2257 -> geo 后 81
- 真测候选分层：{0: 63, 1: 100, 2: 1257, 3: 580}；通过分层：{0: 48, 1: 88, 2: 798, 3: 182}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 63, 2: 100, 3: 15, 4: 1242, 5: 580}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 26, 1: 14, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 27, 1: 28, 2: 163, 3: 82}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 472 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 123 海外经节点测）：Google 114，Google+AI 94（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 54, 'trojan': 4, 'hysteria2': 7, 'vmess': 5, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 11, 'tls': 7, 'hy2': 7, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 34, 'HK': 14, 'SG': 11, 'KR': 6, 'TW': 5, 'OTHER': 9, 'IE': 1}（近大陆 HK/TW/JP/SG/KR/MO=70，亚洲其它=0，未知 OTHER=9，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 11, ('vless', 'SG'): 9, ('vless', 'KR'): 4, ('vless', 'TW'): 2, ('trojan', 'KR'): 2, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 9, ('vless', 'IE'): 1, ('hysteria2', 'HK'): 2, ('hysteria2', 'SG'): 1, ('hysteria2', 'TW'): 1, ('hysteria2', 'JP'): 3, ('vmess', 'HK'): 1, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'JP'): 3, ('ss', 'JP'): 10}
- 延迟 ms：min 186 / median 548 / max 1751

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 269 | 269 |  |
| morpheusadam-best | 1692 | 800 |  |
| pattn-verified | 8769 | 800 |  |
| barry-far | 8131 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 136 |  |
| patterniha | 33 | 29 |  |
| tgparse-mixed | 7531 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6537 | 800 |  |
| ermaozi | 436 | 306 |  |
| peasoft | 340 | 116 |  |
| node-sub-zixf | 1617 | 800 |  |
| free-nodes | 61 | 38 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 20 | 4 |  |
| passionsu-sg | 19 | 18 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 337 | 269 |  |
| shaoyouvip | 27 | 27 |  |
| wlget | 9 | 9 |  |
| mhdi-mix | 2088 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 3 | 3 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 4 | 4 |  |
| matin-all | 3949 | 800 |  |
| 4n0nymou3 | 923 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 55 | 47 |  |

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

- 392ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 394ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 407ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 408ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 394ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 394ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 405ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 408ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 414ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 629ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 617ms vless/reality HK 213.110.70.181:443 ← passionsu-hk
- 560ms vless/reality HK 181.215.18.22:443 ← barry-far
- 417ms vless/reality JP 23.175.24.62:443 ← barry-far
- 398ms vless/reality JP 83.168.124.21:443 ← tgparse-mixed
- 578ms vless/reality HK 85.155.149.171:443 ← ghafas-all-plain
- 1467ms vless/reality JP node2.565651.xyz:443 ← passionsu-jp
- 1056ms vless/reality HK 85.155.149.171:443 ← barry-far
- 520ms vless/reality JP node2.565651.xyz:22 ← passionsu-jp
- 186ms vless/reality HK 157.254.25.25:52014 ← node-sub-zixf
- 408ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 449ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 435ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 619ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 850ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 878ms vless/reality HK 103.238.227.211:21003 ← pattn-verified
- 1751ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 597ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 724ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 625ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 670ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 586ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 704ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 664ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 429ms vless/reality KR 82.41.188.125:443 ← barry-far
- 716ms vless/reality SG 163.128.98.104:443 ← morpheusadam-best
- 682ms vless/reality KR 89.19.49.175:443 ← barry-far
- 668ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 1474ms vless/reality KR 203.227.191.97:443 ← barry-far
- 502ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 890ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 682ms vless/ws-tls JP x.jimobenpao.com:443 ← shaoyouvip
- 627ms vless/ws-tls SG cu.877774.xyz:443 ← passionsu-sg
- 594ms trojan/tls KR 43.200.1.210:443 ← passionsu-kr
- 548ms trojan/tls KR 3.38.185.207:443 ← passionsu-kr
- 668ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 245ms vless/ws-tls OTHER barbered-mattocks.video-streams.org:443 ← alirewa-sub1
- 570ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 392ms vless/ws-tls OTHER joyfuller-altruists.quick-cdn.net:443 ← matin-all
- 816ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 498ms vless/ws-tls IE 34.255.236.200:443 ← 4n0nymou3
- 1193ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 882ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 1319ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← matin-all
- 559ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 646ms hysteria2/hy2 SG 66.90.116.144:443 ← ghafas-all-plain
- 630ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 1163ms vless/ws-tls OTHER news.zoom.us:2096 ← matin-all
- 1530ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← iboxz-mix
- 426ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 267ms vmess/tls HK 157.254.25.17:1270 ← peasoft
- 406ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 845ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 406ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 443ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 406ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 271ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 302ms ss/ss JP 8.216.15.30:5555 ← ermaozi
- 304ms ss/ss JP 8.216.6.19:5555 ← ermaozi
- 307ms ss/ss JP 8.216.17.189:5555 ← ermaozi
- 281ms ss/ss JP 8.216.9.42:5555 ← ermaozi
- 263ms ss/ss JP 8.209.249.190:5555 ← ermaozi
- 268ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 292ms ss/ss JP 8.216.9.217:5555 ← ermaozi
- 293ms ss/ss JP 8.211.130.59:5555 ← ermaozi
- 271ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 571ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 412ms vless/plain JP 140.245.91.236:52923 ← passionsu-jp
- 465ms vless/plain HK 202.85.53.7:48826 ← shaoyouvip
- 406ms hysteria2/hy2 JP 156.231.116.252:10646 ← ghafas-all-plain
- 566ms hysteria2/hy2 JP hy2.kipfel.dev:33000 ← ghafas-all-plain
