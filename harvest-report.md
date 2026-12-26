# 节点收割报告

- 时间：2026-12-26 09:51 UTC
- TCP 预筛存活：8169 个进池；sing-box 真测通过：1180/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 115, 1: 155, 2: 3124, 3: 4889}；TCP 存活分层：{0: 101, 1: 145, 2: 2568, 3: 3740}
- 未知地区 Reality：geo 前 2126 -> geo 后 81
- 真测候选分层：{0: 60, 1: 94, 2: 1265, 3: 581}；通过分层：{0: 50, 1: 89, 2: 840, 3: 201}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 60, 2: 94, 3: 25, 4: 1240, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 20, 3: 40}；QX 专用 279 个（含 reality+ws 2 个），分层 {0: 22, 1: 28, 2: 142, 3: 87}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 350 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 126 海外经节点测）：Google 123，Google+AI 120（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 64, 'trojan': 4, 'hysteria2': 3, 'vmess': 7, 'ss': 2}
- 传输：{'reality': 40, 'tls': 8, 'ws-tls': 22, 'hy2': 3, 'plain': 5, 'ss': 2}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 5, 'SG': 18, 'KR': 6, 'TW': 5, 'ID': 1, 'OTHER': 17, 'IE': 3}（近大陆 HK/TW/JP/SG/KR/MO=59，亚洲其它=1，未知 OTHER=17，远地区=0）
- 协议×地区：{('vless', 'JP'): 17, ('vless', 'HK'): 4, ('vless', 'SG'): 15, ('vless', 'KR'): 6, ('vless', 'TW'): 1, ('trojan', 'SG'): 3, ('vless', 'ID'): 1, ('vless', 'OTHER'): 17, ('vless', 'IE'): 3, ('hysteria2', 'TW'): 3, ('trojan', 'JP'): 1, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 2}
- 延迟 ms：min 232 / median 724 / max 6864

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 275 | 275 |  |
| morpheusadam-best | 1778 | 800 |  |
| pattn-verified | 8823 | 800 |  |
| barry-far | 8216 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 20 | 18 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 130 |  |
| patterniha | 63 | 60 |  |
| tgparse-mixed | 7647 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6575 | 800 |  |
| ermaozi | 370 | 216 |  |
| peasoft | 375 | 94 |  |
| node-sub-zixf | 1477 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 15 | 1 |  |
| passionsu-sg | 12 | 8 |  |
| alirewa-sub1 | 100 | 92 |  |
| iboxz-mix | 346 | 273 |  |
| shaoyouvip | 6 | 5 |  |
| wlget | 8 | 7 |  |
| mhdi-mix | 1834 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 222 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3955 | 800 |  |
| 4n0nymou3 | 1473 | 800 |  |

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

- 557ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 561ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 576ms vless/reality JP 88.216.193.165:443 ← passionsu-jp
- 558ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 565ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 565ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 567ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 569ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 592ms vless/reality JP 103.137.215.121:443 ← morpheusadam-best
- 572ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 682ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 682ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 809ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 704ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 684ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 687ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 877ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 3729ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 826ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 738ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 764ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 825ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 826ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 827ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 829ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 842ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 874ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 852ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 860ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 880ms vless/reality SG 66.90.116.135:443 ← node-sub-zixf
- 1541ms vless/reality KR c739cet.pl6.hopnode.icu:443 ← pattn-verified
- 1492ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← barry-far
- 2045ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 2388ms vless/reality KR 47.80.19.173:2053 ← pattn-verified
- 755ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1110ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1106ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 1696ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 6658ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 6864ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 761ms vless/tls HK 191.223.39.187:443 ← peasoft
- 1170ms vless/ws-tls SG www.hltv.org:443 ← passionsu-sg
- 825ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 1330ms vless/ws-tls SG www.garmin.com:443 ← tgparse-mixed
- 805ms trojan/tls SG 43.156.36.253:443 ← morpheusadam-best
- 902ms vless/tls ID 23.27.98.35:443 ← node-sub-zixf
- 232ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 261ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 309ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 318ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 552ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 553ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 529ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 580ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 404ms vless/ws-tls OTHER aws16-beee.ir-learn.com:443 ← morpheusadam-best
- 265ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← matin-all
- 724ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 724ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← alirewa-sub1
- 747ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← alirewa-sub1
- 256ms vless/ws-tls OTHER aws17-c3e7.ir-learn.com:443 ← matin-all
- 661ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← alirewa-sub1
- 602ms vless/ws-tls IE 52.210.159.34:443 ← 4n0nymou3
- 956ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 621ms vless/ws-tls IE 40.180.36.153:443 ← 4n0nymou3
- 1915ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 993ms vless/ws-tls OTHER cdn.playremote.stream:443 ← matin-all
- 690ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 693ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 896ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 1592ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 640ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 660ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 604ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 623ms vmess/plain JP 168.110.63.247:8081 ← node-sub-zixf
- 579ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 619ms vmess/plain JP 126.25.69.241:2082 ← 4n0nymou3
- 781ms vmess/plain HK 38.55.96.246:2082 ← ghafas-all-plain
- 439ms ss/ss JP 47.74.40.243:5555 ← ghafas-all-plain
- 1467ms trojan/tls SG 45.129.228.124:20003 ← ghafas-all-plain
- 416ms ss/ss JP 149.88.103.207:19999 ← node-sub-zixf
