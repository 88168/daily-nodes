# 节点收割报告

- 时间：2027-01-02 06:02 UTC
- TCP 预筛存活：8054 个进池；sing-box 真测通过：1163/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 184, 1: 183, 2: 2977, 3: 4838}；TCP 存活分层：{0: 152, 1: 146, 2: 2406, 3: 3915}
- 未知地区 Reality：geo 前 2043 -> geo 后 53
- 真测候选分层：{0: 105, 1: 42, 2: 1277, 3: 576}；通过分层：{0: 85, 1: 33, 2: 868, 3: 177}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 105, 2: 42, 3: 12, 4: 1265, 5: 576}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 36, 1: 4, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 45, 1: 29, 2: 136, 3: 90}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 588 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 125 海外经节点测）：Google 121，Google+AI 104（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 53, 'trojan': 4, 'vmess': 9, 'hysteria2': 4, 'ss': 10}
- 传输：{'reality': 40, 'tls': 9, 'ws-tls': 12, 'plain': 5, 'hy2': 4, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 40, 'HK': 16, 'TW': 7, 'SG': 2, 'OTHER': 11, 'KZ': 1, 'CZ': 1, 'EE': 1, 'BE': 1}（近大陆 HK/TW/JP/SG/KR/MO=65，亚洲其它=0，未知 OTHER=11，远地区=0）
- 协议×地区：{('vless', 'JP'): 24, ('vless', 'HK'): 12, ('vless', 'TW'): 4, ('trojan', 'SG'): 1, ('vless', 'OTHER'): 10, ('vmess', 'JP'): 4, ('vless', 'KZ'): 1, ('hysteria2', 'HK'): 1, ('hysteria2', 'TW'): 1, ('vmess', 'SG'): 1, ('vless', 'CZ'): 1, ('vless', 'EE'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'JP'): 2, ('vmess', 'HK'): 3, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 191 / median 486 / max 2419

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 295 | 295 |  |
| morpheusadam-best | 1241 | 800 |  |
| pattn-verified | 12052 | 800 |  |
| barry-far | 7074 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 10 | 9 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 112 |  |
| patterniha | 21 | 15 |  |
| tgparse-mixed | 5264 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 8852 | 800 |  |
| ermaozi | 384 | 250 |  |
| peasoft | 341 | 58 |  |
| node-sub-zixf | 1563 | 800 |  |
| free-nodes | 20 | 16 |  |
| passionsu-cn | 11 | 11 |  |
| passionsu-jp | 22 | 4 |  |
| passionsu-sg | 5 | 3 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 337 | 258 |  |
| shaoyouvip | 18 | 18 |  |
| wlget | 45 | 45 |  |
| mhdi-mix | 1695 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 97 |  |
| iboxz-vless | 225 | 0 |  |
| passionsu-hk | 3 | 2 |  |
| passionsu-tw | 3 | 3 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3953 | 800 |  |
| 4n0nymou3 | 1702 | 800 |  |
| danhu-fproxies | 0 | 0 | HTTP Error 404: Not Found |
| share-daily | 1 | 1 |  |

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

- 398ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 403ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 408ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 410ms vless/reality JP 158.101.151.157:443 ← morpheusadam-lite
- 436ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 464ms vless/reality JP 96.62.214.20:443 ← pattn-verified
- 386ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 391ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 398ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 399ms vless/reality JP 129.203.128.199:443 ← pattn-verified
- 399ms vless/reality JP 129.203.128.199:443 ← pattn-verified
- 399ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 400ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 493ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 469ms vless/reality JP node2.565651.xyz:443 ← barabama
- 536ms vless/reality HK 39.109.101.59:443 ← pattn-verified
- 548ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 551ms vless/reality HK 209.9.201.184:443 ← pattn-verified
- 432ms vless/reality JP node2.565651.xyz:443 ← node-sub-zixf
- 579ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 1234ms vless/reality HK 103.38.83.82:443 ← pattn-verified
- 1468ms vless/reality JP 45.192.207.238:443 ← barry-far
- 1806ms vless/reality HK 8.210.92.38:443 ← pattn-verified
- 788ms vless/reality JP 217.156.49.65:443 ← ghafas-all-plain
- 2419ms vless/reality JP 38.174.216.225:443 ← pattn-verified
- 423ms vless/reality JP 129.225.216.246:2053 ← pattn-verified
- 430ms vless/reality JP node1.565651.xyz:2053 ← barabama
- 552ms vless/reality HK 39.109.101.59:8443 ← passionsu-hk
- 556ms vless/reality HK 8.217.1.203:8443 ← barry-far
- 396ms vless/reality JP 35.213.73.162:8443 ← 4n0nymou3
- 588ms vless/reality HK 16.106.48.199:2053 ← 4n0nymou3
- 401ms vless/reality JP 43.167.222.161:8443 ← tgparse-mixed
- 191ms vless/reality HK 157.254.25.25:52014 ← barabama
- 733ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 847ms vless/reality HK 103.238.227.211:21002 ← morpheusadam-best
- 851ms vless/reality HK 103.238.227.211:21001 ← morpheusadam-best
- 530ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 553ms vless/reality TW ercefigyhlynzpzaax.ffssslsonline.buzz:443 ← pattn-verified
- 575ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 516ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 599ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 531ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 624ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 433ms vless/ws-tls OTHER aws27-a0b2.ir-learn.com:443 ← morpheusadam-best
- 377ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← morpheusadam-best
- 724ms vless/ws-tls OTHER cdn.id.supercell.com:443 ← alirewa-sub1
- 613ms vless/ws-tls OTHER leviko-de2771.shopingggg.ir:443 ← tgparse-mixed
- 567ms vless/ws-tls OTHER help1.digikala-aparat-zula.com:443 ← tgparse-mixed
- 695ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← tgparse-mixed
- 376ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 612ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1317ms vless/tls KZ 5.180.52.135:443 ← node-sub-zixf
- 573ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 498ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 2414ms vmess/ws-tls SG sg2.spread-dev.com:8443 ← matin-all
- 622ms vless/ws-tls CZ 153.76.190.31:2083 ← shaoyouvip
- 517ms vless/ws-tls EE 141.0.187.228:2083 ← 4n0nymou3
- 486ms trojan/tls BE 13.143.171.36:8443 ← morpheusadam-best
- 633ms trojan/tls OTHER be1.vpnjantit.com:8443 ← 4n0nymou3
- 807ms vless/tls OTHER sw3.abyssguard.online:8443 ← matin-all
- 416ms hysteria2/hy2 JP 129.225.181.46:8443 ← ghafas-all-plain
- 343ms vmess/tls HK 157.254.25.8:1270 ← morpheusadam-best
- 1039ms vmess/ws-tls HK ven.spread-dev.com:8566 ← 4n0nymou3
- 434ms vmess/tls TW 136.176.200.8:1270 ← passionsu-tw
- 870ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 421ms vmess/plain JP 168.138.43.75:80 ← matin-all
- 554ms vmess/plain HK 47.86.198.75:80 ← matin-all
- 414ms vmess/plain JP 129.225.213.140:2095 ← ghafas-all-plain
- 287ms ss/ss JP 8.216.15.55:5555 ← passionsu-jp
- 367ms ss/ss JP jp.sth-outline.giize.com:1081 ← mhdi-mix
- 268ms ss/ss JP 8.209.245.25:5555 ← ermaozi
- 281ms ss/ss JP 47.91.18.202:5555 ← passionsu-jp
- 269ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 271ms ss/ss JP 8.216.16.102:5555 ← openproxylist
- 276ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 289ms ss/ss JP 8.216.7.10:6666 ← openproxylist
- 294ms ss/ss JP 8.216.14.14:5555 ← openproxylist
- 263ms ss/ss JP 8.216.4.146:5555 ← 4n0nymou3
- 423ms vmess/plain JP 129.225.236.29:26965 ← node-sub-zixf
- 406ms hysteria2/hy2 JP 13.159.19.63:49307 ← shaoyouvip
