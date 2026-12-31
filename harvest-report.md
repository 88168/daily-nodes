# 节点收割报告

- 时间：2026-12-31 06:13 UTC
- TCP 预筛存活：7976 个进池；sing-box 真测通过：1189/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 139, 1: 195, 2: 3346, 3: 4429}；TCP 存活分层：{0: 117, 1: 161, 2: 2731, 3: 3631}
- 未知地区 Reality：geo 前 2177 -> geo 后 66
- 真测候选分层：{0: 79, 1: 69, 2: 1275, 3: 577}；通过分层：{0: 60, 1: 58, 2: 830, 3: 241}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 79, 2: 69, 3: 15, 4: 1260, 5: 577}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 27, 1: 13, 3: 40}；QX 专用 300 个（含 reality+ws 1 个），分层 {0: 28, 1: 33, 2: 149, 3: 90}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 535 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 115，Google+AI 105（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 52, 'trojan': 4, 'hysteria2': 6, 'vmess': 8, 'ss': 10}
- 传输：{'reality': 40, 'tls': 8, 'ws-tls': 11, 'hy2': 6, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 38, 'HK': 11, 'TW': 6, 'SG': 9, 'KR': 3, 'IE': 2, 'OTHER': 8, 'LV': 1, 'BE': 1, 'RO': 1}（近大陆 HK/TW/JP/SG/KR/MO=67，亚洲其它=0，未知 OTHER=8，远地区=0）
- 协议×地区：{('vless', 'JP'): 21, ('vless', 'HK'): 7, ('vless', 'TW'): 3, ('vless', 'SG'): 7, ('vless', 'KR'): 3, ('trojan', 'SG'): 2, ('vless', 'IE'): 2, ('vless', 'OTHER'): 7, ('hysteria2', 'HK'): 3, ('hysteria2', 'TW'): 2, ('vless', 'LV'): 1, ('trojan', 'BE'): 1, ('trojan', 'OTHER'): 1, ('vless', 'RO'): 1, ('hysteria2', 'JP'): 1, ('vmess', 'JP'): 6, ('vmess', 'HK'): 1, ('vmess', 'TW'): 1, ('ss', 'JP'): 10}
- 延迟 ms：min 213 / median 460 / max 2048

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 294 | 294 |  |
| morpheusadam-best | 1806 | 800 |  |
| pattn-verified | 10275 | 800 |  |
| barry-far | 8128 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 7 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 85 |  |
| patterniha | 27 | 23 |  |
| tgparse-mixed | 7557 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 11924 | 800 |  |
| ermaozi | 385 | 228 |  |
| peasoft | 336 | 27 |  |
| node-sub-zixf | 1557 | 800 |  |
| free-nodes | 18 | 14 |  |
| passionsu-cn | 16 | 16 |  |
| passionsu-jp | 11 | 3 |  |
| passionsu-sg | 7 | 5 |  |
| alirewa-sub1 | 100 | 84 |  |
| iboxz-mix | 345 | 267 |  |
| shaoyouvip | 14 | 12 |  |
| wlget | 21 | 19 |  |
| mhdi-mix | 1759 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 98 |  |
| iboxz-vless | 220 | 0 |  |
| passionsu-hk | 6 | 6 |  |
| passionsu-tw | 2 | 2 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3948 | 800 |  |
| 4n0nymou3 | 2766 | 800 |  |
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

- 326ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 355ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 408ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 331ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 325ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 328ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 333ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 336ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 344ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 370ms vless/reality JP 103.137.215.121:443 ← morpheusadam-best
- 359ms vless/reality JP node2.565651.xyz:443 ← pattn-verified
- 361ms vless/reality JP 96.62.214.20:443 ← barabama
- 452ms vless/reality HK 42.200.230.114:443 ← pattn-verified
- 355ms vless/reality JP node2.565651.xyz:443 ← ghafas-all-plain
- 460ms vless/reality HK 181.215.18.22:443 ← 4n0nymou3
- 454ms vless/reality HK 42.200.230.114:443 ← morpheusadam-best
- 369ms vless/reality JP 129.225.216.246:2053 ← pattn-verified
- 347ms vless/reality JP 129.225.216.246:2053 ← tgparse-mixed
- 966ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 413ms vless/reality JP node2.565651.xyz:22 ← barry-far
- 213ms vless/reality HK 157.254.25.25:52014 ← pattn-verified
- 350ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 357ms vless/reality JP 129.225.187.42:20000 ← pattn-verified
- 760ms vless/reality HK 103.238.227.211:21001 ← pattn-verified
- 763ms vless/reality HK 103.238.227.211:21002 ← pattn-verified
- 1531ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 1576ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 480ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 527ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 542ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 549ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 560ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 508ms vless/reality TW 35.236.181.93:443 ← pattn-verified
- 521ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 529ms vless/reality SG 38.127.216.82:443 ← pattn-verified
- 530ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 662ms vless/reality KR 11a3aet.al1.safetunn.shop:443 ← iboxz-mix
- 613ms vless/reality KR 89.19.49.175:443 ← 4n0nymou3
- 839ms vless/reality SG 46.250.231.137:443 ← barry-far
- 436ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 519ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 886ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 487ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← matin-all
- 932ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 678ms vless/ws-tls IE 34.255.236.200:443 ← 4n0nymou3
- 961ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 857ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← matin-all
- 1216ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← matin-all
- 877ms vless/tls OTHER mainest.avecenturio.com:443 ← ghafas-all-plain
- 1518ms vless/tls OTHER v5p.sabermusic.ir:443 ← mhdi-mix
- 536ms hysteria2/hy2 HK 202.146.222.29:443 ← morpheusadam-best
- 495ms hysteria2/hy2 HK 202.146.222.54:443 ← 4n0nymou3
- 446ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 507ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 795ms trojan/tls SG 86.38.247.109:2087 ← ghafas-all-plain
- 1081ms vless/ws-tls LV 31.76.104.19:2083 ← node-sub-zixf
- 689ms trojan/tls BE 13.143.171.36:8443 ← ghafas-all-plain
- 779ms trojan/tls OTHER be1.vpnjantit.com:8443 ← ghafas-all-plain
- 1082ms vless/ws-tls RO 192.109.10.152:8443 ← ghafas-all-plain
- 386ms hysteria2/hy2 JP 129.225.181.46:8443 ← 4n0nymou3
- 659ms hysteria2/hy2 HK fre.guren1.me:8443 ← ghafas-all-plain
- 448ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 2048ms vmess/ws-tls HK ven.spread-dev.com:8566 ← passionsu-hk
- 510ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 358ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 388ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 330ms vmess/plain JP 8.211.163.140:80 ← matin-all
- 351ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 346ms vmess/plain JP 172.111.146.64:80 ← 4n0nymou3
- 244ms ss/ss JP 47.74.18.249:5555 ← ermaozi
- 226ms ss/ss JP 8.216.14.14:5555 ← ghafas-all-plain
- 273ms ss/ss JP 8.216.18.170:5555 ← ghafas-all-plain
- 222ms ss/ss JP 8.216.9.42:5555 ← openproxylist
- 236ms ss/ss JP 8.216.15.30:5555 ← openproxylist
- 237ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 242ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 253ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 271ms ss/ss JP 8.211.130.59:5555 ← openproxylist
- 234ms ss/ss JP 8.216.9.190:5555 ← node-sub-zixf
- 777ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
