# 节点收割报告

- 时间：2026-12-19 16:59 UTC
- TCP 预筛存活：5939 个进池；sing-box 真测通过：715/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 69, 1: 61, 2: 2448, 3: 3422}；TCP 存活分层：{0: 60, 1: 49, 2: 1948, 3: 2884}
- 未知地区 Reality：geo 前 1890 -> geo 后 72
- 真测候选分层：{0: 58, 1: 39, 2: 1103}；通过分层：{0: 40, 1: 36, 2: 639}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 1: 4, 2: 39, 3: 20, 4: 1079}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 28, 1: 27, 2: 25}；QX 专用 80 个（含 reality+ws 3 个），分层 {0: 31, 1: 27, 2: 22}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 20, 'HK': 8, 'SG': 23, 'KR': 4, 'IN': 8, 'KH': 1, 'PH': 2, 'BG': 2, 'ID': 1, 'LV': 1, 'AL': 2, 'EE': 5, 'BA': 1, 'RO': 1, 'NE': 1}（近大陆 HK/TW/JP/SG/KR/MO=55，亚洲其它=12，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 8, ('vless', 'SG'): 23, ('vless', 'KR'): 4, ('vless', 'IN'): 8, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'BG'): 2, ('vless', 'ID'): 1, ('vless', 'LV'): 1, ('vless', 'AL'): 2, ('vless', 'EE'): 5, ('vless', 'BA'): 1, ('vless', 'RO'): 1, ('vless', 'NE'): 1}
- 延迟 ms：min 511 / median 816 / max 6592

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 897 | 800 |  |
| barry-far | 8773 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 18 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 111 |  |
| patterniha | 54 | 34 |  |
| tgparse-mixed | 8483 | 800 |  |
| lemonnova-nodes | 28 | 21 |  |
| free18 | 418 | 416 |  |
| barabama | 4535 | 800 |  |
| ermaozi | 423 | 293 |  |
| peasoft | 352 | 98 |  |
| node-sub-zixf | 1386 | 800 |  |
| free-nodes | 61 | 23 |  |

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

- 546ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 554ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 511ms vless/reality HK 82.24.145.31:443 ← barabama
- 528ms vless/reality JP 38.207.136.179:443 ← barabama
- 533ms vless/reality JP 116.206.93.33:443 ← barabama
- 534ms vless/reality JP 103.137.215.121:443 ← barabama
- 541ms vless/reality JP 116.206.93.33:443 ← barabama
- 550ms vless/reality JP 158.101.151.157:443 ← barabama
- 528ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 751ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 832ms vless/reality HK 210.0.244.253:443 ← barabama
- 689ms vless/reality JP 82.47.148.34:52014 ← free18
- 681ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 687ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 598ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 598ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 765ms vless/reality HK 151.247.44.16:52014 ← free18
- 679ms vless/reality JP 82.47.148.25:52014 ← barabama
- 682ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 689ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 754ms vless/reality HK 151.247.44.7:52014 ← barabama
- 755ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 741ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 6579ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 557ms vless/reality JP 82.41.50.104:20057 ← barabama
- 5994ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 4561ms vless/reality JP 140.238.55.215:46935 ← barabama
- 4548ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 869ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 871ms vless/reality SG 66.90.116.78:443 ← free18
- 854ms vless/reality SG 66.90.116.135:443 ← barabama
- 919ms vless/reality SG 66.90.116.135:443 ← barabama
- 5811ms vless/reality SG 5.34.177.164:443 ← barabama
- 4357ms vless/reality SG 5.34.177.164:443 ← barabama
- 736ms vless/reality KR 8.220.198.29:443 ← barabama
- 1253ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1279ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 876ms vless/reality SG 163.128.99.186:443 ← barry-far
- 851ms vless/reality SG 163.128.99.186:443 ← barry-far
- 867ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1031ms vless/reality SG 140.245.113.33:443 ← barabama
- 811ms vless/reality SG 178.83.114.34:52014 ← free18
- 812ms vless/reality SG 178.83.114.88:52014 ← free18
- 913ms vless/reality KR 47.80.19.173:2053 ← barabama
- 808ms vless/reality SG 149.88.106.72:52014 ← barabama
- 809ms vless/reality SG 178.83.114.52:52014 ← barabama
- 818ms vless/reality SG 178.83.114.88:52014 ← barabama
- 825ms vless/reality SG 149.88.106.72:52014 ← barabama
- 807ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 826ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 2296ms vless/reality SG 146.235.18.14:47776 ← barabama
- 815ms vless/reality SG 178.83.114.115:52014 ← barabama
- 827ms vless/reality SG 178.83.114.25:52014 ← barabama
- 802ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 2316ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1075ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 1075ms vless/reality IN 178.212.35.198:443 ← barabama
- 1045ms vless/reality IN in.smrtai.top:443 ← barabama
- 977ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 819ms vless/reality IN 155.117.141.16:52014 ← free18
- 803ms vless/reality IN 155.117.141.16:52014 ← pattn-verified
- 816ms vless/reality IN 155.117.141.7:52014 ← barabama
- 813ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 819ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 811ms vless/reality PH 217.119.143.9:52014 ← pattn-verified
- 6590ms vless/reality BG 195.123.226.21:443 ← pattn-verified
- 807ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 815ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 5946ms vless/reality LV 72.56.53.26:443 ← barry-far
- 2023ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 542ms vless/reality EE 178.130.46.77:443 ← barabama
- 551ms vless/reality EE 178.130.46.77:443 ← barabama
- 6592ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1079ms vless/reality EE 79.182.72.146:443 ← barry-far
- 6499ms vless/reality BG 195.123.226.21:443 ← barabama
- 1145ms vless/reality EE 79.182.72.146:443 ← barabama
- 2444ms vless/reality BA 45.8.147.155:443 ← pattn-verified
- 798ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 681ms vless/reality RO 46.28.67.55:443 ← barabama
- 5959ms vless/reality NE 196.196.148.187:443 ← barry-far
