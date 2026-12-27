# 节点收割报告

- 时间：2026-12-27 13:09 UTC
- TCP 预筛存活：8230 个进池；sing-box 真测通过：1195/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 145, 1: 150, 2: 3298, 3: 4845}；TCP 存活分层：{0: 101, 1: 138, 2: 2746, 3: 4039}
- 未知地区 Reality：geo 前 2108 -> geo 后 95
- 真测候选分层：{0: 58, 1: 98, 2: 1264, 3: 580}；通过分层：{0: 46, 1: 88, 2: 856, 3: 205}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 98, 3: 24, 4: 1240, 5: 580}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 19, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 23, 1: 29, 2: 152, 3: 96}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 405 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 119，Google+AI 108（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 59, 'trojan': 5, 'hysteria2': 3, 'vmess': 7, 'ss': 6}
- 传输：{'reality': 40, 'ws-tls': 17, 'tls': 9, 'hy2': 3, 'plain': 5, 'ss': 6}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 23, 'HK': 10, 'SG': 18, 'KR': 6, 'TW': 7, 'OTHER': 12, 'IE': 4}（近大陆 HK/TW/JP/SG/KR/MO=64，亚洲其它=0，未知 OTHER=12，远地区=0）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'HK'): 7, ('vless', 'SG'): 15, ('vless', 'KR'): 5, ('vless', 'TW'): 2, ('trojan', 'SG'): 3, ('trojan', 'KR'): 1, ('vless', 'OTHER'): 12, ('vless', 'IE'): 4, ('hysteria2', 'TW'): 3, ('vmess', 'HK'): 3, ('vmess', 'TW'): 1, ('trojan', 'TW'): 1, ('vmess', 'JP'): 3, ('ss', 'JP'): 6}
- 延迟 ms：min 211 / median 518 / max 2364

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 267 | 267 |  |
| morpheusadam-best | 1452 | 800 |  |
| pattn-verified | 7282 | 800 |  |
| barry-far | 8129 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 20 | 19 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 113 |  |
| patterniha | 54 | 51 |  |
| tgparse-mixed | 7561 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6537 | 800 |  |
| ermaozi | 419 | 250 |  |
| peasoft | 378 | 122 |  |
| node-sub-zixf | 1576 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 15 | 0 |  |
| passionsu-sg | 14 | 14 |  |
| alirewa-sub1 | 100 | 89 |  |
| iboxz-mix | 338 | 270 |  |
| shaoyouvip | 3 | 2 |  |
| wlget | 3 | 3 |  |
| mhdi-mix | 1825 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 227 | 0 |  |
| passionsu-hk | 4 | 3 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3954 | 800 |  |
| 4n0nymou3 | 917 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 52 | 46 |  |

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

- 306ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 309ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 332ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 305ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 339ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 307ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 336ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 355ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 371ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 483ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 307ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 693ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 354ms vless/reality JP 96.62.214.20:443 ← barry-far
- 742ms vless/reality HK 181.215.18.22:443 ← barry-far
- 340ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 345ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 368ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 477ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 511ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 782ms vless/reality HK 103.238.227.211:21004 ← pawdroid
- 787ms vless/reality HK 103.238.227.211:21003 ← passionsu-hk
- 517ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 527ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 628ms vless/reality SG 38.127.216.82:443 ← pattn-verified
- 535ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 536ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 551ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 518ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 547ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 563ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 512ms vless/reality SG 142.249.63.51:443 ← node-sub-zixf
- 575ms vless/reality KR 89.19.49.175:443 ← barry-far
- 548ms vless/reality KR 82.41.188.91:443 ← pattn-verified
- 902ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 1958ms vless/reality SG 5.34.177.164:443 ← barry-far
- 2138ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← barry-far
- 2050ms vless/reality KR 82.41.188.125:443 ← ghafas-all-plain
- 382ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 798ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 812ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 604ms vless/ws-tls SG www.hltv.org:443 ← passionsu-sg
- 493ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 1240ms vless/ws-tls SG cu.877774.xyz:443 ← passionsu-sg
- 502ms trojan/tls SG 43.156.36.253:443 ← tgparse-mixed
- 479ms trojan/tls KR 43.200.1.210:443 ← ghafas-all-plain
- 2364ms vless/tls SG 172.104.58.226:443 ← node-sub-zixf
- 297ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 578ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 611ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← alirewa-sub1
- 622ms vless/ws-tls OTHER aws17-c3e7.ir-learn.com:443 ← alirewa-sub1
- 835ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 893ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 489ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← 4n0nymou3
- 1379ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 1411ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 700ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← matin-all
- 771ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← 4n0nymou3
- 749ms vless/ws-tls IE 52.210.159.34:443 ← ghafas-all-plain
- 772ms vless/ws-tls IE 3.248.159.87:443 ← 4n0nymou3
- 776ms vless/ws-tls IE 54.77.118.105:443 ← 4n0nymou3
- 1429ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← matin-all
- 454ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 420ms hysteria2/hy2 TW 103.115.109.49:443 ← 4n0nymou3
- 450ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 656ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 844ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← iboxz-mix
- 472ms vmess/tls HK 157.254.25.8:1270 ← passionsu-hk
- 404ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 596ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 327ms vmess/plain JP 168.110.63.247:8081 ← node-sub-zixf
- 330ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 391ms vmess/plain JP 126.25.69.241:2082 ← matin-all
- 425ms vmess/plain HK 38.55.96.246:2082 ← 4n0nymou3
- 219ms ss/ss JP 8.216.6.19:5555 ← openproxylist
- 219ms ss/ss JP 8.216.18.167:5555 ← openproxylist
- 243ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 290ms ss/ss JP 8.209.245.25:5555 ← openproxylist
- 211ms ss/ss JP 8.216.16.102:5555 ← openproxylist
- 319ms ss/ss JP 8.216.14.14:5555 ← openproxylist
- 906ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
