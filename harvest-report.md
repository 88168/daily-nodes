# 节点收割报告

- 时间：2026-12-20 04:54 UTC
- TCP 预筛存活：5978 个进池；sing-box 真测通过：788/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 70, 1: 65, 2: 2440, 3: 3425}；TCP 存活分层：{0: 60, 1: 53, 2: 1913, 3: 2686}
- 未知地区 Reality：geo 前 1883 -> geo 后 66
- 真测候选分层：{0: 58, 1: 45, 2: 1097}；通过分层：{0: 43, 1: 43, 2: 702}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 45, 3: 22, 4: 1075}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 31, 1: 34, 2: 15}；QX 专用 80 个（含 reality+ws 4 个），分层 {0: 35, 1: 34, 2: 11}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 23, 'HK': 8, 'SG': 26, 'KR': 8, 'IN': 8, 'KH': 1, 'PH': 2, 'ID': 1, 'BG': 1, 'LV': 1, 'AL': 1}（近大陆 HK/TW/JP/SG/KR/MO=65，亚洲其它=12，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 23, ('vless', 'HK'): 8, ('vless', 'SG'): 26, ('vless', 'KR'): 8, ('vless', 'IN'): 8, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'ID'): 1, ('vless', 'BG'): 1, ('vless', 'LV'): 1, ('vless', 'AL'): 1}
- 延迟 ms：min 390 / median 788 / max 8173

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 954 | 800 |  |
| barry-far | 9219 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 20 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 141 |  |
| patterniha | 54 | 25 |  |
| tgparse-mixed | 8657 | 800 |  |
| lemonnova-nodes | 37 | 30 |  |
| free18 | 539 | 537 |  |
| barabama | 4535 | 800 |  |
| ermaozi | 481 | 374 |  |
| peasoft | 437 | 166 |  |
| node-sub-zixf | 1398 | 800 |  |
| free-nodes | 61 | 35 |  |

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

- 479ms vless/reality JP 103.137.215.121:443 ← barry-far
- 475ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 455ms vless/reality JP 158.101.151.157:443 ← barabama
- 474ms vless/reality JP 103.137.215.121:443 ← barabama
- 573ms vless/reality JP 38.207.136.179:443 ← barabama
- 555ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 796ms vless/reality HK 82.24.145.31:443 ← barabama
- 789ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 855ms vless/reality HK 210.0.244.253:443 ← barabama
- 494ms vless/reality JP 116.206.93.33:443 ← barabama
- 511ms vless/reality JP 116.206.93.33:443 ← barabama
- 537ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 4303ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 632ms vless/reality HK 151.247.44.16:52014 ← free18
- 6296ms vless/reality JP 23.175.24.62:443 ← barry-far
- 538ms vless/reality JP 82.47.148.25:52014 ← barabama
- 558ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 634ms vless/reality HK 151.247.44.7:52014 ← barabama
- 636ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 529ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 636ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 4117ms vless/reality JP 82.47.148.34:52014 ← free18
- 819ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 852ms vless/reality JP 140.238.55.215:46935 ← barabama
- 5369ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 839ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 4361ms vless/reality JP 82.47.148.7:52014 ← node-sub-zixf
- 390ms vless/reality JP 82.41.50.104:20057 ← barabama
- 4697ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 717ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 8173ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 828ms vless/reality SG 66.90.116.78:443 ← free18
- 599ms vless/reality KR 8.220.198.29:443 ← barabama
- 684ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 792ms vless/reality SG 66.90.116.78:443 ← barabama
- 827ms vless/reality SG 66.90.116.135:443 ← barabama
- 911ms vless/reality SG 66.90.116.135:443 ← barabama
- 816ms vless/reality SG 140.245.113.33:443 ← barabama
- 5941ms vless/reality SG 5.34.177.164:443 ← barry-far
- 2667ms vless/reality SG 5.34.177.164:443 ← barabama
- 942ms vless/reality SG 163.128.99.186:443 ← barry-far
- 851ms vless/reality SG 163.128.98.104:443 ← barry-far
- 900ms vless/reality SG 163.128.99.186:443 ← barry-far
- 846ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1418ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1465ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1469ms vless/reality KR 47.80.19.173:2053 ← barry-far
- 2304ms vless/reality KR 47.80.19.173:2053 ← barabama
- 933ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 752ms vless/reality SG 178.83.114.34:52014 ← free18
- 788ms vless/reality SG 178.83.114.88:52014 ← free18
- 763ms vless/reality SG 178.83.114.34:52014 ← pattn-verified
- 746ms vless/reality SG 178.83.114.115:52014 ← barabama
- 747ms vless/reality SG 178.83.114.52:52014 ← barabama
- 770ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 751ms vless/reality SG 178.83.114.88:52014 ← barabama
- 755ms vless/reality SG 178.83.114.25:52014 ← barabama
- 773ms vless/reality SG 149.88.106.72:52014 ← barabama
- 763ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 784ms vless/reality SG 178.83.114.25:52014 ← ghafas-all-plain
- 806ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 3401ms vless/reality SG 146.235.18.14:47776 ← barabama
- 3715ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1064ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1003ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1128ms vless/reality IN 178.212.35.198:443 ← barabama
- 1208ms vless/reality IN in.smrtai.top:443 ← barabama
- 1181ms vless/reality IN in.smrtai.top:443 ← barabama
- 1143ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 641ms vless/reality IN 155.117.141.16:52014 ← free18
- 630ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 628ms vless/reality IN 155.117.141.7:52014 ← barabama
- 633ms vless/reality IN 155.117.141.16:52014 ← barabama
- 630ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 634ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 638ms vless/reality PH 217.119.143.9:52014 ← ghafas-all-plain
- 633ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 846ms vless/reality BG 195.123.226.21:443 ← barry-far
- 756ms vless/reality LV 72.56.53.26:443 ← barry-far
- 770ms vless/reality AL 144.31.129.48:443 ← barry-far
