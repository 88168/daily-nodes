# 节点收割报告

- 时间：2026-12-23 08:25 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：611/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 73, 2: 2450, 3: 3409}；TCP 存活分层：{0: 49, 1: 60, 2: 1996, 3: 2490}
- 未知地区 Reality：geo 前 1958 -> geo 后 70
- 真测候选分层：{0: 43, 1: 22, 2: 785, 3: 350}；通过分层：{0: 29, 1: 19, 2: 454, 3: 109}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 43, 2: 22, 3: 12, 4: 773, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 16, 1: 9, 2: 15, 3: 40}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 18, 1: 9, 2: 13, 3: 40}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 91 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（入选 84 海外经节点测）：Google 82，Google+AI 71（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 45, 'trojan': 14, 'hysteria2': 5, 'vmess': 6, 'ss': 10}
- 传输：{'reality': 40, 'tls': 15, 'ws-tls': 5, 'hy2': 5, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 35, 'HK': 12, 'KR': 2, 'SG': 11, 'IN': 2, 'NE': 1, 'EE': 2, 'GR': 1, 'SK': 1, 'BG': 1, 'AL': 2, 'US': 5, 'OTHER': 4, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=61，亚洲其它=2，未知 OTHER=4，远地区=5）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 2, ('vless', 'KR'): 2, ('vless', 'SG'): 8, ('vless', 'IN'): 2, ('vless', 'NE'): 1, ('vless', 'EE'): 2, ('vless', 'GR'): 1, ('vless', 'SK'): 1, ('vless', 'BG'): 1, ('vless', 'AL'): 2, ('vless', 'US'): 5, ('trojan', 'JP'): 5, ('trojan', 'HK'): 6, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 3, ('trojan', 'OTHER'): 1, ('hysteria2', 'HK'): 3, ('hysteria2', 'SG'): 1, ('vmess', 'JP'): 4, ('trojan', 'TW'): 1, ('ss', 'JP'): 10, ('vmess', 'HK'): 1, ('vmess', 'SG'): 1, ('hysteria2', 'JP'): 1}
- 延迟 ms：min 54 / median 724 / max 2694

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 905 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 5 | 4 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 107 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 313 |  |
| peasoft | 389 | 72 |  |
| node-sub-zixf | 1410 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 21 | 2 |  |
| passionsu-sg | 7 | 1 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 346 | 272 |  |
| shaoyouvip | 46 | 36 |  |
| wlget | 24 | 20 |  |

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

- 479ms vless/reality JP 38.207.136.179:443 ← barabama
- 493ms vless/reality JP 158.101.151.157:443 ← barabama
- 494ms vless/reality JP 116.206.93.33:443 ← barabama
- 502ms vless/reality JP 103.137.215.121:443 ← barabama
- 515ms vless/reality JP 103.137.215.121:443 ← barabama
- 470ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 593ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 548ms vless/reality JP 158.101.151.157:443 ← barabama
- 472ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 592ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1052ms vless/reality HK 82.24.145.119:443 ← barabama
- 2072ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 545ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 515ms vless/reality JP 82.47.148.16:52014 ← barabama
- 880ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1243ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 656ms vless/reality KR 8.220.198.29:443 ← barabama
- 724ms vless/reality SG 140.245.113.33:443 ← barabama
- 754ms vless/reality SG 66.90.116.78:443 ← barabama
- 883ms vless/reality SG 163.128.98.245:443 ← barry-far
- 859ms vless/reality SG 163.128.98.104:443 ← barry-far
- 895ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1113ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1116ms vless/reality SG 163.128.99.186:443 ← barry-far
- 992ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1155ms vless/reality IN in.smrtai.top:443 ← barabama
- 1184ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 851ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 1239ms vless/reality EE 79.182.72.98:443 ← barry-far
- 1336ms vless/reality EE 79.182.72.77:443 ← barabama
- 862ms vless/reality GR 85.90.197.220:443 ← barry-far
- 873ms vless/reality SK 196.245.153.104:443 ← barabama
- 1040ms vless/reality BG 195.123.226.21:443 ← barry-far
- 904ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1061ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 312ms vless/reality US 207.244.243.12:443 ← pattn-verified
- 326ms vless/reality US 5.161.29.23:443 ← pattn-verified
- 63ms vless/reality US 195.211.96.183:443 ← pattn-verified
- 54ms vless/reality US 15.204.73.189:443 ← node-sub-zixf
- 117ms vless/reality US 38.145.220.193:443 ← barabama
- 476ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 468ms trojan/tls JP 94.177.131.173:443 ← barabama
- 493ms trojan/tls JP 94.177.131.173:443 ← barabama
- 504ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 674ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 675ms trojan/tls HK 185.14.47.138:443 ← barabama
- 725ms trojan/tls HK 185.14.47.138:443 ← barabama
- 689ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 886ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 634ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 946ms vless/ws-tls OTHER s4.ir-learn.com:443 ← alirewa-sub1
- 972ms vless/ws-tls OTHER s4.ir-learn.com:443 ← pattn-verified
- 2048ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 689ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 696ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 717ms hysteria2/hy2 SG 66.90.116.144:443 ← ghafas-all-plain
- 408ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 513ms vmess/tls JP 82.47.148.26:1270 ← pattn-verified
- 526ms vmess/tls JP 163.8.44.17:1270 ← ghafas-all-plain
- 760ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 523ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 536ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 401ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 406ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 1046ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 789ms ss/ss JP 8.216.7.10:6666 ← openproxylist
- 866ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 1414ms ss/ss JP 47.91.18.202:5555 ← ghafas-all-plain
- 1023ms ss/ss JP 8.209.221.90:5555 ← ghafas-all-plain
- 1037ms ss/ss JP 8.211.130.59:5555 ← openproxylist
- 1137ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 796ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 704ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1341ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1628ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1454ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
- 354ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 695ms vmess/plain SG 129.226.157.220:59121 ← ghafas-all-plain
- 479ms hysteria2/hy2 JP 8.209.253.145:16888 ← ghafas-all-plain
- 2694ms vless/plain KR 152.69.226.63:25555 ← ermaozi
