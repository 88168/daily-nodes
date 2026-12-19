# 节点收割报告

- 时间：2026-12-19 05:04 UTC
- TCP 预筛存活：5867 个进池；sing-box 真测通过：736/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 58, 1: 53, 2: 2023, 3: 3866}；TCP 存活分层：{0: 47, 1: 32, 2: 1516, 3: 3305}
- 未知地区 Reality：geo 前 1644 -> geo 后 65
- 真测候选分层：{0: 47, 1: 28, 2: 1125}；通过分层：{0: 34, 1: 26, 2: 676}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 47, 2: 28, 3: 14, 4: 1111}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 26, 1: 21, 2: 33}；QX 专用 80 个（含 reality+ws 3 个），分层 {0: 29, 1: 21, 2: 30}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 17, 'HK': 9, 'SG': 18, 'KR': 3, 'IN': 6, 'VN': 2, 'KH': 1, 'AL': 2, 'BG': 1, 'EE': 7, 'RO': 3, 'NE': 3, 'SK': 1, 'LV': 2, 'BA': 2, 'GR': 2, 'NG': 1}（近大陆 HK/TW/JP/SG/KR/MO=47，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 17, ('vless', 'HK'): 9, ('vless', 'SG'): 18, ('vless', 'KR'): 3, ('vless', 'IN'): 6, ('vless', 'VN'): 2, ('vless', 'KH'): 1, ('vless', 'AL'): 2, ('vless', 'BG'): 1, ('vless', 'EE'): 7, ('vless', 'RO'): 3, ('vless', 'NE'): 3, ('vless', 'SK'): 1, ('vless', 'LV'): 2, ('vless', 'BA'): 2, ('vless', 'GR'): 2, ('vless', 'NG'): 1}
- 延迟 ms：min 450 / median 752 / max 7848

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 866 | 800 |  |
| barry-far | 8791 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 17 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 137 |  |
| patterniha | 30 | 15 |  |
| tgparse-mixed | 8231 | 800 |  |
| lemonnova-nodes | 28 | 28 |  |
| free18 | 418 | 417 |  |
| barabama | 1997 | 800 |  |
| ermaozi | 415 | 285 |  |
| peasoft | 355 | 0 |  |
| node-sub-zixf | 1379 | 800 |  |
| free-nodes | 61 | 24 |  |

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

- 461ms vless/reality JP 103.137.215.121:443 ← barry-far
- 776ms vless/reality HK 82.24.145.222:443 ← barry-far
- 458ms vless/reality JP 38.207.136.179:443 ← barabama
- 465ms vless/reality JP 116.206.93.33:443 ← barabama
- 467ms vless/reality JP 158.101.151.157:443 ← barabama
- 467ms vless/reality JP 103.137.215.121:443 ← barabama
- 470ms vless/reality JP 116.206.93.33:443 ← barabama
- 474ms vless/reality JP 158.101.151.157:443 ← barabama
- 469ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 767ms vless/reality HK 82.24.145.46:443 ← barry-far
- 3599ms vless/reality HK 82.24.145.31:443 ← barabama
- 977ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 481ms vless/reality JP 82.47.148.34:52014 ← free18
- 5693ms vless/reality JP 23.175.24.62:443 ← barabama
- 450ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 481ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 479ms vless/reality JP 82.47.148.34:52014 ← node-sub-zixf
- 670ms vless/reality HK 151.247.44.16:52014 ← free18
- 640ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 669ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 481ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 7368ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 695ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 700ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 2258ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 7848ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 778ms vless/reality SG 66.90.116.78:443 ← free18
- 745ms vless/reality SG 66.90.116.78:443 ← barry-far
- 754ms vless/reality SG 66.90.116.135:443 ← barabama
- 764ms vless/reality SG 66.90.116.135:443 ← barabama
- 5585ms vless/reality SG 5.34.177.164:443 ← barry-far
- 671ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1206ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1192ms vless/reality KR 141.164.34.105:8443 ← barabama
- 739ms vless/reality SG 178.83.114.34:52014 ← free18
- 764ms vless/reality SG 178.83.114.88:52014 ← free18
- 735ms vless/reality SG 149.88.106.72:52014 ← barabama
- 731ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 733ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 742ms vless/reality SG 149.88.106.72:52014 ← tgparse-mixed
- 752ms vless/reality SG 178.83.114.88:52014 ← ghafas-all-plain
- 1184ms vless/reality SG 146.235.18.14:47776 ← barabama
- 769ms vless/reality SG 178.83.114.115:52014 ← barry-far
- 736ms vless/reality SG 178.83.114.25:52014 ← barry-far
- 732ms vless/reality SG 178.83.114.25:52014 ← node-sub-zixf
- 740ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 738ms vless/reality SG 178.83.114.61:52014 ← ermaozi
- 1119ms vless/reality IN 178.212.35.198:443 ← barabama
- 1104ms vless/reality IN 178.212.35.198:443 ← barabama
- 1077ms vless/reality IN in.smrtai.top:443 ← barabama
- 718ms vless/reality IN 155.117.141.16:52014 ← free18
- 730ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 711ms vless/reality IN 155.117.141.16:52014 ← ghafas-all-plain
- 5275ms vless/reality VN 103.163.24.22:56026 ← barabama
- 5209ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 708ms vless/reality KH 164.37.216.7:52014 ← ghafas-all-plain
- 671ms vless/reality AL 144.31.129.48:443 ← barry-far
- 914ms vless/reality BG 195.123.226.21:443 ← barry-far
- 666ms vless/reality AL 144.31.129.48:443 ← barry-far
- 992ms vless/reality EE 79.182.72.146:443 ← barry-far
- 644ms vless/reality EE 178.130.46.77:443 ← barabama
- 734ms vless/reality RO 46.28.67.55:443 ← barabama
- 752ms vless/reality RO 46.28.67.55:443 ← barabama
- 799ms vless/reality NE 196.196.148.85:443 ← barabama
- 808ms vless/reality NE 196.196.148.85:443 ← barabama
- 2737ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 2564ms vless/reality EE 79.182.72.116:443 ← free18
- 726ms vless/reality EE 79.182.72.87:443 ← free18
- 943ms vless/reality SK 196.245.153.104:443 ← barabama
- 740ms vless/reality EE 79.182.72.87:443 ← barry-far
- 3041ms vless/reality LV 72.56.53.26:443 ← barry-far
- 696ms vless/reality EE 79.182.72.77:443 ← barry-far
- 806ms vless/reality RO 79.108.166.145:443 ← barry-far
- 1063ms vless/reality LV 94.183.234.245:443 ← ghafas-all-plain
- 972ms vless/reality BA 45.8.147.155:443 ← barabama
- 4705ms vless/reality GR 85.90.197.220:443 ← barry-far
- 1201ms vless/reality BA 45.8.147.155:443 ← barry-far
- 6593ms vless/reality GR 85.90.197.220:443 ← barry-far
- 6363ms vless/reality NE 196.196.148.187:443 ← barry-far
- 5050ms vless/reality NG 196.196.149.4:443 ← barabama
