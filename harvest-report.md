# 节点收割报告

- 时间：2026-12-26 17:39 UTC
- TCP 预筛存活：8109 个进池；sing-box 真测通过：1197/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 125, 1: 172, 2: 3071, 3: 4854}；TCP 存活分层：{0: 104, 1: 155, 2: 2507, 3: 3925}
- 未知地区 Reality：geo 前 2089 -> geo 后 79
- 真测候选分层：{0: 59, 1: 95, 2: 1265, 3: 581}；通过分层：{0: 51, 1: 91, 2: 842, 3: 213}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 59, 2: 95, 3: 26, 4: 1239, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 24, 1: 16, 3: 40}；QX 专用 269 个（含 reality+ws 2 个），分层 {0: 26, 1: 26, 2: 128, 3: 89}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 362 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 124 海外经节点测）：Google 119，Google+AI 116（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 63, 'trojan': 6, 'hysteria2': 3, 'vmess': 7, 'ss': 1}
- 传输：{'reality': 40, 'ws-tls': 23, 'tls': 8, 'hy2': 3, 'plain': 5, 'ss': 1}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 27, 'HK': 5, 'SG': 18, 'KR': 3, 'TW': 5, 'ID': 1, 'OTHER': 17, 'IE': 4}（近大陆 HK/TW/JP/SG/KR/MO=58，亚洲其它=1，未知 OTHER=17，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 4, ('vless', 'SG'): 14, ('vless', 'KR'): 3, ('vless', 'TW'): 1, ('trojan', 'SG'): 4, ('vless', 'ID'): 1, ('vless', 'OTHER'): 16, ('vless', 'IE'): 4, ('hysteria2', 'TW'): 3, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('vmess', 'HK'): 1, ('ss', 'JP'): 1, ('trojan', 'JP'): 1, ('trojan', 'OTHER'): 1}
- 延迟 ms：min 130 / median 847 / max 7448

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 273 | 273 |  |
| morpheusadam-best | 1242 | 800 |  |
| pattn-verified | 9887 | 800 |  |
| barry-far | 8215 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 18 | 16 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 73 |  |
| patterniha | 54 | 51 |  |
| tgparse-mixed | 7647 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6599 | 800 |  |
| ermaozi | 420 | 232 |  |
| peasoft | 151 | 41 |  |
| node-sub-zixf | 1460 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 8 | 1 |  |
| passionsu-sg | 17 | 14 |  |
| alirewa-sub1 | 100 | 91 |  |
| iboxz-mix | 348 | 275 |  |
| shaoyouvip | 13 | 9 |  |
| wlget | 1 | 1 |  |
| mhdi-mix | 1823 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 232 | 0 |  |
| passionsu-hk | 2 | 0 |  |
| passionsu-tw | 2 | 1 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3966 | 800 |  |
| 4n0nymou3 | 1584 | 800 |  |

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

- 652ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 708ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 657ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 678ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 662ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 754ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 757ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 659ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 659ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 682ms vless/reality JP 103.137.215.121:443 ← morpheusadam-best
- 678ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 680ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 1809ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 1078ms vless/reality JP 23.175.24.78:443 ← 4n0nymou3
- 847ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 699ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 643ms vless/reality JP 82.41.50.104:20057 ← pattn-verified
- 1039ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 651ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 1832ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 904ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 2117ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 895ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 706ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← barry-far
- 967ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 888ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 919ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 938ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 948ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 948ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 924ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1115ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 1943ms vless/reality KR 89.19.49.175:443 ← passionsu-kr
- 1266ms vless/reality SG 38.127.216.82:443 ← 4n0nymou3
- 2266ms vless/reality SG 5.34.177.164:443 ← barry-far
- 3374ms vless/reality JP 154.36.153.151:8443 ← pattn-verified
- 822ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1255ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1211ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 7448ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 1663ms vless/ws-tls SG www.garmin.com:443 ← passionsu-sg
- 2031ms vless/ws-tls SG www.hltv.org:443 ← passionsu-sg
- 911ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 1006ms trojan/tls SG 34.142.148.208:443 ← node-sub-zixf
- 1095ms vless/tls ID 23.27.98.35:443 ← node-sub-zixf
- 149ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 175ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← alirewa-sub1
- 394ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 130ms vless/ws-tls OTHER aws16-beee.ir-learn.com:443 ← morpheusadam-best
- 372ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 382ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 440ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 443ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← alirewa-sub1
- 488ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← alirewa-sub1
- 206ms vless/ws-tls OTHER aws17-c3e7.ir-learn.com:443 ← matin-all
- 413ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← matin-all
- 735ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 846ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 605ms vless/ws-tls IE 40.180.36.153:443 ← 4n0nymou3
- 659ms vless/ws-tls IE 52.210.159.34:443 ← 4n0nymou3
- 548ms vless/ws-tls IE 3.248.159.87:443 ← 4n0nymou3
- 1083ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← alirewa-sub1
- 2119ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 1455ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← matin-all
- 790ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 909ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 813ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 707ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 716ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 690ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 717ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 1136ms vmess/plain JP 168.110.63.247:8081 ← node-sub-zixf
- 1379ms vmess/plain HK 38.55.96.246:2082 ← matin-all
- 919ms vmess/plain JP 126.25.69.241:2082 ← 4n0nymou3
- 566ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 1552ms trojan/tls JP 144.48.80.235:20003 ← morpheusadam-best
- 1548ms trojan/tls SG 45.129.228.124:20003 ← morpheusadam-best
- 3598ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 2822ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 2893ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← tgparse-mixed
