# 节点收割报告

- 时间：2026-12-23 13:42 UTC
- TCP 预筛存活：7995 个进池；sing-box 真测通过：989/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 53, 1: 54, 2: 2041, 3: 5968}；TCP 存活分层：{0: 37, 1: 43, 2: 1585, 3: 4504}
- 未知地区 Reality：geo 前 1774 -> geo 后 70
- 真测候选分层：{0: 34, 1: 39, 2: 1192, 3: 735}；通过分层：{0: 25, 1: 35, 2: 801, 3: 128}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 34, 2: 39, 3: 15, 4: 1177, 5: 735}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 14, 1: 10, 2: 16, 3: 40}；QX 专用 216 个（含 reality+ws 3 个），分层 {0: 17, 1: 10, 2: 99, 3: 90}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 159 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 112，Google+AI 103（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 46, 'trojan': 9, 'hysteria2': 8, 'vmess': 7, 'ss': 10}
- 传输：{'reality': 40, 'tls': 10, 'ws-tls': 7, 'hy2': 8, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 28, 'HK': 13, 'SG': 10, 'KR': 2, 'IN': 1, 'NE': 1, 'EE': 1, 'GR': 1, 'AL': 2, 'BG': 1, 'BA': 1, 'US': 8, 'OTHER': 6, 'IE': 1, 'TW': 4}（近大陆 HK/TW/JP/SG/KR/MO=57，亚洲其它=1，未知 OTHER=6，远地区=8）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 1, ('vless', 'SG'): 8, ('vless', 'KR'): 2, ('vless', 'IN'): 1, ('vless', 'NE'): 1, ('vless', 'EE'): 1, ('vless', 'GR'): 1, ('vless', 'AL'): 2, ('vless', 'BG'): 1, ('vless', 'BA'): 1, ('vless', 'US'): 8, ('trojan', 'JP'): 2, ('trojan', 'HK'): 3, ('trojan', 'SG'): 2, ('trojan', 'OTHER'): 1, ('vless', 'IE'): 1, ('vless', 'OTHER'): 5, ('hysteria2', 'HK'): 4, ('hysteria2', 'TW'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('vmess', 'HK'): 2, ('ss', 'HK'): 3, ('ss', 'JP'): 7, ('hysteria2', 'JP'): 1}
- 延迟 ms：min 31 / median 792 / max 4713

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 908 | 800 |  |
| barry-far | 8229 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 4 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 111 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7657 | 800 |  |
| lemonnova-nodes | 6 | 5 |  |
| free18 | 4 | 3 |  |
| barabama | 614 | 567 |  |
| ermaozi | 442 | 296 |  |
| peasoft | 383 | 0 |  |
| node-sub-zixf | 1410 | 800 |  |
| free-nodes | 61 | 23 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 21 | 2 |  |
| passionsu-sg | 7 | 3 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 346 | 266 |  |
| shaoyouvip | 46 | 39 |  |
| wlget | 3 | 3 |  |
| mhdi-mix | 1680 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 214 | 0 |  |
| passionsu-hk | 3 | 2 |  |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3978 | 800 |  |
| 4n0nymou3 | 1678 | 800 |  |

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

- 672ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 659ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 671ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 777ms vless/reality JP 103.137.215.121:443 ← barry-far
- 744ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 699ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 735ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 737ms vless/reality JP 31.76.91.98:443 ← tgparse-mixed
- 2457ms vless/reality JP 23.175.24.62:443 ← barry-far
- 846ms vless/reality HK 8.217.1.203:8443 ← passionsu-hk
- 710ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 697ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 986ms vless/reality SG 163.128.98.104:443 ← barry-far
- 988ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1190ms vless/reality SG 163.128.98.245:443 ← barry-far
- 1120ms vless/reality SG 163.128.99.186:443 ← barry-far
- 964ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 1046ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1125ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1100ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 955ms vless/reality SG 66.90.116.135:443 ← 4n0nymou3
- 1710ms vless/reality KR 203.227.191.97:443 ← barry-far
- 2727ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 2888ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 1086ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 613ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 493ms vless/reality EE 79.182.72.98:443 ← barry-far
- 560ms vless/reality GR 85.90.197.220:443 ← barry-far
- 664ms vless/reality AL 144.31.129.48:443 ← barry-far
- 672ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 1289ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1407ms vless/reality BA 45.8.147.155:443 ← matin-all
- 31ms vless/reality US 5.161.29.23:443 ← pattn-verified
- 47ms vless/reality US 47.253.226.114:443 ← pattn-verified
- 36ms vless/reality US 5.161.16.83:443 ← pattn-verified
- 156ms vless/reality US 45.144.112.55:443 ← pattn-verified
- 81ms vless/reality US 185.95.231.156:443 ← pattn-verified
- 211ms vless/reality US 207.244.243.12:443 ← pattn-verified
- 131ms vless/reality US 195.211.98.43:443 ← pattn-verified
- 155ms vless/reality US 5.34.178.120:443 ← pattn-verified
- 714ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 705ms trojan/tls JP 94.177.131.173:443 ← ghafas-all-plain
- 1058ms trojan/tls HK 185.14.47.138:443 ← ghafas-all-plain
- 1081ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 961ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 908ms trojan/tls SG 43.156.36.253:443 ← tgparse-mixed
- 1503ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 710ms vless/ws-tls IE 99.80.253.204:443 ← ermaozi
- 983ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 1913ms vless/ws-tls OTHER 188.114.99.0:443 ← patterniha
- 877ms hysteria2/hy2 HK 202.146.222.29:443 ← 4n0nymou3
- 875ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 801ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 792ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 811ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 2131ms vless/ws-tls OTHER lfk45ky1.zibayeman.com:8443 ← alirewa-sub1
- 704ms vmess/tls JP 82.47.148.26:1270 ← matin-all
- 713ms vmess/tls JP 163.8.44.17:1270 ← matin-all
- 1201ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 679ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 694ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 682ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 1795ms vmess/plain HK 38.55.96.246:2082 ← ghafas-all-plain
- 334ms ss/ss HK 202.50.253.9:2999 ← barabama
- 503ms ss/ss JP 8.216.7.248:5555 ← iboxz-mix
- 505ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 494ms ss/ss JP 8.209.198.176:5555 ← ghafas-all-plain
- 495ms ss/ss JP 8.216.5.230:5555 ← 4n0nymou3
- 1550ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 501ms ss/ss JP 8.216.9.41:5555 ← 4n0nymou3
- 1140ms ss/ss JP 8.209.249.190:5555 ← ermaozi
- 826ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 1296ms hysteria2/hy2 HK 103.73.67.112:8402 ← ermaozi
- 1396ms trojan/tls HK 152.175.12.244:55619 ← passionsu-hk
- 238ms ss/ss HK 185.122.130.9:19999 ← barabama
- 189ms ss/ss HK 151.242.20.9:19999 ← 4n0nymou3
- 659ms hysteria2/hy2 JP 8.209.253.145:16888 ← ghafas-all-plain
- 2795ms vmess/plain HK 156.245.232.239:35043 ← matin-all
- 4690ms vless/ws-tls OTHER 172.66.40.229:2096 ← pattn-verified
- 4713ms vless/ws-tls OTHER 104.17.70.206:8443 ← pattn-verified
