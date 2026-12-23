# 节点收割报告

- 时间：2026-12-23 01:54 UTC
- TCP 预筛存活：5905 个进池；sing-box 真测通过：819/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 63, 1: 69, 2: 2179, 3: 3689}；TCP 存活分层：{0: 52, 1: 59, 2: 1773, 3: 2874}
- 未知地区 Reality：geo 前 1727 -> geo 后 63
- 真测候选分层：{0: 49, 1: 50, 2: 1101}；通过分层：{0: 38, 1: 48, 2: 733}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 49, 2: 50, 3: 19, 4: 1082}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 37, 1: 43}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 38, 1: 42}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 27, 'HK': 10, 'KR': 11, 'SG': 32}（近大陆 HK/TW/JP/SG/KR/MO=80，亚洲其它=0，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 27, ('vless', 'HK'): 10, ('vless', 'KR'): 11, ('vless', 'SG'): 32}
- 延迟 ms：min 533 / median 795 / max 6549

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8597 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 6 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 125 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 8051 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 2 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 316 |  |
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

- 533ms vless/reality JP 38.207.136.179:443 ← barabama
- 536ms vless/reality JP 158.101.151.157:443 ← barabama
- 544ms vless/reality JP 103.137.215.121:443 ← barabama
- 547ms vless/reality JP 158.101.151.157:443 ← barabama
- 551ms vless/reality JP 103.137.215.121:443 ← barabama
- 554ms vless/reality JP 116.206.93.33:443 ← barabama
- 537ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 538ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 544ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 585ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 581ms vless/reality JP 103.137.215.121:443 ← barry-far
- 673ms vless/reality HK 82.24.145.31:443 ← barabama
- 571ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 750ms vless/reality HK 82.24.145.31:443 ← barabama
- 564ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 834ms vless/reality HK 82.24.145.119:443 ← barabama
- 769ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 567ms vless/reality JP 82.47.148.25:52014 ← barabama
- 572ms vless/reality JP 82.41.50.104:20057 ← barabama
- 694ms vless/reality JP 82.47.148.7:52014 ← barabama
- 685ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 614ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 768ms vless/reality HK 151.247.44.7:52014 ← barabama
- 683ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 608ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 687ms vless/reality JP 82.47.148.16:52014 ← barabama
- 752ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 763ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 693ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 938ms vless/reality JP 140.238.55.215:46935 ← barabama
- 698ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 612ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 771ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 838ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 958ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 731ms vless/reality KR 8.220.198.29:443 ← barabama
- 840ms vless/reality SG 163.128.99.186:443 ← barry-far
- 849ms vless/reality SG 163.128.98.245:443 ← barry-far
- 844ms vless/reality SG 140.245.113.33:443 ← barabama
- 863ms vless/reality SG 66.90.116.78:443 ← barabama
- 866ms vless/reality SG 66.90.116.135:443 ← barabama
- 873ms vless/reality SG 66.90.116.78:443 ← barabama
- 906ms vless/reality SG 66.90.116.135:443 ← barabama
- 837ms vless/reality SG 163.128.99.186:443 ← barry-far
- 868ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 854ms vless/reality SG 163.128.98.104:443 ← barry-far
- 875ms vless/reality SG 163.128.98.104:443 ← barry-far
- 956ms vless/reality SG 66.90.116.78:443 ← barabama
- 1381ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1491ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1382ms vless/reality KR 203.227.191.97:443 ← barry-far
- 3378ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1830ms vless/reality SG 5.34.177.164:443 ← barry-far
- 726ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 730ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 732ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 816ms vless/reality SG 149.88.107.54:52014 ← barry-far
- 797ms vless/reality SG 178.83.114.88:52014 ← barabama
- 804ms vless/reality SG 178.83.114.34:52014 ← barabama
- 805ms vless/reality SG 149.88.106.72:52014 ← barabama
- 809ms vless/reality SG 149.88.106.72:52014 ← barabama
- 712ms vless/reality KR 64.176.226.66:52014 ← ghafas-all-plain
- 792ms vless/reality SG 178.83.114.88:52014 ← node-sub-zixf
- 798ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 801ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 807ms vless/reality SG 178.83.114.79:52014 ← node-sub-zixf
- 710ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 714ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 816ms vless/reality SG 155.117.215.16:52014 ← node-sub-zixf
- 819ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 831ms vless/reality SG 149.88.107.35:52014 ← node-sub-zixf
- 865ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 1348ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 845ms vless/reality KR 158.247.197.93:52014 ← ghafas-all-plain
- 793ms vless/reality SG 178.83.114.25:52014 ← barabama
- 795ms vless/reality SG 178.83.114.25:52014 ← barabama
- 796ms vless/reality SG 178.83.114.52:52014 ← barabama
- 1248ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1099ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 6549ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
