# 节点收割报告

- 时间：2026-12-29 23:32 UTC
- TCP 预筛存活：8210 个进池；sing-box 真测通过：1136/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 64, 1: 97, 2: 3358, 3: 4816}；TCP 存活分层：{0: 56, 1: 87, 2: 2747, 3: 3972}
- 未知地区 Reality：geo 前 2224 -> geo 后 2224
- 真测候选分层：{0: 48, 1: 15, 2: 1357, 3: 580}；通过分层：{0: 43, 1: 13, 2: 869, 3: 211}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 48, 1: 1354, 2: 15, 3: 3, 5: 580}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 22, 1: 10, 2: 8, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 23, 1: 10, 2: 185, 3: 82}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 516 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 116，Google+AI 104（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 48, 'trojan': 8, 'vmess': 8, 'ss': 10, 'hysteria2': 6}
- 传输：{'reality': 40, 'ws-tls': 11, 'tls': 8, 'ss': 10, 'hy2': 6, 'plain': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 36, 'HK': 10, 'KR': 5, 'SG': 7, 'TW': 5, 'IN': 1, 'OTHER': 16}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=1，未知 OTHER=16，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 6, ('vless', 'KR'): 4, ('vless', 'SG'): 4, ('vless', 'TW'): 3, ('vless', 'IN'): 1, ('vless', 'OTHER'): 12, ('trojan', 'SG'): 2, ('trojan', 'KR'): 1, ('trojan', 'OTHER'): 2, ('vmess', 'OTHER'): 2, ('ss', 'JP'): 10, ('hysteria2', 'HK'): 3, ('hysteria2', 'SG'): 1, ('trojan', 'JP'): 2, ('hysteria2', 'JP'): 2, ('vmess', 'JP'): 4, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'HK'): 1}
- 延迟 ms：min 43 / median 408 / max 2955

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 295 | 295 |  |
| morpheusadam-best | 1595 | 800 |  |
| pattn-verified | 9549 | 800 |  |
| barry-far | 8565 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 5 | 4 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 124 |  |
| patterniha | 42 | 39 |  |
| tgparse-mixed | 7999 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 10933 | 800 |  |
| ermaozi | 449 | 279 |  |
| peasoft | 366 | 78 |  |
| node-sub-zixf | 1635 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 9 | 9 |  |
| passionsu-jp | 20 | 5 |  |
| passionsu-sg | 9 | 7 |  |
| alirewa-sub1 | 100 | 89 |  |
| iboxz-mix | 335 | 279 |  |
| shaoyouvip | 20 | 19 |  |
| wlget | 20 | 17 |  |
| mhdi-mix | 1908 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 98 |  |
| iboxz-vless | 216 | 0 |  |
| passionsu-hk | 1 | 1 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3949 | 800 |  |
| 4n0nymou3 | 2678 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 0 | 0 |  |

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

- 356ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 456ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 384ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 330ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 353ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 357ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 371ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 341ms vless/reality JP 116.206.93.33:443 ← barabama
- 403ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 315ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 413ms vless/reality JP 23.175.24.62:443 ← barry-far
- 467ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 465ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 238ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 383ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 388ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 292ms vless/reality JP 82.41.50.104:20057 ← barabama
- 369ms vless/reality JP 129.225.187.42:20000 ← barry-far
- 602ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← pattn-verified
- 863ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 864ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 2955ms vless/reality JP 176.12.79.55:443 ← barabama
- 501ms vless/reality KR 89.19.49.175:443 ← pattn-verified
- 745ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 601ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 729ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 491ms vless/reality TW 35.236.181.93:443 ← barry-far
- 709ms vless/reality KR 45.86.61.133:443 ← barry-far
- 601ms vless/reality TW 130.94.36.68:443 ← 4n0nymou3
- 378ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1039ms vless/reality SG 146.235.18.14:47776 ← pattn-verified
- 1055ms vless/reality SG sg.075661.xyz:47776 ← pattn-verified
- 759ms vless/reality IN 103.227.210.196:443 ← barabama
- 97ms vless/reality OTHER 23.238.110.6:443 ← morpheusadam-lite
- 110ms vless/reality OTHER 195.123.240.202:443 ← barry-far
- 43ms vless/reality OTHER 15.204.73.189:443 ← node-sub-zixf
- 191ms vless/reality OTHER 195.211.98.43:443 ← barry-far
- 569ms vless/reality OTHER de2.lalibobi.online:443 ← alirewa-sub1
- 299ms vless/reality OTHER 45.144.112.55:443 ← barry-far
- 237ms vless/reality OTHER 154.40.137.87:443 ← node-sub-zixf
- 885ms vless/ws-tls JP 172.67.217.240:443 ← pattn-verified
- 685ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 581ms trojan/tls KR 43.200.1.210:443 ← ghafas-all-plain
- 1510ms vless/ws-tls SG 104.19.0.1:443 ← tgparse-mixed
- 235ms vless/ws-tls OTHER 44.227.253.200:443 ← node-sub-zixf
- 656ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 669ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 560ms trojan/ws-tls OTHER 172.67.155.224:443 ← morpheusadam-best
- 664ms vless/ws-tls OTHER 34.255.236.200:443 ← ghafas-all-plain
- 1469ms vless/ws-tls OTHER 188.114.96.3:443 ← node-sub-zixf
- 1009ms trojan/ws-tls OTHER 104.21.13.111:443 ← morpheusadam-best
- 1423ms vmess/ws-tls OTHER 172.66.203.67:443 ← matin-all
- 1778ms vmess/ws-tls OTHER 104.17.135.117:443 ← matin-all
- 273ms ss/ss JP 43.130.226.85:443 ← iboxz-mix
- 526ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 671ms hysteria2/hy2 SG 66.90.116.144:443 ← ghafas-all-plain
- 321ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 366ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 641ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 389ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 584ms hysteria2/hy2 HK fre.guren1.me:8443 ← ghafas-all-plain
- 408ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 399ms vmess/tls TW 136.176.200.8:1270 ← ghafas-all-plain
- 697ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 363ms vmess/plain JP 168.138.43.75:80 ← node-sub-zixf
- 525ms vmess/plain HK 47.86.198.75:80 ← peasoft
- 308ms vmess/plain JP 161.33.20.255:8880 ← 4n0nymou3
- 342ms vmess/plain JP 172.111.146.64:80 ← 4n0nymou3
- 238ms ss/ss JP 8.209.245.25:5555 ← ermaozi
- 243ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 237ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 253ms ss/ss JP 8.209.249.190:5555 ← openproxylist
- 263ms ss/ss JP 8.216.17.189:5555 ← openproxylist
- 275ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 282ms ss/ss JP 8.216.9.42:5555 ← openproxylist
- 289ms ss/ss JP 8.209.221.90:5555 ← openproxylist
- 235ms ss/ss JP 8.209.249.205:5555 ← 4n0nymou3
- 608ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 350ms vless/plain JP 140.245.91.236:52923 ← passionsu-jp
- 527ms hysteria2/hy2 JP 156.231.116.252:10646 ← ghafas-all-plain
