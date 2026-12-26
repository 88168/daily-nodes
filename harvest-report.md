# 节点收割报告

- 时间：2026-12-26 01:08 UTC
- TCP 预筛存活：7844 个进池；sing-box 真测通过：1281/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 99, 1: 153, 2: 2590, 3: 5117}；TCP 存活分层：{0: 90, 1: 145, 2: 2161, 3: 3879}
- 未知地区 Reality：geo 前 1650 -> geo 后 55
- 真测候选分层：{0: 59, 1: 93, 2: 1267, 3: 581}；通过分层：{0: 52, 1: 82, 2: 883, 3: 264}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 59, 2: 93, 3: 24, 4: 1243, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 17, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 25, 1: 29, 2: 143, 3: 103}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 345 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 119，Google+AI 117（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 63, 'trojan': 5, 'vmess': 8, 'hysteria2': 2, 'ss': 2}
- 传输：{'reality': 40, 'ws-tls': 24, 'tls': 7, 'plain': 5, 'hy2': 2, 'ss': 2}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 29, 'HK': 3, 'KR': 5, 'SG': 17, 'TW': 4, 'OTHER': 17, 'IE': 3, 'CR': 1, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=58，亚洲其它=0，未知 OTHER=17，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 3, ('vless', 'KR'): 5, ('vless', 'SG'): 14, ('vless', 'TW'): 1, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 17, ('vless', 'IE'): 3, ('trojan', 'CR'): 1, ('vmess', 'JP'): 6, ('vmess', 'KZ'): 1, ('hysteria2', 'TW'): 2, ('trojan', 'JP'): 1, ('vmess', 'TW'): 1, ('ss', 'JP'): 2}
- 延迟 ms：min 169 / median 711 / max 6529

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 272 | 272 |  |
| morpheusadam-best | 1756 | 800 |  |
| pattn-verified | 9303 | 800 |  |
| barry-far | 323 | 316 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 15 | 15 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 135 |  |
| patterniha | 63 | 61 |  |
| tgparse-mixed | 7735 | 800 |  |
| lemonnova-nodes | 6 | 3 |  |
| free18 | 4 | 3 |  |
| barabama | 6575 | 800 |  |
| ermaozi | 370 | 228 |  |
| peasoft | 385 | 106 |  |
| node-sub-zixf | 1522 | 800 |  |
| free-nodes | 61 | 34 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 13 | 3 |  |
| passionsu-sg | 17 | 13 |  |
| alirewa-sub1 | 100 | 93 |  |
| iboxz-mix | 345 | 282 |  |
| shaoyouvip | 31 | 25 |  |
| wlget | 13 | 10 |  |
| mhdi-mix | 1794 | 800 |  |
| alirewa-sub2 | 100 | 98 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 221 | 0 |  |
| passionsu-hk | 1 | 0 |  |
| passionsu-tw | 2 | 1 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3999 | 800 |  |
| 4n0nymou3 | 1206 | 800 |  |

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

- 638ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 691ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 665ms vless/reality JP 88.216.193.165:443 ← passionsu-jp
- 655ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 632ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 637ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 658ms vless/reality JP 103.137.215.121:443 ← morpheusadam-best
- 641ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 675ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 642ms vless/reality JP 116.206.93.33:443 ← barabama
- 744ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 713ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 780ms vless/reality JP fuji.etherhub.cc:443 ← barabama
- 2221ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 866ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 875ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 696ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 972ms vless/reality JP 140.238.55.215:46935 ← pattn-verified
- 1043ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 1827ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 3952ms vless/reality JP 23.175.24.78:443 ← pattn-verified
- 558ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 913ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 639ms vless/reality KR c739cet.pl6.hopnode.icu:443 ← tgparse-mixed
- 841ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 959ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 909ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 822ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 931ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 918ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 926ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 969ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 990ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 1835ms vless/reality SG 5.34.177.164:443 ← pattn-verified
- 2098ms vless/reality KR 47.80.19.173:2053 ← pattn-verified
- 814ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1211ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1199ms vless/reality SG 103.106.229.177:21003 ← pattn-verified
- 6529ms vless/reality JP 23.175.24.78:443 ← 4n0nymou3
- 5852ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1355ms vless/ws-tls SG www.garmin.com:443 ← passionsu-sg
- 1610ms vless/ws-tls SG www.hltv.org:443 ← passionsu-sg
- 903ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 1177ms trojan/tls SG 43.156.36.253:443 ← iboxz-mix
- 169ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 174ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 414ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 431ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 476ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← alirewa-sub1
- 484ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 496ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 450ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← iboxz-mix
- 533ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 533ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 595ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← alirewa-sub1
- 653ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 305ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← matin-all
- 717ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 530ms vless/ws-tls OTHER aws16-beee.ir-learn.com:443 ← morpheusadam-best
- 627ms vless/ws-tls IE 52.210.159.34:443 ← 4n0nymou3
- 483ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← matin-all
- 537ms vless/ws-tls IE 40.180.36.153:443 ← barry-far
- 513ms trojan/ws-tls CR 190.93.246.83:443 ← ghafas-all-plain
- 780ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← matin-all
- 524ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 621ms vless/tls OTHER yjs5pg9hf929.dop16.com:443 ← alirewa-sub3
- 1272ms vmess/ws-tls KZ 89.44.193.52:443 ← matin-all
- 851ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← 4n0nymou3
- 761ms hysteria2/hy2 TW 103.115.109.49:443 ← 4n0nymou3
- 629ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 1873ms vless/ws-tls SG news.zoom.us:2096 ← passionsu-sg
- 705ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 711ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 647ms vmess/plain JP 172.111.146.64:80 ← 4n0nymou3
- 788ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 690ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 700ms ss/ss JP 8.216.17.189:5555 ← ermaozi
- 482ms ss/ss JP 8.216.15.55:5555 ← passionsu-jp
- 1600ms trojan/tls SG 45.129.228.124:20003 ← ghafas-all-plain
- 650ms vmess/plain JP 141.11.139.102:32515 ← matin-all
