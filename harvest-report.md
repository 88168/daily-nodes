# 节点收割报告

- 时间：2026-12-26 21:46 UTC
- TCP 预筛存活：8207 个进池；sing-box 真测通过：1261/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 150, 1: 162, 2: 3274, 3: 4696}；TCP 存活分层：{0: 128, 1: 153, 2: 2722, 3: 3936}
- 未知地区 Reality：geo 前 2196 -> geo 后 76
- 真测候选分层：{0: 75, 1: 100, 2: 1244, 3: 581}；通过分层：{0: 66, 1: 95, 2: 867, 3: 233}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 75, 2: 100, 3: 26, 4: 1218, 5: 581}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 17, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 25, 1: 32, 2: 138, 3: 105}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 373 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 121 海外经节点测）：Google 117，Google+AI 112（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 63, 'trojan': 8, 'vmess': 8, 'hysteria2': 1}
- 传输：{'reality': 40, 'tls': 11, 'ws-tls': 24, 'hy2': 1, 'plain': 4}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 26, 'HK': 5, 'SG': 18, 'KR': 5, 'TW': 3, 'ID': 1, 'OTHER': 18, 'IE': 3, 'KZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=57，亚洲其它=1，未知 OTHER=18，远地区=0）
- 协议×地区：{('vless', 'JP'): 19, ('vless', 'HK'): 5, ('vless', 'SG'): 13, ('vless', 'KR'): 5, ('vless', 'TW'): 1, ('trojan', 'SG'): 5, ('vless', 'ID'): 1, ('vless', 'OTHER'): 16, ('vless', 'IE'): 3, ('vmess', 'KZ'): 1, ('vmess', 'OTHER'): 1, ('hysteria2', 'TW'): 1, ('trojan', 'JP'): 2, ('vmess', 'JP'): 5, ('vmess', 'TW'): 1, ('trojan', 'OTHER'): 1}
- 延迟 ms：min 368 / median 811 / max 6262

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 270 | 270 |  |
| morpheusadam-best | 1529 | 800 |  |
| pattn-verified | 9887 | 800 |  |
| barry-far | 8188 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 18 | 15 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 132 |  |
| patterniha | 54 | 48 |  |
| tgparse-mixed | 7592 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 6599 | 800 |  |
| ermaozi | 420 | 257 |  |
| peasoft | 362 | 67 |  |
| node-sub-zixf | 1460 | 800 |  |
| free-nodes | 61 | 35 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 7 | 1 |  |
| passionsu-sg | 15 | 15 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 341 | 261 |  |
| shaoyouvip | 30 | 24 |  |
| wlget | 1 | 1 |  |
| mhdi-mix | 1820 | 800 |  |
| alirewa-sub2 | 100 | 100 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 219 | 0 |  |
| passionsu-hk | 1 | 0 |  |
| passionsu-tw | 0 | 0 |  |
| passionsu-kr | 1 | 1 |  |
| matin-all | 3957 | 800 |  |
| 4n0nymou3 | 1518 | 800 |  |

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

- 528ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 536ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 568ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 534ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 540ms vless/reality JP 158.101.151.157:443 ← morpheusadam-best
- 538ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 539ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 564ms vless/reality JP 88.216.193.204:443 ← pattn-verified
- 666ms vless/reality JP fuji.etherhub.cc:443 ← pattn-verified
- 673ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 676ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 709ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 821ms vless/reality HK 82.24.145.119:443 ← pattn-verified
- 868ms vless/reality HK 181.215.18.22:443 ← barry-far
- 773ms vless/reality HK 8.217.1.203:8443 ← pattn-verified
- 945ms vless/reality JP b6g339s9e.szf-797q4z0thq1j-node.552213.xyz:2105 ← ghafas-all-plain
- 830ms vless/reality JP hbbwlgc7e.szf-797q4z0thq1j-node.552213.xyz:2105 ← ghafas-all-plain
- 615ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 956ms vless/reality JP jp.075661.xyz:46935 ← pattn-verified
- 839ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1443ms vless/reality JP 177.3.88.104:46977 ← pattn-verified
- 833ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 3234ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 828ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 839ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 746ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 854ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 809ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 846ms vless/reality SG 142.249.63.51:443 ← pattn-verified
- 846ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 849ms vless/reality SG 140.245.113.33:443 ← pattn-verified
- 849ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 798ms vless/reality KR 89.19.49.175:443 ← barry-far
- 852ms vless/reality SG 38.127.216.82:443 ← barry-far
- 943ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 878ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1452ms vless/reality KR c739cet.pl6.hopnode.icu:443 ← barry-far
- 2311ms vless/reality KR b555a3t.de17.dunmore.icu:443 ← pattn-verified
- 732ms vless/reality TW 136.176.200.7:52014 ← pattn-verified
- 1099ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 826ms vless/tls HK 154.64.249.76:443 ← barry-far
- 775ms vless/ws-tls SG www.garmin.com:443 ← passionsu-sg
- 821ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 795ms trojan/tls SG 43.156.36.253:443 ← morpheusadam-best
- 1101ms trojan/tls SG 34.142.148.208:443 ← node-sub-zixf
- 895ms vless/tls ID 23.27.98.35:443 ← node-sub-zixf
- 368ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← alirewa-sub1
- 501ms vless/ws-tls OTHER www.hltv.org:443 ← alirewa-sub1
- 552ms vless/ws-tls IE 63.33.112.153:443 ← iboxz-mix
- 561ms vless/ws-tls OTHER aws23-5f99.ir-learn.com:443 ← alirewa-sub1
- 581ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← alirewa-sub1
- 784ms vless/ws-tls OTHER aws37-7f78.ir-learn.com:443 ← alirewa-sub1
- 501ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← matin-all
- 905ms vless/ws-tls OTHER aws32-6220.ir-learn.com:443 ← alirewa-sub1
- 950ms vless/ws-tls OTHER aws28-0cb6.ir-learn.com:443 ← alirewa-sub1
- 700ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← ghafas-all-plain
- 633ms vless/ws-tls IE 52.210.159.34:443 ← ghafas-all-plain
- 736ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← ghafas-all-plain
- 1096ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← alirewa-sub1
- 781ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← matin-all
- 594ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← ghafas-all-plain
- 917ms vless/ws-tls IE 40.180.36.153:443 ← 4n0nymou3
- 780ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← ghafas-all-plain
- 1343ms vmess/ws-tls KZ 89.44.193.52:443 ← matin-all
- 1160ms vmess/ws-tls OTHER guanwang.awsno.com:443 ← ghafas-all-plain
- 914ms hysteria2/hy2 TW vpn-tw-002.fastervpn.world:443 ← ghafas-all-plain
- 526ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 1359ms vless/ws-tls SG news.zoom.us:2096 ← passionsu-sg
- 811ms trojan/tls SG 86.38.247.109:2087 ← morpheusadam-best
- 629ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 633ms vmess/tls TW 136.176.200.8:1270 ← barabama
- 529ms vmess/plain JP 168.110.63.247:8081 ← passionsu-jp
- 554ms vmess/plain JP 168.138.43.75:80 ← iboxz-mix
- 556ms vmess/plain JP 161.33.20.255:8880 ← node-sub-zixf
- 611ms vmess/plain JP 126.25.69.241:2082 ← ghafas-all-plain
- 1508ms trojan/tls JP 144.48.80.235:20003 ← ghafas-all-plain
- 1493ms trojan/tls SG 45.129.228.124:20003 ← ghafas-all-plain
- 4102ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← ghafas-all-plain
- 5086ms vless/ws-tls OTHER voucherportal.cleanfoodshop.org:443 ← ghafas-all-plain
- 6262ms vless/ws-tls OTHER cdn.dobrotogether.fun:443 ← ghafas-all-plain
