# 节点收割报告

- 时间：2026-12-23 08:39 UTC
- TCP 预筛存活：8259 个进池；sing-box 真测通过：1125/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 70, 1: 73, 2: 2505, 3: 5720}；TCP 存活分层：{0: 52, 1: 62, 2: 2039, 3: 4259}
- 未知地区 Reality：geo 前 2003 -> geo 后 73
- 真测候选分层：{0: 46, 1: 48, 2: 1323, 3: 583}；通过分层：{0: 34, 1: 45, 2: 904, 3: 142}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 46, 2: 48, 3: 18, 4: 1305, 5: 583}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 16, 2: 3, 3: 40}；QX 专用 258 个（含 reality+ws 2 个），分层 {0: 23, 1: 16, 2: 131, 3: 88}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 119 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 114，Google+AI 105（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 45, 'trojan': 10, 'ss': 10, 'hysteria2': 8, 'vmess': 7}
- 传输：{'reality': 40, 'tls': 10, 'ws-tls': 7, 'ss': 10, 'hy2': 8, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 35, 'HK': 15, 'KR': 3, 'SG': 15, 'IN': 2, 'NE': 1, 'OTHER': 5, 'TW': 4}（近大陆 HK/TW/JP/SG/KR/MO=72，亚洲其它=2，未知 OTHER=5，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 5, ('vless', 'KR'): 3, ('vless', 'SG'): 13, ('vless', 'IN'): 2, ('vless', 'NE'): 1, ('trojan', 'JP'): 4, ('trojan', 'HK'): 2, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 3, ('ss', 'JP'): 7, ('hysteria2', 'HK'): 3, ('hysteria2', 'TW'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('vmess', 'HK'): 2, ('ss', 'HK'): 3, ('hysteria2', 'JP'): 1, ('hysteria2', 'SG'): 1, ('trojan', 'OTHER'): 2}
- 延迟 ms：min 171 / median 801 / max 7455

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
| mhdi-mix | 1680 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 215 | 0 |  |
| passionsu-hk | 3 | 2 |  |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3978 | 800 |  |
| 4n0nymou3 | 1733 | 800 |  |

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

- 574ms vless/reality JP 103.137.215.121:443 ← barry-far
- 563ms vless/reality JP 158.101.151.157:443 ← barabama
- 573ms vless/reality JP 38.207.136.179:443 ← barabama
- 584ms vless/reality JP 103.137.215.121:443 ← barabama
- 589ms vless/reality JP 116.206.93.33:443 ← barabama
- 604ms vless/reality JP 158.101.151.157:443 ← barabama
- 770ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 621ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 555ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 794ms vless/reality HK 82.24.145.119:443 ← barabama
- 1110ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1767ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 705ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 707ms vless/reality JP 82.47.148.16:52014 ← barabama
- 1557ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1561ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 925ms vless/reality JP 140.238.55.215:46935 ← barabama
- 750ms vless/reality KR 8.220.198.29:443 ← barabama
- 870ms vless/reality SG 66.90.116.78:443 ← barabama
- 896ms vless/reality SG 163.128.98.104:443 ← barry-far
- 881ms vless/reality SG 140.245.113.33:443 ← barabama
- 893ms vless/reality SG 66.90.116.78:443 ← barabama
- 942ms vless/reality SG 163.128.99.186:443 ← barry-far
- 943ms vless/reality SG 163.128.99.186:443 ← barry-far
- 957ms vless/reality SG 163.128.98.245:443 ← barry-far
- 876ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1020ms vless/reality SG 163.128.98.245:443 ← barry-far
- 842ms vless/reality KR 203.227.191.97:443 ← barabama
- 865ms vless/reality SG 5.34.177.164:443 ← barry-far
- 766ms vless/reality KR 203.227.191.97:443 ← barry-far
- 911ms vless/reality SG 66.90.116.135:443 ← barabama
- 921ms vless/reality SG 66.90.116.135:443 ← barabama
- 1153ms vless/reality SG 5.34.177.164:443 ← barry-far
- 3872ms vless/reality HK 8.217.1.203:8443 ← passionsu-hk
- 4615ms vless/reality HK 82.24.145.31:443 ← barabama
- 4623ms vless/reality HK 82.24.145.31:443 ← barabama
- 7455ms vless/reality JP 31.76.91.98:443 ← 4n0nymou3
- 975ms vless/reality IN in.smrtai.top:443 ← barabama
- 1001ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 700ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 634ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 546ms trojan/tls JP 94.177.131.173:443 ← barabama
- 565ms trojan/tls JP 94.177.131.173:443 ← barabama
- 628ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 982ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 801ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 541ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 706ms vless/ws-tls OTHER s4.ir-learn.com:443 ← alirewa-sub1
- 951ms vless/ws-tls OTHER s4.ir-learn.com:443 ← pattn-verified
- 911ms ss/ss JP 84.247.155.196:443 ← 4n0nymou3
- 758ms hysteria2/hy2 HK 202.146.222.29:443 ← 4n0nymou3
- 785ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 693ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 691ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 853ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 709ms vmess/tls JP 82.47.148.26:1270 ← pattn-verified
- 657ms vmess/tls JP 163.8.44.17:1270 ← matin-all
- 1104ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 588ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 593ms vmess/plain JP 161.33.20.255:8880 ← matin-all
- 770ms vmess/plain JP 172.111.146.64:80 ← 4n0nymou3
- 1007ms vmess/plain HK 38.55.96.246:2082 ← ghafas-all-plain
- 423ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 422ms ss/ss JP 8.209.196.11:5555 ← 4n0nymou3
- 600ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 1092ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1027ms ss/ss JP 8.216.17.52:5555 ← openproxylist
- 2054ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 778ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 859ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1097ms trojan/tls HK 152.175.12.244:55619 ← passionsu-hk
- 563ms vmess/plain HK dog-hk.kunlun01dns.com:21041 ← matin-all
- 171ms ss/ss HK 151.242.20.9:19999 ← 4n0nymou3
- 417ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 420ms ss/ss HK 151.247.88.9:19999 ← 4n0nymou3
- 439ms ss/ss HK 151.247.78.9:19999 ← 4n0nymou3
- 559ms hysteria2/hy2 JP 8.209.253.145:16888 ← ghafas-all-plain
- 929ms hysteria2/hy2 SG zaobasg.890718.xyz:16435 ← ghafas-all-plain
- 3040ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 2512ms trojan/ws-tls OTHER 172.67.155.224:443 ← morpheusadam-best
