# 节点收割报告

- 时间：2026-12-25 18:42 UTC
- TCP 预筛存活：8158 个进池；sing-box 真测通过：1217/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 107, 1: 153, 2: 3155, 3: 4881}；TCP 存活分层：{0: 88, 1: 140, 2: 2596, 3: 3902}
- 未知地区 Reality：geo 前 2144 -> geo 后 81
- 真测候选分层：{0: 64, 1: 93, 2: 1262, 3: 581}；通过分层：{0: 52, 1: 82, 2: 865, 3: 218}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 64, 2: 93, 3: 26, 4: 1236, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 17, 3: 40}；QX 专用 299 个（含 reality+ws 2 个），分层 {0: 25, 1: 24, 2: 158, 3: 92}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 335 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 120，Google+AI 114（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 60, 'trojan': 5, 'vmess': 7, 'hysteria2': 2, 'ss': 6}
- 传输：{'reality': 40, 'ws-tls': 18, 'tls': 9, 'plain': 5, 'hy2': 2, 'ss': 6}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 33, 'HK': 7, 'SG': 15, 'KR': 4, 'TW': 4, 'OTHER': 14, 'IE': 2, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=0，未知 OTHER=14，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 6, ('vless', 'SG'): 12, ('vless', 'KR'): 4, ('vless', 'TW'): 1, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 14, ('vless', 'IE'): 2, ('vmess', 'JP'): 6, ('hysteria2', 'TW'): 2, ('trojan', 'JP'): 1, ('vmess', 'TW'): 1, ('ss', 'JP'): 6, ('vless', 'KZ'): 1, ('trojan', 'HK'): 1}
- 延迟 ms：min 182 / median 827 / max 7417

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 279 | 279 |  |
| morpheusadam-best | 1167 | 800 |  |
| pattn-verified | 8839 | 800 |  |
| barry-far | 8208 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 31 | 29 |  |
| patterniha | 63 | 61 |  |
| tgparse-mixed | 7639 | 800 |  |
| lemonnova-nodes | 7 | 5 |  |
| free18 | 4 | 3 |  |
| barabama | 6575 | 800 |  |
| ermaozi | 432 | 301 |  |
| peasoft | 309 | 38 |  |
| node-sub-zixf | 1525 | 800 |  |
| free-nodes | 61 | 34 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 14 | 2 |  |
| passionsu-sg | 18 | 13 |  |
| alirewa-sub1 | 100 | 93 |  |
| iboxz-mix | 344 | 275 |  |
| shaoyouvip | 30 | 28 |  |
| wlget | 0 | 0 |  |
| mhdi-mix | 1816 | 800 |  |
| alirewa-sub2 | 100 | 98 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 209 | 0 |  |
| passionsu-hk | 1 | 0 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3969 | 800 |  |
| 4n0nymou3 | 1306 | 800 |  |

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

- 671ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 714ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 670ms vless/reality JP 88.216.193.165:443 ← passionsu-jp
- 663ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 685ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 654ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 663ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 693ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 693ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 666ms vless/reality JP 116.206.93.33:443 ← barabama
- 827ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 706ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 985ms vless/reality JP fuji.etherhub.cc:443 ← barabama
- 848ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 854ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 698ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 947ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 1022ms vless/reality JP 140.238.55.215:46935 ← pattn-verified
- 1050ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 1077ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 3262ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 951ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 952ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 928ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 930ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 931ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 756ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 900ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 909ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 872ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 915ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 917ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 940ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 1298ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 1177ms vless/reality KR c739cet.pl6.hopnode.icu:443 ← pattn-verified
- 727ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1202ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1198ms vless/reality SG 103.106.229.177:21003 ← pattn-verified
- 6484ms vless/reality JP 23.175.24.78:443 ← pattn-verified
- 7417ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 1287ms vless/ws-tls JP www.visa.com.hk:443 ← passionsu-jp
- 1651ms vless/ws-tls HK icook.hk:443 ← barry-far
- 842ms vless/tls HK 154.64.249.76:443 ← lemonnova-nodes
- 903ms trojan/tls SG 43.156.36.253:443 ← tgparse-mixed
- 918ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 183ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 182ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 468ms vless/ws-tls IE 52.210.159.34:443 ← iboxz-mix
- 401ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 497ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 549ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 560ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 571ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← alirewa-sub1
- 727ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 803ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← alirewa-sub1
- 533ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← matin-all
- 624ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub2
- 588ms vless/ws-tls IE 63.33.112.153:443 ← matin-all
- 661ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← 4n0nymou3
- 842ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 879ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 504ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 794ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 866ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 655ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 707ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 698ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 678ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 646ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 707ms vmess/plain JP 172.111.146.64:80 ← ghafas-all-plain
- 674ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 507ms ss/ss JP 47.74.27.11:5555 ← 4n0nymou3
- 491ms ss/ss JP 8.216.17.86:6666 ← 4n0nymou3
- 495ms ss/ss JP 8.216.4.146:5555 ← 4n0nymou3
- 1120ms ss/ss JP 8.216.15.30:5555 ← ermaozi
- 1320ms ss/ss JP 8.209.249.205:5555 ← 4n0nymou3
- 2011ms ss/ss JP 47.74.18.249:5555 ← ermaozi
- 1577ms trojan/tls SG 45.129.228.124:20003 ← morpheusadam-best
- 3383ms vless/tls KZ 5.180.52.135:443 ← iboxz-mix
- 6843ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
