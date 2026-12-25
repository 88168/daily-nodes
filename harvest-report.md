# 节点收割报告

- 时间：2026-12-25 10:25 UTC
- TCP 预筛存活：6427 个进池；sing-box 真测通过：1065/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 44, 1: 47, 2: 1386, 3: 5066}；TCP 存活分层：{0: 37, 1: 41, 2: 1072, 3: 4117}
- 未知地区 Reality：geo 前 1025 -> geo 后 43
- 真测候选分层：{0: 32, 1: 39, 2: 965, 3: 964}；通过分层：{0: 26, 1: 37, 2: 675, 3: 327}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 32, 2: 39, 3: 12, 4: 953, 5: 964}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 14, 1: 11, 2: 15, 3: 40}；QX 专用 267 个（含 reality+ws 2 个），分层 {0: 16, 1: 11, 2: 130, 3: 110}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 315 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 118，Google+AI 115（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 71, 'hysteria2': 1, 'vmess': 4, 'trojan': 4}
- 传输：{'reality': 40, 'ws-tls': 37, 'hy2': 1, 'tls': 2}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 14, 'KR': 2, 'SG': 8, 'TW': 4, 'IN': 1, 'TH': 1, 'LT': 2, 'EE': 2, 'NE': 2, 'BG': 1, 'AL': 1, 'GR': 1, 'IL': 1, 'US': 21, 'HK': 2, 'OTHER': 13, 'IE': 2, 'CA': 2}（近大陆 HK/TW/JP/SG/KR/MO=30，亚洲其它=2，未知 OTHER=13，远地区=23）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'KR'): 2, ('vless', 'SG'): 8, ('vless', 'TW'): 1, ('vless', 'IN'): 1, ('vless', 'TH'): 1, ('vless', 'LT'): 2, ('vless', 'EE'): 2, ('vless', 'NE'): 2, ('vless', 'BG'): 1, ('vless', 'AL'): 1, ('vless', 'GR'): 1, ('vless', 'IL'): 1, ('vless', 'US'): 15, ('vless', 'HK'): 2, ('vless', 'OTHER'): 13, ('vless', 'IE'): 2, ('vless', 'CA'): 2, ('hysteria2', 'TW'): 1, ('vmess', 'TW'): 2, ('trojan', 'US'): 4, ('vmess', 'US'): 2}
- 延迟 ms：min 51 / median 684 / max 8400

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| morpheusadam-best | 1267 | 800 |  |
| pattn-verified | 910 | 800 |  |
| barry-far | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| pawdroid-en | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| openproxylist | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| patterniha | 57 | 29 |  |
| tgparse-mixed | 7639 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| barabama | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| ermaozi | 412 | 331 |  |
| peasoft | 375 | 110 |  |
| node-sub-zixf | 1525 | 800 |  |
| free-nodes | 61 | 34 |  |
| passionsu-cn | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| passionsu-jp | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| passionsu-sg | 19 | 15 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 341 | 270 |  |
| shaoyouvip | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| wlget | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| mhdi-mix | 1839 | 800 |  |
| alirewa-sub2 | 100 | 97 |  |
| alirewa-sub3 | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| iboxz-vless | 221 | 0 |  |
| passionsu-hk | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 3 | 3 |  |
| matin-all | 3972 | 800 |  |
| 4n0nymou3 | 1494 | 800 |  |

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

- 461ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 462ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 481ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 503ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 463ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 491ms vless/reality JP 103.137.215.121:443 ← morpheusadam-best
- 487ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 488ms vless/reality JP 88.216.193.165:443 ← node-sub-zixf
- 596ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 479ms vless/reality JP 23.175.24.78:443 ← 4n0nymou3
- 1490ms vless/reality JP 31.76.91.98:443 ← 4n0nymou3
- 447ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 476ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 480ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 684ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 671ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 762ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 789ms vless/reality SG 203.27.106.51:443 ← node-sub-zixf
- 776ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 966ms vless/reality SG 163.128.98.245:443 ← node-sub-zixf
- 864ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 921ms vless/reality SG 163.128.99.186:443 ← tgparse-mixed
- 1215ms vless/reality SG 5.34.177.164:443 ← 4n0nymou3
- 612ms vless/reality TW 136.176.200.7:52014 ← node-sub-zixf
- 1055ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 1015ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 988ms vless/reality TH 119.59.98.52:443 ← node-sub-zixf
- 677ms vless/reality LT 84.32.215.27:443 ← ermaozi
- 680ms vless/reality LT 84.32.215.40:443 ← tgparse-mixed
- 840ms vless/reality EE 79.182.72.14:443 ← ermaozi
- 998ms vless/reality EE ad3b88t.se5.h1clayd.shop:443 ← alirewa-sub1
- 795ms vless/reality NE 196.196.148.85:443 ← morpheusadam-best
- 1322ms vless/reality BG 195.123.226.21:443 ← tgparse-mixed
- 827ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 770ms vless/reality GR 85.90.197.220:443 ← tgparse-mixed
- 1148ms vless/reality IL c3c488t.de27.hopnode.icu:443 ← tgparse-mixed
- 1314ms vless/reality NE 5889fet.es18.fenwould.pics:443 ← tgparse-mixed
- 236ms vless/reality US 47.253.226.114:443 ← pattn-verified
- 59ms vless/reality US 140.174.60.5:443 ← ermaozi
- 51ms vless/reality US 23.238.110.6:443 ← morpheusadam-best
- 369ms vless/ws-tls HK www.price.com.hk:443 ← tgparse-mixed
- 533ms vless/ws-tls HK icook.hk:443 ← tgparse-mixed
- 360ms vless/ws-tls OTHER aws18-b40e.ir-learn.com:443 ← alirewa-sub1
- 466ms vless/ws-tls OTHER aws52-f20e.ir-learn.com:443 ← alirewa-sub1
- 374ms vless/ws-tls OTHER aws36-dec3.ir-learn.com:443 ← alirewa-sub1
- 527ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 675ms vless/ws-tls IE 52.210.159.34:443 ← iboxz-mix
- 658ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← iboxz-mix
- 898ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← alirewa-sub1
- 843ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub2
- 966ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← alirewa-sub1
- 988ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← alirewa-sub1
- 1029ms vless/ws-tls OTHER aws20-a6b4.ir-learn.com:443 ← alirewa-sub1
- 804ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← 4n0nymou3
- 891ms vless/ws-tls IE 63.33.112.153:443 ← 4n0nymou3
- 935ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← 4n0nymou3
- 945ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← matin-all
- 408ms vless/ws-tls US aws26-31bb.ir-learn.com:443 ← morpheusadam-best
- 458ms vless/ws-tls US aws17-c3e7.ir-learn.com:443 ← morpheusadam-best
- 462ms vless/ws-tls US aws25-1c33.ir-learn.com:443 ← morpheusadam-best
- 470ms vless/ws-tls US aws48-a255.ir-learn.com:443 ← morpheusadam-best
- 390ms vless/ws-tls US aws30-0e86.ir-learn.com:443 ← morpheusadam-best
- 504ms vless/ws-tls CA 15.175.80.35:443 ← morpheusadam-best
- 432ms vless/ws-tls US 77.112.179.209:443 ← morpheusadam-best
- 592ms vless/ws-tls US aws21-d83b.ir-learn.com:443 ← morpheusadam-best
- 406ms vless/ws-tls US 3.19.178.72:443 ← morpheusadam-best
- 1917ms vless/ws-tls US 104.21.0.1:443 ← 4n0nymou3
- 2394ms vless/ws-tls US 104.21.34.106:443 ← node-sub-zixf
- 598ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 556ms vmess/tls TW 136.176.200.17:1270 ← node-sub-zixf
- 608ms vmess/tls TW 136.176.200.8:1270 ← node-sub-zixf
- 2573ms vless/ws-tls CA 188.114.98.0:443 ← pattn-verified
- 2945ms vless/ws-tls US 172.67.159.162:443 ← pattn-verified
- 3820ms trojan/ws-tls US 104.21.13.111:443 ← morpheusadam-best
- 4334ms trojan/ws-tls US 172.67.155.224:443 ← morpheusadam-best
- 4777ms vmess/ws-tls US 104.21.7.133:443 ← mhdi-mix
- 4913ms trojan/ws-tls US proxy.csctvawtfagent.com:443 ← ghafas-all-plain
- 4949ms vmess/ws-tls US 104.27.0.1:443 ← mhdi-mix
- 6787ms trojan/ws-tls US 188.114.99.0:443 ← pattn-verified
- 8400ms vless/ws-tls US 104.19.0.1:443 ← 4n0nymou3
