# 节点收割报告

- 时间：2026-12-25 06:55 UTC
- TCP 预筛存活：8118 个进池；sing-box 真测通过：1220/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 60, 2: 2696, 3: 5448}；TCP 存活分层：{0: 51, 1: 49, 2: 2172, 3: 4449}
- 未知地区 Reality：geo 前 1685 -> geo 后 81
- 真测候选分层：{0: 43, 1: 47, 2: 1329, 3: 581}；通过分层：{0: 36, 1: 45, 2: 945, 3: 194}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 43, 2: 47, 3: 14, 4: 1315, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 18, 1: 13, 2: 9, 3: 40}；QX 专用 293 个（含 reality+ws 2 个），分层 {0: 20, 1: 13, 2: 178, 3: 82}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 302 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 118，Google+AI 116（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 60, 'trojan': 6, 'vmess': 7, 'ss': 4, 'hysteria2': 3}
- 传输：{'reality': 40, 'ws-tls': 19, 'tls': 9, 'plain': 5, 'ss': 4, 'hy2': 3}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 27, 'SG': 13, 'KR': 2, 'TW': 6, 'TH': 1, 'IN': 1, 'LT': 3, 'AL': 1, 'LV': 1, 'BG': 1, 'NE': 1, 'HK': 3, 'MY': 1, 'OTHER': 17, 'IE': 2}（近大陆 HK/TW/JP/SG/KR/MO=51，亚洲其它=3，未知 OTHER=17，远地区=0）
- 协议×地区：{('vless', 'JP'): 17, ('vless', 'SG'): 10, ('vless', 'KR'): 2, ('vless', 'TW'): 1, ('vless', 'TH'): 1, ('vless', 'IN'): 1, ('vless', 'LT'): 3, ('vless', 'AL'): 1, ('vless', 'LV'): 1, ('vless', 'BG'): 1, ('vless', 'NE'): 1, ('vless', 'HK'): 3, ('trojan', 'SG'): 3, ('trojan', 'MY'): 1, ('vless', 'OTHER'): 16, ('vless', 'IE'): 2, ('trojan', 'OTHER'): 1, ('vmess', 'JP'): 5, ('ss', 'JP'): 4, ('hysteria2', 'TW'): 3, ('trojan', 'JP'): 1, ('vmess', 'TW'): 2}
- 延迟 ms：min 223 / median 731 / max 7675

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 276 | 276 |  |
| morpheusadam-best | 1267 | 800 |  |
| pattn-verified | 888 | 790 |  |
| barry-far | 8221 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 9 | 9 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 47 |  |
| patterniha | 57 | 55 |  |
| tgparse-mixed | 7639 | 800 |  |
| lemonnova-nodes | 2 | 2 |  |
| free18 | 4 | 3 |  |
| barabama | 3901 | 800 |  |
| ermaozi | 412 | 216 |  |
| peasoft | 363 | 85 |  |
| node-sub-zixf | 1525 | 800 |  |
| free-nodes | 61 | 34 |  |
| passionsu-cn | 37 | 33 |  |
| passionsu-jp | 22 | 4 |  |
| passionsu-sg | 19 | 11 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 341 | 249 |  |
| shaoyouvip | 28 | 28 |  |
| wlget | 6 | 4 |  |
| mhdi-mix | 1788 | 800 |  |
| alirewa-sub2 | 100 | 97 |  |
| alirewa-sub3 | 100 | 98 |  |
| iboxz-vless | 221 | 0 |  |
| passionsu-hk | 2 | 0 |  |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 3 | 3 |  |
| matin-all | 3972 | 800 |  |
| 4n0nymou3 | 1627 | 800 |  |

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

- 611ms vless/reality JP 38.207.136.179:443 ← morpheusadam-lite
- 618ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 621ms vless/reality JP 23.175.24.80:443 ← pattn-verified
- 679ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 567ms vless/reality JP 88.216.193.204:443 ← barabama
- 567ms vless/reality JP 38.207.136.179:443 ← barabama
- 572ms vless/reality JP 158.101.151.157:443 ← barabama
- 574ms vless/reality JP 158.101.151.157:443 ← barabama
- 583ms vless/reality JP 116.206.93.33:443 ← barabama
- 584ms vless/reality JP 116.206.93.33:443 ← barabama
- 567ms vless/reality JP 88.216.193.165:443 ← passionsu-jp
- 619ms vless/reality JP 103.137.215.121:443 ← barabama
- 1355ms vless/reality JP 104.192.82.17:443 ← tgparse-mixed
- 710ms vless/reality JP 82.47.148.16:52014 ← barabama
- 1917ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 1891ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 978ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 1045ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 1028ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 822ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 825ms vless/reality SG 203.27.106.51:443 ← barry-far
- 939ms vless/reality KR 203.227.191.97:443 ← barry-far
- 978ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 1004ms vless/reality SG 163.128.98.245:443 ← node-sub-zixf
- 1150ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 1612ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 726ms vless/reality TW 136.176.200.7:52014 ← barabama
- 1093ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1354ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 7675ms vless/reality JP 107.148.1.42:443 ← tgparse-mixed
- 1088ms vless/reality TH 119.59.98.52:443 ← node-sub-zixf
- 1071ms vless/reality IN 178.212.35.198:443 ← barry-far
- 605ms vless/reality LT 84.32.215.40:443 ← pattn-verified
- 549ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 672ms vless/reality LV 72.56.53.26:443 ← pattn-verified
- 593ms vless/reality LT 84.32.215.27:443 ← ermaozi
- 859ms vless/reality BG 195.123.226.21:443 ← pattn-verified
- 625ms vless/reality LT 93.115.24.245:443 ← barry-far
- 731ms vless/reality NE 196.196.148.85:443 ← morpheusadam-best
- 4627ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 1175ms vless/ws-tls HK icook.hk:443 ← pattn-verified
- 1347ms vless/ws-tls HK www.price.com.hk:443 ← tgparse-mixed
- 886ms trojan/tls SG 45.135.228.80:443 ← pattn-verified
- 821ms trojan/tls SG 43.156.36.253:443 ← morpheusadam-best
- 928ms trojan/tls MY 47.250.84.25:443 ← ghafas-all-plain
- 223ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← alirewa-sub1
- 229ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 601ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← pattn-verified
- 522ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← pattn-verified
- 540ms vless/ws-tls IE 52.210.159.34:443 ← pattn-verified
- 547ms vless/ws-tls IE 63.33.112.153:443 ← pattn-verified
- 552ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← pattn-verified
- 550ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← iboxz-mix
- 467ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 535ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 740ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 836ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← pattn-verified
- 889ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← pattn-verified
- 599ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← matin-all
- 1108ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 1138ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← alirewa-sub1
- 1603ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← pattn-verified
- 418ms vmess/plain JP 116.206.92.180:443 ← 4n0nymou3
- 753ms vless/tls OTHER app.streamru19.net:443 ← ghafas-all-plain
- 854ms vless/tls OTHER prsv.space.done.s-keno.ru:443 ← matin-all
- 902ms ss/ss JP 84.247.155.196:443 ← morpheusadam-best
- 714ms hysteria2/hy2 TW 160.187.100.109:443 ← morpheusadam-lite
- 744ms hysteria2/hy2 TW 103.115.109.49:443 ← 4n0nymou3
- 748ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 1588ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 658ms vmess/tls TW 136.176.200.17:1270 ← node-sub-zixf
- 666ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 582ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 604ms vmess/plain JP 168.110.63.247:8081 ← 4n0nymou3
- 639ms vmess/plain JP 168.138.43.75:80 ← 4n0nymou3
- 580ms vmess/plain JP 172.111.146.64:80 ← ghafas-all-plain
- 435ms ss/ss JP 8.216.18.167:5555 ← ermaozi
- 1495ms trojan/tls SG 45.129.228.124:20003 ← morpheusadam-best
- 418ms ss/ss JP 149.88.103.207:19999 ← passionsu-jp
- 3461ms ss/ss JP 8.209.249.190:5555 ← openproxylist
