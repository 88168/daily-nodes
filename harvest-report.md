# 节点收割报告

- 时间：2026-12-31 14:29 UTC
- TCP 预筛存活：7997 个进池；sing-box 真测通过：1169/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 135, 1: 193, 2: 3357, 3: 4431}；TCP 存活分层：{0: 110, 1: 157, 2: 2743, 3: 3645}
- 未知地区 Reality：geo 前 2210 -> geo 后 64
- 真测候选分层：{0: 75, 1: 88, 2: 1262, 3: 575}；通过分层：{0: 59, 1: 78, 2: 813, 3: 219}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 75, 2: 88, 3: 17, 4: 1245, 5: 575}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 30, 1: 10, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 31, 1: 36, 2: 142, 3: 91}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 537 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 108，Google+AI 92（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 51, 'trojan': 4, 'vmess': 8, 'hysteria2': 7, 'ss': 10}
- 传输：{'reality': 40, 'tls': 9, 'ws-tls': 9, 'hy2': 7, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 34, 'HK': 19, 'TW': 7, 'KR': 2, 'SG': 5, 'OTHER': 7, 'IE': 1, 'KZ': 3, 'LV': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=0，未知 OTHER=7，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 12, ('vless', 'TW'): 4, ('vless', 'KR'): 2, ('vless', 'SG'): 4, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 6, ('vless', 'IE'): 1, ('vmess', 'KZ'): 1, ('vless', 'KZ'): 2, ('hysteria2', 'HK'): 4, ('hysteria2', 'TW'): 2, ('vless', 'LV'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'JP'): 1, ('vmess', 'JP'): 4, ('vmess', 'HK'): 2, ('vmess', 'TW'): 1, ('ss', 'JP'): 10, ('trojan', 'HK'): 1}
- 延迟 ms：min 209 / median 499 / max 2445

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 1758 | 800 |  |
| pattn-verified | 10449 | 800 |  |
| barry-far | 8128 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 144 | 83 |  |
| patterniha | 27 | 22 |  |
| tgparse-mixed | 7472 | 800 |  |
| lemonnova-nodes | 7 | 6 |  |
| free18 | 4 | 3 |  |
| barabama | 8055 | 800 |  |
| ermaozi | 386 | 237 |  |
| peasoft | 324 | 4 |  |
| node-sub-zixf | 1536 | 800 |  |
| free-nodes | 18 | 14 |  |
| passionsu-cn | 9 | 9 |  |
| passionsu-jp | 11 | 3 |  |
| passionsu-sg | 7 | 5 |  |
| alirewa-sub1 | 100 | 84 |  |
| iboxz-mix | 344 | 266 |  |
| shaoyouvip | 1 | 1 |  |
| wlget | 1 | 0 |  |
| mhdi-mix | 1860 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 98 |  |
| iboxz-vless | 222 | 0 |  |
| passionsu-hk | 6 | 6 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3949 | 800 |  |
| 4n0nymou3 | 2251 | 800 |  |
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

- 317ms vless/reality JP 158.101.151.157:443 ← morpheusadam-lite
- 323ms vless/reality JP 38.207.136.179:443 ← morpheusadam-lite
- 326ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 328ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 332ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 367ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 307ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 320ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 324ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 326ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 387ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 444ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 499ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 469ms vless/reality HK 42.200.230.114:443 ← morpheusadam-best
- 718ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 1150ms vless/reality HK 85.155.149.171:443 ← pattn-verified
- 1471ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 1857ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 335ms vless/reality JP 129.225.216.246:2053 ← barry-far
- 445ms vless/reality HK 8.217.1.203:8443 ← passionsu-hk
- 450ms vless/reality JP 129.225.216.246:2053 ← pattn-verified
- 1167ms vless/reality HK 8.217.1.203:8443 ← 4n0nymou3
- 2442ms vless/reality JP node2.565651.xyz:22 ← barry-far
- 238ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 375ms vless/reality JP 8.211.150.75:56697 ← pattn-verified
- 633ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 769ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 800ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 815ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 586ms vless/reality JP 8.211.150.75:56697 ← morpheusadam-best
- 409ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 538ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 545ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 509ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 515ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 664ms vless/reality KR 11a3aet.al1.safetunn.shop:443 ← iboxz-mix
- 646ms vless/reality SG 46.250.231.137:443 ← barry-far
- 565ms vless/reality TW 35.229.169.241:443 ← barry-far
- 1137ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1784ms vless/reality SG 146.235.18.14:47776 ← 4n0nymou3
- 529ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 489ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← matin-all
- 1178ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 781ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← matin-all
- 1366ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← 4n0nymou3
- 1281ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 1718ms vmess/ws-tls KZ 89.44.193.52:443 ← node-sub-zixf
- 1288ms vless/tls KZ 5.180.52.135:443 ← iboxz-mix
- 803ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1994ms vless/tls OTHER v5p.sabermusic.ir:443 ← mhdi-mix
- 539ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 499ms hysteria2/hy2 HK 202.146.222.54:443 ← 4n0nymou3
- 418ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 462ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 770ms vless/ws-tls LV 31.76.104.19:2083 ← node-sub-zixf
- 603ms trojan/tls BE 13.143.171.36:8443 ← iboxz-mix
- 685ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 1399ms vless/ws-tls KZ 38.107.234.57:8443 ← ghafas-all-plain
- 419ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 536ms hysteria2/hy2 HK fre.guren1.me:8443 ← ghafas-all-plain
- 537ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 2445ms vmess/ws-tls HK ven.spread-dev.com:8566 ← passionsu-hk
- 313ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 334ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 392ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 340ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 608ms vmess/plain HK 38.55.96.246:2082 ← 4n0nymou3
- 209ms ss/ss JP 8.209.245.25:5555 ← ermaozi
- 210ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 235ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 238ms ss/ss JP 8.216.6.223:5555 ← ermaozi
- 253ms ss/ss JP 47.74.17.125:5555 ← ermaozi
- 253ms ss/ss JP 8.216.9.190:5555 ← node-sub-zixf
- 224ms ss/ss JP 8.216.9.151:5555 ← ermaozi
- 222ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 217ms ss/ss JP 8.216.16.102:5555 ← openproxylist
- 226ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 485ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 1648ms trojan/tls HK 152.175.12.244:55619 ← ermaozi
- 328ms vless/plain JP 140.245.91.236:52923 ← node-sub-zixf
