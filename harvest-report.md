# 节点收割报告

- 时间：2026-12-23 02:34 UTC
- TCP 预筛存活：5886 个进池；sing-box 真测通过：657/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 63, 1: 72, 2: 2166, 3: 3695}；TCP 存活分层：{0: 52, 1: 62, 2: 1753, 3: 2875}
- 未知地区 Reality：geo 前 1712 -> geo 后 63
- 真测候选分层：{0: 45, 1: 21, 2: 784, 3: 350}；通过分层：{0: 33, 1: 19, 2: 489, 3: 116}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 45, 2: 21, 3: 13, 4: 771, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 12, 2: 7, 3: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 22, 1: 12, 2: 6, 3: 40}
- 协议：{'vless': 54, 'trojan': 13, 'vmess': 5, 'ss': 8}
- 传输：{'reality': 40, 'ws-tls': 16, 'tls': 11, 'plain': 5, 'ss': 8}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 34, 'HK': 10, 'KR': 4, 'SG': 19, 'IN': 2, 'EE': 2, 'AL': 1, 'GR': 1, 'SK': 1, 'OTHER': 5, 'TW': 1}（近大陆 HK/TW/JP/SG/KR/MO=68，亚洲其它=2，未知 OTHER=5，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 7, ('vless', 'KR'): 4, ('vless', 'SG'): 14, ('vless', 'IN'): 2, ('vless', 'EE'): 2, ('vless', 'AL'): 1, ('vless', 'GR'): 1, ('vless', 'SK'): 1, ('trojan', 'JP'): 3, ('trojan', 'HK'): 3, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 2, ('trojan', 'OTHER'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('ss', 'JP'): 6, ('ss', 'SG'): 2}
- 延迟 ms：min 75 / median 709 / max 3182

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8597 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 3 | 1 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 116 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 315 |  |
| peasoft | 389 | 76 |  |
| node-sub-zixf | 1403 | 800 |  |
| free-nodes | 61 | 33 |  |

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

- 416ms vless/reality JP 38.207.136.179:443 ← barabama
- 427ms vless/reality JP 158.101.151.157:443 ← barabama
- 441ms vless/reality JP 158.101.151.157:443 ← barabama
- 416ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 540ms vless/reality JP 116.206.93.33:443 ← barabama
- 478ms vless/reality JP 103.137.215.121:443 ← barry-far
- 504ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 614ms vless/reality JP 103.137.215.121:443 ← barabama
- 494ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 478ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 947ms vless/reality HK 82.24.145.119:443 ← barabama
- 1353ms vless/reality HK 82.24.145.31:443 ← barabama
- 1516ms vless/reality HK 82.24.145.31:443 ← barabama
- 476ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 500ms vless/reality JP 82.47.148.25:52014 ← barabama
- 515ms vless/reality JP 82.47.148.7:52014 ← barabama
- 479ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 411ms vless/reality JP 82.41.50.104:20057 ← barabama
- 742ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1022ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 632ms vless/reality KR 8.220.198.29:443 ← barabama
- 709ms vless/reality SG 163.128.99.186:443 ← barry-far
- 728ms vless/reality SG 163.128.98.245:443 ← barry-far
- 710ms vless/reality SG 140.245.113.33:443 ← barabama
- 723ms vless/reality SG 66.90.116.78:443 ← barabama
- 697ms vless/reality SG 163.128.98.104:443 ← barry-far
- 733ms vless/reality SG 163.128.98.104:443 ← barry-far
- 867ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1046ms vless/reality KR 203.227.191.97:443 ← barabama
- 3182ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 1173ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1138ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 977ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 942ms vless/reality IN in.smrtai.top:443 ← barabama
- 890ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 687ms vless/reality EE 79.182.72.98:443 ← barry-far
- 685ms vless/reality EE 79.182.72.77:443 ← barabama
- 775ms vless/reality AL 144.31.129.48:443 ← barry-far
- 779ms vless/reality GR 85.90.197.220:443 ← barry-far
- 759ms vless/reality SK 196.245.153.104:443 ← barabama
- 687ms vless/ws-tls JP 45.32.250.130:443 ← barabama
- 825ms vless/ws-tls HK 124.244.55.157:443 ← barabama
- 410ms trojan/tls JP 94.177.131.173:443 ← barabama
- 917ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 429ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 800ms trojan/tls HK 185.14.47.138:443 ← barabama
- 825ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 901ms vless/ws-tls SG 209.97.163.209:443 ← barabama
- 1654ms vless/ws-tls KR 123.111.169.70:443 ← barabama
- 665ms trojan/tls SG 45.135.228.80:443 ← barabama
- 2026ms vless/ws-tls SG 43.174.195.1:443 ← barabama
- 166ms vless/ws-tls OTHER 104.18.41.157:443 ← morpheusadam-best
- 1059ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 698ms vless/ws-tls OTHER 104.17.3.81:443 ← morpheusadam-best
- 729ms trojan/ws-tls OTHER 190.93.246.83:443 ← morpheusadam-best
- 909ms trojan/ws-tls OTHER 172.67.155.224:443 ← morpheusadam-best
- 531ms trojan/tls JP 193.123.160.109:8443 ← barabama
- 117ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-best
- 726ms trojan/tls SG 86.38.247.109:2087 ← barabama
- 710ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 484ms vmess/tls JP 82.47.148.26:1270 ← barabama
- 503ms vmess/tls JP 163.8.44.17:1270 ← barabama
- 1620ms vless/ws-tls SG 142.91.101.39:627 ← barabama
- 860ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← barabama
- 414ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 433ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 1434ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 317ms ss/ss JP 8.216.17.86:6666 ← ghafas-all-plain
- 454ms ss/ss JP 8.216.18.170:5555 ← openproxylist
- 549ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 719ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 75ms vless/plain SG 104.26.13.31:8080 ← ermaozi
- 2406ms ss/ss JP 8.211.174.60:5555 ← openproxylist
- 633ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 783ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1250ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 306ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 637ms vless/plain KR 152.69.226.63:25555 ← ermaozi
- 500ms ss/ss SG 149.88.107.74:19999 ← ermaozi
- 502ms ss/ss SG 149.88.107.47:19999 ← ermaozi
