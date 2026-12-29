# 节点收割报告

- 时间：2026-12-29 17:13 UTC
- TCP 预筛存活：7981 个进池；sing-box 真测通过：1094/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 120, 1: 196, 2: 3219, 3: 4577}；TCP 存活分层：{0: 96, 1: 180, 2: 2659, 3: 3770}
- 未知地区 Reality：geo 前 2277 -> geo 后 74
- 真测候选分层：{0: 71, 1: 85, 2: 1266, 3: 578}；通过分层：{0: 50, 1: 75, 2: 754, 3: 215}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 71, 2: 85, 3: 13, 4: 1253, 5: 578}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 19, 3: 40}；QX 专用 300 个（含 reality+ws 3 个），分层 {0: 23, 1: 33, 2: 169, 3: 75}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 500 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 122 海外经节点测）：Google 112，Google+AI 103（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 56, 'trojan': 5, 'vmess': 7, 'hysteria2': 2, 'ss': 10}
- 传输：{'reality': 40, 'tls': 14, 'ws-tls': 9, 'hy2': 2, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 30, 'HK': 8, 'KR': 7, 'TW': 7, 'SG': 11, 'OTHER': 10, 'IE': 2, 'KZ': 2, 'LV': 1, 'BE': 1, 'CZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=0，未知 OTHER=10，远地区=0）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'HK'): 6, ('vless', 'KR'): 6, ('vless', 'TW'): 4, ('vless', 'SG'): 10, ('trojan', 'KR'): 1, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 9, ('vless', 'IE'): 2, ('vmess', 'KZ'): 1, ('vless', 'KZ'): 1, ('hysteria2', 'HK'): 1, ('hysteria2', 'TW'): 1, ('vless', 'LV'): 1, ('trojan', 'OTHER'): 1, ('trojan', 'BE'): 1, ('vless', 'CZ'): 1, ('vmess', 'JP'): 4, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 91 / median 634 / max 2553

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 268 | 268 |  |
| morpheusadam-best | 1445 | 800 |  |
| pattn-verified | 8844 | 800 |  |
| barry-far | 8583 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 3 | 1 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 106 |  |
| patterniha | 45 | 39 |  |
| tgparse-mixed | 8026 | 800 |  |
| lemonnova-nodes | 5 | 4 |  |
| free18 | 4 | 3 |  |
| barabama | 10933 | 800 |  |
| ermaozi | 449 | 265 |  |
| peasoft | 356 | 62 |  |
| node-sub-zixf | 1670 | 800 |  |
| free-nodes | 61 | 36 |  |
| passionsu-cn | 9 | 9 |  |
| passionsu-jp | 20 | 7 |  |
| passionsu-sg | 9 | 7 |  |
| alirewa-sub1 | 100 | 91 |  |
| iboxz-mix | 341 | 275 |  |
| shaoyouvip | 2 | 2 |  |
| wlget | 8 | 6 |  |
| mhdi-mix | 1971 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 225 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3966 | 800 |  |
| 4n0nymou3 | 1529 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 4 | 3 |  |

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

- 456ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 477ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 457ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 439ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 440ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 465ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 467ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 495ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 507ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 582ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 452ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 569ms vless/reality JP node2.565651.xyz:443 ← barry-far
- 1639ms vless/reality HK 85.155.149.171:443 ← pattn-verified
- 2365ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 2251ms vless/reality JP 23.175.24.62:443 ← barry-far
- 587ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 91ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 526ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 531ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 1109ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 1018ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 350ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 644ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 652ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 362ms vless/reality KR 82.41.188.158:443 ← barry-far
- 373ms vless/reality KR 82.41.188.205:443 ← barry-far
- 534ms vless/reality KR 11a3aet.al1.safetunn.shop:443 ← iboxz-mix
- 738ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 761ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 661ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 689ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 667ms vless/reality SG 142.249.63.51:443 ← barry-far
- 809ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 676ms vless/reality KR 203.227.191.97:443 ← barry-far
- 734ms vless/reality SG 38.127.216.82:443 ← pattn-verified
- 634ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 755ms vless/reality KR 89.19.49.175:443 ← barry-far
- 771ms vless/reality TW 35.236.181.93:443 ← tgparse-mixed
- 512ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 931ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 710ms trojan/tls KR 43.200.1.210:443 ← mhdi-mix
- 630ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 824ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 859ms vless/ws-tls OTHER leviko-se0632.shopingggg.ir:443 ← alirewa-sub1
- 1511ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 667ms vless/ws-tls IE 63.33.112.153:443 ← ghafas-all-plain
- 573ms vless/ws-tls IE 34.255.236.200:443 ← 4n0nymou3
- 824ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← matin-all
- 1186ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← ghafas-all-plain
- 635ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1152ms vmess/ws-tls KZ 89.44.193.52:443 ← matin-all
- 1533ms vless/tls OTHER 1565446e5c.xorvia.ir:443 ← alirewa-sub3
- 1171ms vless/tls KZ 5.180.52.135:443 ← 4n0nymou3
- 676ms hysteria2/hy2 HK 202.146.222.29:443 ← 4n0nymou3
- 551ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 840ms vless/ws-tls LV 31.76.104.19:2083 ← lemonnova-nodes
- 612ms trojan/tls OTHER be1.vpnjantit.com:8443 ← iboxz-mix
- 644ms trojan/tls BE 13.143.171.36:8443 ← ghafas-all-plain
- 1171ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← iboxz-mix
- 874ms vless/tls OTHER sw3.abyssguard.online:8443 ← alirewa-sub3
- 848ms vless/tls CZ 81.2.237.88:8443 ← ghafas-all-plain
- 635ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 542ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 827ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 631ms vmess/plain HK 47.86.198.75:80 ← peasoft
- 453ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 606ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 723ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 297ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 304ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 306ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 307ms ss/ss JP 8.209.221.90:5555 ← openproxylist
- 309ms ss/ss JP 8.216.16.102:5555 ← openproxylist
- 313ms ss/ss JP 8.209.249.190:5555 ← openproxylist
- 317ms ss/ss JP 8.216.14.14:5555 ← openproxylist
- 322ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 313ms ss/ss JP 8.209.249.205:5555 ← 4n0nymou3
- 307ms ss/ss JP 8.216.17.189:5555 ← openproxylist
- 464ms vless/plain JP 140.245.91.236:52923 ← passionsu-jp
- 2553ms vless/tls TW prem-n1.go-cdn.dev:34038 ← openproxylist
