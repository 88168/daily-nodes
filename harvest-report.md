# 节点收割报告

- 时间：2026-12-23 04:05 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：669/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 66, 1: 74, 2: 2219, 3: 3641}；TCP 存活分层：{0: 54, 1: 62, 2: 1750, 3: 2745}
- 未知地区 Reality：geo 前 1730 -> geo 后 71
- 真测候选分层：{0: 46, 1: 21, 2: 783, 3: 350}；通过分层：{0: 31, 1: 19, 2: 500, 3: 119}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 46, 2: 21, 3: 13, 4: 770, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 12, 2: 9, 3: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 20, 1: 12, 2: 8, 3: 40}
- 协议：{'vless': 52, 'trojan': 13, 'vmess': 6, 'ss': 9}
- 传输：{'reality': 40, 'ws-tls': 15, 'tls': 11, 'plain': 5, 'ss': 9}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 33, 'HK': 12, 'KR': 4, 'SG': 16, 'IN': 2, 'GR': 1, 'AL': 1, 'RO': 1, 'NE': 1, 'BG': 1, 'EE': 2, 'OTHER': 4, 'CR': 1, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=66，亚洲其它=2，未知 OTHER=4，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 7, ('vless', 'KR'): 4, ('vless', 'SG'): 12, ('vless', 'IN'): 2, ('vless', 'GR'): 1, ('vless', 'AL'): 1, ('vless', 'RO'): 1, ('vless', 'NE'): 1, ('vless', 'BG'): 1, ('vless', 'EE'): 2, ('trojan', 'JP'): 2, ('trojan', 'HK'): 4, ('trojan', 'SG'): 3, ('trojan', 'OTHER'): 2, ('vless', 'OTHER'): 2, ('trojan', 'CR'): 1, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('ss', 'JP'): 8, ('vmess', 'HK'): 1, ('ss', 'SG'): 1}
- 延迟 ms：min 51 / median 877 / max 2167

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 12 | 12 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 115 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 313 |  |
| peasoft | 389 | 75 |  |
| node-sub-zixf | 1403 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 16 | 2 |  |
| passionsu-sg | 8 | 4 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 346 | 277 |  |
| shaoyouvip | 46 | 36 |  |
| wlget | 24 | 20 |  |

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

- 662ms vless/reality JP 38.207.136.179:443 ← barabama
- 665ms vless/reality JP 158.101.151.157:443 ← barabama
- 671ms vless/reality JP 103.137.215.121:443 ← barabama
- 675ms vless/reality JP 158.101.151.157:443 ← barabama
- 679ms vless/reality JP 103.137.215.121:443 ← barabama
- 695ms vless/reality JP 116.206.93.33:443 ← barabama
- 700ms vless/reality HK 82.24.145.119:443 ← barabama
- 657ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 659ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 676ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 997ms vless/reality HK 82.24.145.31:443 ← barabama
- 1239ms vless/reality HK 82.24.145.31:443 ← barabama
- 1671ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 698ms vless/reality JP 82.47.148.16:52014 ← barabama
- 692ms vless/reality JP 82.47.148.25:52014 ← barabama
- 1035ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1064ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1025ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1810ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← iboxz-mix
- 847ms vless/reality KR 8.220.198.29:443 ← barabama
- 865ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 952ms vless/reality SG 163.128.98.245:443 ← barry-far
- 933ms vless/reality KR 203.227.191.97:443 ← barabama
- 953ms vless/reality SG 66.90.116.78:443 ← barabama
- 1029ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1258ms vless/reality SG 140.245.113.33:443 ← barabama
- 1000ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1009ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1400ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1437ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1232ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 1008ms vless/reality IN in.smrtai.top:443 ← barabama
- 1083ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 562ms vless/reality GR 85.90.197.220:443 ← barry-far
- 603ms vless/reality AL 144.31.129.48:443 ← barry-far
- 579ms vless/reality RO 46.28.67.55:443 ← barabama
- 613ms vless/reality NE 196.196.148.85:443 ← barabama
- 611ms vless/reality BG 195.123.226.21:443 ← barry-far
- 835ms vless/reality EE 79.182.72.98:443 ← barry-far
- 820ms vless/reality EE 79.182.72.77:443 ← barabama
- 914ms vless/ws-tls JP 45.32.250.130:443 ← barabama
- 1225ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 1284ms vless/ws-tls HK 124.244.55.157:443 ← barabama
- 662ms trojan/tls JP 94.177.131.173:443 ← barabama
- 672ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 1200ms trojan/tls HK 185.14.47.138:443 ← barabama
- 1007ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 699ms trojan/tls HK hk1.sanfen001.pics:443 ← alirewa-sub1
- 1394ms vless/ws-tls SG 43.174.195.1:443 ← barabama
- 1742ms vless/ws-tls KR 123.111.169.70:443 ← barabama
- 908ms trojan/tls SG 45.135.228.80:443 ← barabama
- 691ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 243ms vless/ws-tls OTHER 104.18.41.157:443 ← morpheusadam-best
- 645ms trojan/ws-tls CR 190.93.246.83:443 ← morpheusadam-best
- 837ms vless/ws-tls OTHER 104.17.3.81:443 ← morpheusadam-best
- 1347ms trojan/ws-tls OTHER 172.67.155.224:443 ← morpheusadam-best
- 256ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-best
- 979ms trojan/tls SG 86.38.247.109:2087 ← barabama
- 1101ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 695ms vmess/tls JP 82.47.148.26:1270 ← barabama
- 705ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 1505ms vless/ws-tls SG 142.91.101.39:627 ← barabama
- 1080ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← barabama
- 664ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 703ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 1693ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 494ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 514ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 711ms ss/ss JP 8.216.17.86:6666 ← ghafas-all-plain
- 788ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1551ms ss/ss JP 47.74.17.125:5555 ← ermaozi
- 51ms vless/plain SG 104.26.13.31:8080 ← ermaozi
- 1559ms ss/ss JP 8.216.18.170:5555 ← openproxylist
- 2167ms ss/ss JP 8.216.17.189:5555 ← passionsu-cn
- 877ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 968ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1734ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1765ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
- 493ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 732ms ss/ss SG 149.88.107.47:19999 ← ermaozi
