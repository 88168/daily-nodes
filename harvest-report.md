# 节点收割报告

- 时间：2026-12-27 05:39 UTC
- TCP 预筛存活：8281 个进池；sing-box 真测通过：1222/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 191, 1: 147, 2: 3292, 3: 4787}；TCP 存活分层：{0: 162, 1: 138, 2: 2753, 3: 3977}
- 未知地区 Reality：geo 前 2118 -> geo 后 78
- 真测候选分层：{0: 78, 1: 95, 2: 1247, 3: 580}；通过分层：{0: 73, 1: 91, 2: 857, 3: 201}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 78, 2: 95, 3: 18, 4: 1229, 5: 580}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 32, 1: 8, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 34, 1: 30, 2: 137, 3: 99}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 392 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 125 海外经节点测）：Google 120，Google+AI 108（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 60, 'trojan': 5, 'hysteria2': 4, 'vmess': 6, 'ss': 5}
- 传输：{'reality': 40, 'tls': 8, 'ws-tls': 18, 'plain': 5, 'hy2': 4, 'ss': 5}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 31, 'HK': 12, 'SG': 10, 'KR': 3, 'TW': 7, 'OTHER': 15, 'IE': 2}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=0，未知 OTHER=15，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 11, ('vless', 'SG'): 7, ('vless', 'KR'): 2, ('vless', 'TW'): 2, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 14, ('vless', 'IE'): 2, ('hysteria2', 'TW'): 4, ('vmess', 'HK'): 1, ('vmess', 'TW'): 1, ('vmess', 'JP'): 3, ('ss', 'JP'): 5, ('trojan', 'KR'): 1, ('trojan', 'JP'): 1, ('vmess', 'OTHER'): 1}
- 延迟 ms：min 162 / median 706 / max 8125

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 265 | 265 |  |
| morpheusadam-best | 1574 | 800 |  |
| pattn-verified | 8469 | 800 |  |
| barry-far | 8200 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 20 | 20 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 131 |  |
| patterniha | 54 | 48 |  |
| tgparse-mixed | 7629 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6599 | 800 |  |
| ermaozi | 426 | 261 |  |
| peasoft | 359 | 99 |  |
| node-sub-zixf | 1538 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 15 | 0 |  |
| passionsu-sg | 14 | 12 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 343 | 269 |  |
| shaoyouvip | 32 | 28 |  |
| wlget | 7 | 7 |  |
| mhdi-mix | 1812 | 800 |  |
| alirewa-sub2 | 100 | 99 |  |
| alirewa-sub3 | 100 | 100 |  |
| iboxz-vless | 226 | 0 |  |
| passionsu-hk | 4 | 4 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 3949 | 800 |  |
| 4n0nymou3 | 1569 | 800 |  |
| danhu-fproxies | 25 | 25 |  |
| share-daily | 52 | 49 |  |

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

- 451ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 440ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 449ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 450ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 450ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 451ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 454ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 457ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 898ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 636ms vless/reality HK 181.215.18.22:443 ← pattn-verified
- 643ms vless/reality HK 181.215.18.22:443 ← barry-far
- 934ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 1367ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 776ms vless/reality JP 23.175.24.78:443 ← 4n0nymou3
- 1413ms vless/reality HK fuen7vxne.szf-797q4z0thq1j-node.552213.xyz:6105 ← node-sub-zixf
- 886ms vless/reality HK 2kw6uan7e.szf-797q4z0thq1j-node.552213.xyz:1105 ← tgparse-mixed
- 434ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 462ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 466ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 622ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 610ms vless/reality HK 187.54.52.254:15670 ← pattn-verified
- 746ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 466ms vless/reality JP 82.41.50.104:20057 ← 4n0nymou3
- 467ms vless/reality JP 82.41.50.104:20057 ← tgparse-mixed
- 907ms vless/reality HK 103.238.227.211:21004 ← passionsu-hk
- 920ms vless/reality HK 103.238.227.211:21003 ← passionsu-hk
- 3215ms vless/reality JP 172.81.96.32:443 ← ermaozi
- 753ms vless/reality SG 163.128.98.104:443 ← morpheusadam-best
- 757ms vless/reality SG 163.128.98.245:443 ← morpheusadam-best
- 3862ms vless/reality JP 172.81.96.32:443 ← barry-far
- 732ms vless/reality SG 142.249.63.51:443 ← node-sub-zixf
- 869ms vless/reality KR 89.19.49.175:443 ← barry-far
- 1032ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1535ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← barry-far
- 624ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 8125ms vless/reality JP 107.148.1.49:443 ← ermaozi
- 7625ms vless/reality JP 107.148.1.49:443 ← barry-far
- 6433ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← pattn-verified
- 5992ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 4228ms vless/reality TW 130.94.36.68:443 ← pattn-verified
- 688ms trojan/tls SG 45.135.228.80:443 ← morpheusadam-best
- 695ms trojan/tls SG 43.156.36.253:443 ← morpheusadam-best
- 162ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 431ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 396ms vless/ws-tls OTHER aws17-c3e7.ir-learn.com:443 ← alirewa-sub1
- 706ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 419ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← alirewa-sub1
- 735ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 736ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 743ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← alirewa-sub1
- 839ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 893ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 936ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 651ms vless/ws-tls IE 52.210.159.34:443 ← ghafas-all-plain
- 718ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← matin-all
- 672ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← ghafas-all-plain
- 905ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← matin-all
- 735ms vless/plain SG 213.35.126.38:443 ← passionsu-sg
- 743ms vless/plain SG 158.178.233.216:443 ← node-sub-zixf
- 603ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 582ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 619ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 714ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 719ms vless/tls OTHER arubcheck2.footballfantasyforum.com:8443 ← peasoft
- 356ms vmess/tls HK 157.254.25.8:1270 ← passionsu-hk
- 558ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 442ms vmess/plain JP 168.110.63.247:8081 ← node-sub-zixf
- 515ms vmess/plain JP 126.25.69.241:2082 ← node-sub-zixf
- 518ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 342ms ss/ss JP 8.216.17.189:5555 ← openproxylist
- 340ms ss/ss JP 8.216.6.223:5555 ← openproxylist
- 405ms ss/ss JP jp.sth-outline.giize.com:1081 ← ghafas-all-plain
- 346ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 340ms ss/ss JP 8.216.15.55:5555 ← 4n0nymou3
- 779ms hysteria2/hy2 TW 151.242.189.247:2443 ← ghafas-all-plain
- 653ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 2654ms trojan/tls KR 43.200.1.210:443 ← tgparse-mixed
- 2709ms trojan/tls JP 193.123.160.109:8443 ← tgparse-mixed
- 4331ms vmess/ws-tls OTHER cf.0sm.com:443 ← matin-all
- 7415ms vless/ws-tls SG news.zoom.us:2096 ← passionsu-sg
