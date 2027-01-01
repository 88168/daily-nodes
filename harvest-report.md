# 节点收割报告

- 时间：2027-01-01 06:47 UTC
- TCP 预筛存活：8017 个进池；sing-box 真测通过：1168/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 129, 1: 195, 2: 2936, 3: 4904}；TCP 存活分层：{0: 101, 1: 166, 2: 2406, 3: 4045}
- 未知地区 Reality：geo 前 1944 -> geo 后 69
- 真测候选分层：{0: 65, 1: 109, 2: 1252, 3: 574}；通过分层：{0: 54, 1: 102, 2: 828, 3: 184}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 65, 2: 109, 3: 21, 4: 1231, 5: 574}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 26, 1: 14, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 27, 1: 43, 2: 144, 3: 86}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 558 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 108，Google+AI 96（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 49, 'trojan': 4, 'vmess': 8, 'hysteria2': 9, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 9, 'tls': 7, 'plain': 5, 'hy2': 9, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 36, 'HK': 14, 'KR': 4, 'SG': 8, 'TW': 8, 'OTHER': 6, 'LV': 2, 'AR': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=70，亚洲其它=0，未知 OTHER=6，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 8, ('vless', 'KR'): 4, ('vless', 'SG'): 5, ('vless', 'TW'): 5, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 5, ('vmess', 'JP'): 5, ('hysteria2', 'HK'): 4, ('hysteria2', 'TW'): 2, ('hysteria2', 'SG'): 1, ('vmess', 'SG'): 1, ('vless', 'LV'): 2, ('vless', 'AR'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'JP'): 2, ('vmess', 'HK'): 2, ('trojan', 'TW'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 97 / median 548 / max 1605

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 977 | 681 |  |
| pattn-verified | 11396 | 800 |  |
| barry-far | 7307 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 92 |  |
| patterniha | 12 | 10 |  |
| tgparse-mixed | 6726 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 8055 | 800 |  |
| ermaozi | 387 | 231 |  |
| peasoft | 356 | 103 |  |
| node-sub-zixf | 1506 | 800 |  |
| free-nodes | 19 | 16 |  |
| passionsu-cn | 5 | 4 |  |
| passionsu-jp | 10 | 3 |  |
| passionsu-sg | 8 | 6 |  |
| alirewa-sub1 | 100 | 84 |  |
| iboxz-mix | 345 | 265 |  |
| shaoyouvip | 16 | 16 |  |
| wlget | 50 | 45 |  |
| mhdi-mix | 1744 | 800 |  |
| alirewa-sub2 | 100 | 98 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 235 | 0 |  |
| passionsu-hk | 2 | 2 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 3 | 3 |  |
| matin-all | 3956 | 800 |  |
| 4n0nymou3 | 2208 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 7 | 5 |  |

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

- 415ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 417ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 428ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 442ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 426ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 416ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 419ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 419ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 422ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 442ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 527ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 462ms vless/reality JP 45.143.234.187:443 ← passionsu-jp
- 575ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 625ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 447ms vless/reality JP 45.143.234.187:443 ← ermaozi
- 762ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 533ms vless/reality JP node2.565651.xyz:443 ← 4n0nymou3
- 1605ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 1098ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 97ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 507ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 563ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 435ms vless/reality JP 82.41.50.104:20057 ← barabama
- 480ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 925ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 929ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 387ms vless/reality KR 82.41.188.158:443 ← pattn-verified
- 655ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 583ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 628ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 636ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 547ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 548ms vless/reality KR 43.202.192.75:443 ← passionsu-kr
- 655ms vless/reality SG 163.128.98.104:443 ← morpheusadam-best
- 641ms vless/reality SG sg-sg-003.superfast-vpn.com:443 ← passionsu-sg
- 653ms vless/reality SG 18.136.202.250:443 ← passionsu-sg
- 680ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 1501ms vless/reality KR 11a3aet.al1.safetunn.shop:443 ← iboxz-mix
- 671ms vless/reality TW 35.229.169.241:443 ← barry-far
- 492ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 618ms vless/ws-tls JP 35.78.169.69:443 ← passionsu-jp
- 687ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 625ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 729ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 460ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 617ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1456ms vless/ws-tls OTHER leviko-se0632.shopingggg.ir:443 ← matin-all
- 654ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 563ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 555ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 666ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 683ms hysteria2/hy2 SG c4f4c444-tmkao0-tnnrly-g43g.sg7.hyhuawei.com:443 ← ghafas-all-plain
- 1172ms vmess/ws-tls SG sg2.spread-dev.com:8443 ← passionsu-sg
- 690ms vless/ws-tls LV 31.76.104.19:2083 ← node-sub-zixf
- 663ms vless/ws-tls AR 48.102.236.10:2083 ← wlget
- 439ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 1083ms vless/ws-tls OTHER 3h-kazakhstan1.09vpn.com:8443 ← alirewa-sub3
- 507ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 456ms hysteria2/hy2 JP 129.225.181.46:8443 ← morpheusadam-best
- 201ms vmess/tls HK 157.254.25.8:1270 ← 4n0nymou3
- 598ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 844ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 548ms vmess/plain HK 47.86.198.75:80 ← passionsu-hk
- 440ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 442ms vmess/plain JP 8.211.163.140:80 ← matin-all
- 469ms vmess/plain JP 172.111.146.64:80 ← matin-all
- 309ms ss/ss JP 8.216.6.19:5555 ← ermaozi
- 288ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 290ms ss/ss JP 8.216.9.217:5555 ← ermaozi
- 286ms ss/ss JP 8.216.9.190:5555 ← node-sub-zixf
- 280ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 286ms ss/ss JP 8.209.249.190:5555 ← openproxylist
- 288ms ss/ss JP 8.216.7.10:6666 ← openproxylist
- 288ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 289ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 290ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 1242ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 1090ms vless/ws-tls LV 185.126.66.96:24450 ← iboxz-mix
- 555ms hysteria2/hy2 JP 156.231.116.252:10646 ← ermaozi
- 548ms hysteria2/hy2 HK 31.57.248.176:50160 ← morpheusadam-best
