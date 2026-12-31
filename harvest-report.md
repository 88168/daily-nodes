# 节点收割报告

- 时间：2026-12-31 21:22 UTC
- TCP 预筛存活：8013 个进池；sing-box 真测通过：1157/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 139, 1: 192, 2: 3308, 3: 4502}；TCP 存活分层：{0: 113, 1: 163, 2: 2721, 3: 3683}
- 未知地区 Reality：geo 前 2082 -> geo 后 66
- 真测候选分层：{0: 76, 1: 102, 2: 1248, 3: 574}；通过分层：{0: 51, 1: 94, 2: 789, 3: 223}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 76, 2: 102, 3: 15, 4: 1233, 5: 574}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 21, 3: 38}；QX 专用 297 个（含 reality+ws 1 个），分层 {0: 22, 1: 39, 2: 165, 3: 71}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 548 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 118 海外经节点测）：Google 108，Google+AI 99（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 46, 'trojan': 6, 'vmess': 7, 'hysteria2': 11, 'ss': 10}
- 传输：{'reality': 42, 'tls': 9, 'ws-tls': 3, 'plain': 5, 'hy2': 11, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 32, 'HK': 12, 'SG': 13, 'TW': 11, 'KR': 6, 'OTHER': 4, 'LV': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=74，亚洲其它=0，未知 OTHER=4，远地区=0）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'HK'): 7, ('vless', 'SG'): 8, ('vless', 'TW'): 8, ('vless', 'KR'): 5, ('trojan', 'SG'): 2, ('vless', 'OTHER'): 3, ('vmess', 'JP'): 7, ('hysteria2', 'HK'): 4, ('hysteria2', 'TW'): 2, ('hysteria2', 'SG'): 3, ('vless', 'LV'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'JP'): 1, ('trojan', 'TW'): 1, ('ss', 'JP'): 10, ('trojan', 'HK'): 1, ('hysteria2', 'KR'): 1}
- 延迟 ms：min 216 / median 482 / max 2120

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 1845 | 800 |  |
| pattn-verified | 11396 | 800 |  |
| barry-far | 8017 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 7 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 100 |  |
| patterniha | 12 | 10 |  |
| tgparse-mixed | 7472 | 800 |  |
| lemonnova-nodes | 5 | 4 |  |
| free18 | 4 | 3 |  |
| barabama | 8055 | 800 |  |
| ermaozi | 386 | 235 |  |
| peasoft | 331 | 19 |  |
| node-sub-zixf | 1506 | 800 |  |
| free-nodes | 20 | 15 |  |
| passionsu-cn | 5 | 4 |  |
| passionsu-jp | 10 | 1 |  |
| passionsu-sg | 6 | 4 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 348 | 285 |  |
| shaoyouvip | 12 | 11 |  |
| wlget | 7 | 6 |  |
| mhdi-mix | 1860 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 98 |  |
| iboxz-vless | 223 | 0 |  |
| passionsu-hk | 3 | 3 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3951 | 800 |  |
| 4n0nymou3 | 2140 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 1 | 0 |  |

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

- 317ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 319ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 319ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 296ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 318ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 308ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 329ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 309ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 318ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 394ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 468ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 506ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 445ms vless/reality HK 42.200.230.114:443 ← morpheusadam-best
- 715ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 1533ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 343ms vless/reality JP 129.225.216.246:2053 ← pattn-verified
- 234ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 551ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 512ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 772ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 776ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 533ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 455ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 502ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 505ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 419ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 423ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 456ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 558ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 480ms vless/reality KR 82.41.188.158:443 ← pattn-verified
- 489ms vless/reality KR 89.19.49.175:443 ← pattn-verified
- 497ms vless/reality SG 206.206.78.36:443 ← pattn-verified
- 501ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 505ms vless/reality KR 82.41.188.205:443 ← pattn-verified
- 506ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 622ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 544ms vless/reality SG 46.250.231.137:443 ← pattn-verified
- 749ms vless/reality KR 11a3aet.al1.safetunn.shop:443 ← iboxz-mix
- 600ms vless/reality TW 35.229.169.241:443 ← barry-far
- 743ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 493ms vless/reality TW b6d31f8a209c-4175-43e9-a2c8-9f601d73be54.2745918063.top:443 ← ghafas-all-plain
- 416ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 493ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 639ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 811ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 862ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 216ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 807ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 514ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 527ms hysteria2/hy2 HK 202.146.222.54:443 ← 4n0nymou3
- 464ms hysteria2/hy2 HK 24.233.8.109:443 ← 4n0nymou3
- 420ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 583ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 552ms hysteria2/hy2 SG c4f4c444-tmkao0-tnnrly-g43g.sg7.hyhuawei.com:443 ← ghafas-all-plain
- 947ms vless/ws-tls LV 31.76.104.19:2083 ← node-sub-zixf
- 687ms trojan/tls BE 13.143.171.36:8443 ← ghafas-all-plain
- 596ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 359ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 497ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 482ms vmess/tls JP 82.47.148.17:1270 ← barabama
- 692ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 336ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 239ms vmess/plain JP 7gqt4-g01.jp04-3771-vm0.entry.fr0307a.art:444 ← peasoft
- 346ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 314ms vmess/plain JP 8.211.163.140:80 ← matin-all
- 216ms ss/ss JP 8.216.16.102:5555 ← ermaozi
- 217ms ss/ss JP 8.216.9.42:5555 ← ermaozi
- 222ms ss/ss JP 8.216.9.190:5555 ← node-sub-zixf
- 220ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 230ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 308ms ss/ss JP 47.74.17.125:5555 ← openproxylist
- 332ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 333ms ss/ss JP 8.216.14.14:5555 ← openproxylist
- 352ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 354ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 471ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 2120ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 447ms hysteria2/hy2 KR 193.122.106.29:20000 ← ghafas-all-plain
- 593ms hysteria2/hy2 SG 149.104.3.16:43474 ← ghafas-all-plain
- 807ms hysteria2/hy2 SG 168.138.161.153:16435 ← ghafas-all-plain
