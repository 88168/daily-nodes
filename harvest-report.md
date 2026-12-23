# 节点收割报告

- 时间：2026-12-23 05:56 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：659/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 75, 2: 2448, 3: 3409}；TCP 存活分层：{0: 50, 1: 64, 2: 1995, 3: 2496}
- 未知地区 Reality：geo 前 1962 -> geo 后 70
- 真测候选分层：{0: 44, 1: 23, 2: 783, 3: 350}；通过分层：{0: 33, 1: 20, 2: 490, 3: 116}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 44, 2: 23, 3: 14, 4: 769, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 14, 2: 5, 3: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 22, 1: 14, 2: 4, 3: 40}
- 协议：{'vless': 50, 'trojan': 6, 'hysteria2': 8, 'vmess': 6, 'ss': 10}
- 传输：{'reality': 40, 'tls': 7, 'ws-tls': 10, 'hy2': 8, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 40, 'HK': 11, 'KR': 4, 'SG': 15, 'IN': 2, 'EE': 2, 'AL': 1, 'OTHER': 2, 'TW': 3}（近大陆 HK/TW/JP/SG/KR/MO=73，亚洲其它=2，未知 OTHER=2，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 5, ('vless', 'KR'): 4, ('vless', 'SG'): 13, ('vless', 'IN'): 2, ('vless', 'EE'): 2, ('vless', 'AL'): 1, ('trojan', 'JP'): 2, ('trojan', 'HK'): 2, ('vless', 'OTHER'): 1, ('trojan', 'OTHER'): 1, ('hysteria2', 'HK'): 3, ('hysteria2', 'TW'): 2, ('hysteria2', 'SG'): 2, ('vmess', 'JP'): 5, ('trojan', 'TW'): 1, ('ss', 'JP'): 10, ('hysteria2', 'JP'): 1, ('vmess', 'HK'): 1}
- 延迟 ms：min 418 / median 768 / max 4827

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 905 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 7 | 7 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 120 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 335 |  |
| peasoft | 389 | 72 |  |
| node-sub-zixf | 1403 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 21 | 2 |  |
| passionsu-sg | 7 | 2 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 346 | 275 |  |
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

- 565ms vless/reality JP 38.207.136.179:443 ← barabama
- 576ms vless/reality JP 116.206.93.33:443 ← barabama
- 588ms vless/reality JP 103.137.215.121:443 ← barabama
- 599ms vless/reality JP 158.101.151.157:443 ← barabama
- 614ms vless/reality JP 158.101.151.157:443 ← barabama
- 562ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 624ms vless/reality JP 103.137.215.121:443 ← barabama
- 572ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 610ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 560ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 803ms vless/reality HK 82.24.145.119:443 ← barabama
- 590ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1470ms vless/reality HK 82.24.145.31:443 ← barabama
- 2090ms vless/reality HK 82.24.145.31:443 ← barabama
- 582ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 704ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 584ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 705ms vless/reality JP 82.47.148.16:52014 ← barabama
- 934ms vless/reality JP 140.238.55.215:46935 ← barabama
- 918ms vless/reality JP 82.41.50.104:20057 ← barabama
- 762ms vless/reality KR 8.220.198.29:443 ← barabama
- 789ms vless/reality KR 203.227.191.97:443 ← barabama
- 862ms vless/reality SG 163.128.98.245:443 ← barry-far
- 782ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 908ms vless/reality SG 163.128.99.186:443 ← barry-far
- 945ms vless/reality SG 163.128.99.186:443 ← barry-far
- 929ms vless/reality SG 66.90.116.78:443 ← barabama
- 897ms vless/reality SG 163.128.98.104:443 ← barry-far
- 910ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1433ms vless/reality SG 140.245.113.33:443 ← barabama
- 1284ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1208ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1311ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1125ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 1184ms vless/reality IN in.smrtai.top:443 ← barabama
- 1084ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 540ms vless/reality EE 79.182.72.77:443 ← barabama
- 579ms vless/reality EE 79.182.72.98:443 ← barry-far
- 655ms vless/reality AL 144.31.129.48:443 ← barry-far
- 4827ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 582ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 1058ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 579ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 1305ms vless/ws-tls JP proxyip.jp.cmliussss.net:443 ← barabama
- 945ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 570ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 1218ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 760ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 827ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 687ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 688ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 873ms hysteria2/hy2 SG 66.90.116.144:443 ← ghafas-all-plain
- 893ms hysteria2/hy2 SG vpn-sg-001.fastervpn.world:443 ← ghafas-all-plain
- 732ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 704ms vmess/tls JP 82.47.148.26:1270 ← pattn-verified
- 709ms vmess/tls JP 163.8.44.17:1270 ← ghafas-all-plain
- 1574ms vless/ws-tls SG 142.91.101.39:627 ← iboxz-mix
- 1089ms vless/ws-tls SG 142.91.101.39:627 ← barabama
- 959ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 565ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 617ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 424ms ss/ss JP 8.216.6.223:5555 ← ermaozi
- 424ms ss/ss JP 8.216.17.52:5555 ← ermaozi
- 487ms ss/ss JP 8.216.18.170:5555 ← ermaozi
- 649ms ss/ss JP 8.209.249.190:5555 ← ermaozi
- 727ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1182ms ss/ss JP 8.216.15.30:5555 ← ermaozi
- 1439ms ss/ss JP 8.211.130.59:5555 ← ermaozi
- 1016ms ss/ss JP 8.216.7.10:6666 ← ermaozi
- 1422ms ss/ss JP 8.216.9.217:5555 ← ermaozi
- 733ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 730ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 761ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1281ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 1408ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 418ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 768ms vless/plain KR 152.69.226.63:25555 ← ermaozi
- 574ms hysteria2/hy2 JP 8.209.253.145:16888 ← ghafas-all-plain
- 3698ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 3099ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
