# 节点收割报告

- 时间：2027-01-02 13:37 UTC
- TCP 预筛存活：8050 个进池；sing-box 真测通过：1194/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 194, 1: 168, 2: 2781, 3: 5051}；TCP 存活分层：{0: 164, 1: 132, 2: 2256, 3: 4097}
- 未知地区 Reality：geo 前 1821 -> geo 后 55
- 真测候选分层：{0: 115, 1: 94, 2: 1215, 3: 576}；通过分层：{0: 95, 1: 81, 2: 828, 3: 190}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 115, 2: 94, 3: 14, 4: 1201, 5: 576}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 36, 1: 4, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 51, 1: 32, 2: 127, 3: 90}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 599 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 126 海外经节点测）：Google 120，Google+AI 106（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 56, 'trojan': 4, 'vmess': 9, 'hysteria2': 1, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 16, 'tls': 8, 'plain': 5, 'hy2': 1, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 37, 'HK': 16, 'TW': 7, 'SG': 2, 'OTHER': 15, 'IE': 1, 'BE': 1, 'EE': 1}（近大陆 HK/TW/JP/SG/KR/MO=62，亚洲其它=0，未知 OTHER=15，远地区=0）
- 协议×地区：{('vless', 'JP'): 23, ('vless', 'HK'): 14, ('vless', 'TW'): 4, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 13, ('vless', 'IE'): 1, ('vmess', 'JP'): 4, ('vmess', 'OTHER'): 1, ('hysteria2', 'TW'): 1, ('vmess', 'SG'): 1, ('trojan', 'BE'): 1, ('vless', 'EE'): 1, ('trojan', 'OTHER'): 1, ('vmess', 'HK'): 2, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 47 / median 526 / max 2690

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 296 | 296 |  |
| morpheusadam-best | 1270 | 800 |  |
| pattn-verified | 12386 | 800 |  |
| barry-far | 5846 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 6 | 3 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 126 | 85 |  |
| patterniha | 21 | 14 |  |
| tgparse-mixed | 5264 | 800 |  |
| lemonnova-nodes | 17 | 15 |  |
| free18 | 4 | 3 |  |
| barabama | 9605 | 800 |  |
| ermaozi | 395 | 262 |  |
| peasoft | 294 | 67 |  |
| node-sub-zixf | 1562 | 800 |  |
| free-nodes | 20 | 15 |  |
| passionsu-cn | 22 | 22 |  |
| passionsu-jp | 22 | 5 |  |
| passionsu-sg | 5 | 3 |  |
| alirewa-sub1 | 100 | 89 |  |
| iboxz-mix | 331 | 261 |  |
| shaoyouvip | 2 | 1 |  |
| wlget | 3 | 3 |  |
| mhdi-mix | 1623 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 95 |  |
| iboxz-vless | 226 | 0 |  |
| passionsu-hk | 3 | 2 |  |
| passionsu-tw | 3 | 3 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3951 | 800 |  |
| 4n0nymou3 | 1756 | 800 |  |
| danhu-fproxies | 0 | 0 | HTTP Error 404: Not Found |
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

- 482ms vless/reality JP 129.203.128.199:443 ← pattn-verified
- 485ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 524ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 523ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 483ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 490ms vless/reality JP 116.206.93.33:443 ← morpheusadam-best
- 471ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 492ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 527ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 526ms vless/reality JP node2.565651.xyz:443 ← barabama
- 633ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 672ms vless/reality HK 39.109.101.59:443 ← pattn-verified
- 488ms vless/reality JP 35.213.73.162:443 ← pattn-verified
- 490ms vless/reality JP 161.33.59.19:443 ← pattn-verified
- 475ms vless/reality JP 54.150.156.5:443 ← ermaozi
- 797ms vless/reality HK 103.38.83.82:443 ← pattn-verified
- 544ms vless/reality JP 45.130.166.125:443 ← ermaozi
- 659ms vless/reality HK 82.24.145.26:443 ← pattn-verified
- 862ms vless/reality JP 217.156.49.65:443 ← pattn-verified
- 1650ms vless/reality HK 209.9.201.184:443 ← pattn-verified
- 963ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 1394ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 1133ms vless/reality JP 34.104.131.103:443 ← ermaozi
- 487ms vless/reality JP 35.213.73.162:8443 ← pattn-verified
- 649ms vless/reality HK 39.109.101.59:8443 ← passionsu-hk
- 491ms vless/reality JP 129.225.216.246:2053 ← barry-far
- 495ms vless/reality JP 43.167.222.161:8443 ← barry-far
- 639ms vless/reality HK 8.217.1.203:8443 ← barry-far
- 677ms vless/reality JP node1.565651.xyz:2053 ← barabama
- 650ms vless/reality HK 16.106.48.199:2053 ← 4n0nymou3
- 554ms vless/reality JP node2.565651.xyz:22 ← barabama
- 47ms vless/reality HK 157.254.25.25:52014 ← barabama
- 598ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 941ms vless/reality HK 103.238.227.211:21002 ← morpheusadam-best
- 945ms vless/reality HK 103.238.227.211:21001 ← morpheusadam-best
- 2690ms vless/reality JP 38.174.216.225:443 ← barry-far
- 575ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 641ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 1212ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 565ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1664ms vless/ws-tls HK nova28.cf.090227.xyz:443 ← ermaozi
- 701ms trojan/tls SG 45.135.228.80:443 ← node-sub-zixf
- 169ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← morpheusadam-lite
- 575ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 593ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 472ms vless/ws-tls OTHER aws27-a0b2.ir-learn.com:443 ← morpheusadam-best
- 523ms vless/ws-tls OTHER cdn.id.supercell.com:443 ← alirewa-sub1
- 270ms vless/ws-tls OTHER aws21-d83b.ir-learn.com:443 ← tgparse-mixed
- 419ms vless/ws-tls OTHER help1.digikala-aparat-zula.com:443 ← tgparse-mixed
- 639ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← tgparse-mixed
- 457ms vless/ws-tls OTHER adheres-scruple.quick-cdn.net:443 ← tgparse-mixed
- 479ms vless/ws-tls IE 34.255.236.200:443 ← tgparse-mixed
- 684ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← tgparse-mixed
- 490ms vless/ws-tls OTHER joyfuller-altruists.quick-cdn.net:443 ← tgparse-mixed
- 329ms vmess/plain JP 116.206.92.180:443 ← matin-all
- 636ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1231ms vmess/ws-tls OTHER guanwang.awsno.com:443 ← matin-all
- 580ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 1349ms vmess/ws-tls SG sg2.spread-dev.com:8443 ← ghafas-all-plain
- 498ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 1863ms vless/ws-tls EE 141.0.187.228:2083 ← passionsu-cn
- 673ms vless/tls OTHER sw3.abyssguard.online:8443 ← matin-all
- 474ms trojan/tls OTHER be1.vpnjantit.com:8443 ← 4n0nymou3
- 117ms vmess/tls HK 157.254.25.8:1270 ← morpheusadam-best
- 504ms vmess/tls TW 136.176.200.8:1270 ← passionsu-tw
- 1028ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 545ms vmess/plain JP 129.225.213.140:2095 ← ghafas-all-plain
- 636ms vmess/plain HK 47.86.198.75:80 ← matin-all
- 476ms vmess/plain JP 8.211.163.140:80 ← matin-all
- 484ms vmess/plain JP 161.33.20.255:8880 ← 4n0nymou3
- 313ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 365ms ss/ss JP 8.216.14.94:5555 ← ermaozi
- 320ms ss/ss JP 8.211.130.59:5555 ← ermaozi
- 323ms ss/ss JP 8.216.9.154:5555 ← ermaozi
- 317ms ss/ss JP 47.91.18.202:5555 ← passionsu-jp
- 319ms ss/ss JP 8.216.15.55:5555 ← passionsu-jp
- 320ms ss/ss JP 8.216.18.139:5555 ← passionsu-jp
- 359ms ss/ss JP 47.74.18.249:5555 ← ermaozi
- 421ms ss/ss JP jp.sth-outline.giize.com:1081 ← mhdi-mix
- 377ms ss/ss JP 8.216.18.170:5555 ← ermaozi
