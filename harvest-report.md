# 节点收割报告

- 时间：2026-12-20 12:07 UTC
- TCP 预筛存活：5939 个进池；sing-box 真测通过：731/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 79, 1: 67, 2: 2195, 3: 3659}；TCP 存活分层：{0: 69, 1: 57, 2: 1711, 3: 2900}
- 未知地区 Reality：geo 前 1744 -> geo 后 67
- 真测候选分层：{0: 63, 1: 43, 2: 1094}；通过分层：{0: 44, 1: 38, 2: 649}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 63, 2: 43, 3: 23, 4: 1071}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 31, 1: 27, 2: 22}；QX 专用 80 个（含 reality+ws 5 个），分层 {0: 36, 1: 27, 2: 17}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 22, 'HK': 9, 'SG': 22, 'KR': 5, 'IN': 8, 'ID': 2, 'KH': 2, 'PH': 1, 'AL': 2, 'BG': 2, 'LV': 1, 'NE': 1, 'EE': 2, 'GR': 1}（近大陆 HK/TW/JP/SG/KR/MO=58，亚洲其它=13，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 9, ('vless', 'SG'): 22, ('vless', 'KR'): 5, ('vless', 'IN'): 8, ('vless', 'ID'): 2, ('vless', 'KH'): 2, ('vless', 'PH'): 1, ('vless', 'AL'): 2, ('vless', 'BG'): 2, ('vless', 'LV'): 1, ('vless', 'NE'): 1, ('vless', 'EE'): 2, ('vless', 'GR'): 1}
- 延迟 ms：min 514 / median 826 / max 7809

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 888 | 800 |  |
| barry-far | 9217 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 19 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 131 |  |
| patterniha | 54 | 25 |  |
| tgparse-mixed | 8657 | 800 |  |
| lemonnova-nodes | 37 | 26 |  |
| free18 | 539 | 535 |  |
| barabama | 8316 | 800 |  |
| ermaozi | 481 | 382 |  |
| peasoft | 389 | 142 |  |
| node-sub-zixf | 1451 | 800 |  |
| free-nodes | 61 | 34 |  |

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

- 577ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 569ms vless/reality JP 158.101.151.157:443 ← barabama
- 578ms vless/reality JP 103.137.215.121:443 ← barabama
- 613ms vless/reality JP 38.207.136.179:443 ← barabama
- 614ms vless/reality JP 158.101.151.157:443 ← barabama
- 568ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 747ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 3022ms vless/reality HK 82.24.145.31:443 ← barabama
- 3588ms vless/reality HK 82.24.145.31:443 ← barabama
- 1053ms vless/reality HK 210.0.244.253:443 ← barabama
- 577ms vless/reality JP 116.206.93.33:443 ← barabama
- 592ms vless/reality JP 116.206.93.33:443 ← barabama
- 654ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 6159ms vless/reality JP 23.175.24.62:443 ← barry-far
- 751ms vless/reality HK 151.247.44.16:52014 ← free18
- 757ms vless/reality HK 151.247.44.7:52014 ← barabama
- 721ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 712ms vless/reality JP 82.47.148.34:52014 ← node-sub-zixf
- 768ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 631ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 749ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 4593ms vless/reality JP 82.47.148.16:52014 ← barabama
- 5182ms vless/reality JP 82.47.148.25:52014 ← barabama
- 1362ms vless/reality JP 82.47.148.7:52014 ← barabama
- 6761ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 6754ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 4223ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 2804ms vless/reality JP 82.47.148.7:52014 ← node-sub-zixf
- 782ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 3566ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1136ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 835ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 844ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 915ms vless/reality SG 66.90.116.78:443 ← free18
- 865ms vless/reality SG 163.128.99.186:443 ← barry-far
- 875ms vless/reality SG 66.90.116.135:443 ← barabama
- 880ms vless/reality SG 66.90.116.135:443 ← barabama
- 882ms vless/reality SG 66.90.116.78:443 ← barabama
- 6399ms vless/reality SG 5.34.177.164:443 ← barry-far
- 998ms vless/reality SG 140.245.113.33:443 ← barabama
- 3617ms vless/reality KR 8.220.198.29:443 ← barabama
- 7809ms vless/reality SG 5.34.177.164:443 ← barabama
- 788ms vless/reality KR 203.227.191.97:443 ← barry-far
- 803ms vless/reality KR 203.227.191.97:443 ← barabama
- 1146ms vless/reality KR 47.80.19.173:2053 ← barry-far
- 1027ms vless/reality KR 47.80.19.173:2053 ← barabama
- 813ms vless/reality SG 178.83.114.34:52014 ← free18
- 826ms vless/reality SG 178.83.114.88:52014 ← free18
- 813ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 806ms vless/reality SG 178.83.114.34:52014 ← barabama
- 806ms vless/reality SG 178.83.114.25:52014 ← barabama
- 809ms vless/reality SG 178.83.114.52:52014 ← barabama
- 809ms vless/reality SG 178.83.114.115:52014 ← barabama
- 819ms vless/reality SG 149.88.106.72:52014 ← barabama
- 869ms vless/reality SG 178.83.114.25:52014 ← barabama
- 834ms vless/reality SG 149.88.106.72:52014 ← node-sub-zixf
- 3691ms vless/reality SG 146.235.18.14:47776 ← barabama
- 1662ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 999ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 954ms vless/reality IN 178.212.35.198:443 ← barabama
- 959ms vless/reality IN in.smrtai.top:443 ← barabama
- 928ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 855ms vless/reality IN 155.117.141.16:52014 ← free18
- 805ms vless/reality ID 87.229.48.7:52014 ← barabama
- 809ms vless/reality IN 155.117.141.16:52014 ← barabama
- 813ms vless/reality KH 164.37.216.7:52014 ← barabama
- 819ms vless/reality IN 155.117.141.7:52014 ← barabama
- 817ms vless/reality ID 87.229.48.7:52014 ← ghafas-all-plain
- 812ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 820ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 834ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 572ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 572ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1425ms vless/reality BG 195.123.226.21:443 ← barry-far
- 644ms vless/reality LV 72.56.53.26:443 ← barry-far
- 840ms vless/reality BG 195.123.226.21:443 ← barabama
- 752ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 514ms vless/reality EE 178.130.46.77:443 ← barabama
- 535ms vless/reality EE 178.130.46.77:443 ← barabama
- 5377ms vless/reality GR 85.90.197.220:443 ← pattn-verified
