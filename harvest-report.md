# 节点收割报告

- 时间：2026-12-23 02:20 UTC
- TCP 预筛存活：5886 个进池；sing-box 真测通过：846/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 63, 1: 72, 2: 2166, 3: 3695}；TCP 存活分层：{0: 52, 1: 62, 2: 1724, 3: 2885}
- 未知地区 Reality：geo 前 1712 -> geo 后 63
- 真测候选分层：{0: 49, 1: 53, 2: 1098}；通过分层：{0: 37, 1: 51, 2: 758}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 49, 2: 53, 3: 19, 4: 1079}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 21, 1: 19, 2: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 22, 1: 19, 2: 39}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 15, 'HK': 6, 'KR': 3, 'SG': 16, 'IN': 2, 'AL': 2, 'EE': 2, 'RO': 1, 'GR': 1, 'SK': 1, 'BG': 1, 'NE': 2, 'LV': 2, 'BA': 1, 'US': 18, 'RU': 2, 'CA': 1, 'DE': 2, 'GB': 1, 'NL': 1}（近大陆 HK/TW/JP/SG/KR/MO=40，亚洲其它=2，未知 OTHER=0，远地区=25）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 6, ('vless', 'KR'): 3, ('vless', 'SG'): 16, ('vless', 'IN'): 2, ('vless', 'AL'): 2, ('vless', 'EE'): 2, ('vless', 'RO'): 1, ('vless', 'GR'): 1, ('vless', 'SK'): 1, ('vless', 'BG'): 1, ('vless', 'NE'): 2, ('vless', 'LV'): 2, ('vless', 'BA'): 1, ('vless', 'US'): 18, ('vless', 'RU'): 2, ('vless', 'CA'): 1, ('vless', 'DE'): 2, ('vless', 'GB'): 1, ('vless', 'NL'): 1}
- 延迟 ms：min 51 / median 696 / max 1801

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

- 644ms vless/reality JP 158.101.151.157:443 ← barabama
- 659ms vless/reality JP 158.101.151.157:443 ← barabama
- 661ms vless/reality JP 38.207.136.179:443 ← barabama
- 696ms vless/reality JP 103.137.215.121:443 ← barabama
- 697ms vless/reality JP 116.206.93.33:443 ← barabama
- 710ms vless/reality JP 103.137.215.121:443 ← barabama
- 656ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 762ms vless/reality HK 82.24.145.119:443 ← barabama
- 752ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 825ms vless/reality HK 82.24.145.31:443 ← barabama
- 696ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 1531ms vless/reality HK 82.24.145.31:443 ← barabama
- 1801ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 888ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 677ms vless/reality JP 82.47.148.25:52014 ← barabama
- 706ms vless/reality JP 82.47.148.7:52014 ← barabama
- 1255ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1016ms vless/reality JP 140.238.55.215:46935 ← barabama
- 790ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 1215ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1477ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 820ms vless/reality KR 8.220.198.29:443 ← barabama
- 853ms vless/reality KR 203.227.191.97:443 ← barabama
- 832ms vless/reality KR 203.227.191.97:443 ← barry-far
- 963ms vless/reality SG 163.128.98.245:443 ← barry-far
- 955ms vless/reality SG 66.90.116.135:443 ← barabama
- 964ms vless/reality SG 66.90.116.78:443 ← barabama
- 965ms vless/reality SG 66.90.116.78:443 ← barabama
- 1146ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1098ms vless/reality SG 163.128.99.186:443 ← barry-far
- 983ms vless/reality SG 140.245.113.33:443 ← barabama
- 986ms vless/reality SG 66.90.116.135:443 ← barabama
- 938ms vless/reality SG 163.128.98.104:443 ← barry-far
- 948ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1012ms vless/reality SG 5.34.177.164:443 ← barry-far
- 987ms vless/reality SG 163.128.98.245:443 ← tgparse-mixed
- 994ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1374ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1402ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1222ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 841ms vless/reality IN in.smrtai.top:443 ← barabama
- 985ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 469ms vless/reality AL 144.31.129.48:443 ← barry-far
- 472ms vless/reality EE 79.182.72.98:443 ← barry-far
- 463ms vless/reality EE 79.182.72.77:443 ← barabama
- 557ms vless/reality RO 46.28.67.55:443 ← barabama
- 581ms vless/reality GR 85.90.197.220:443 ← barry-far
- 562ms vless/reality SK 196.245.153.104:443 ← barabama
- 591ms vless/reality BG 195.123.226.21:443 ← barry-far
- 522ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 613ms vless/reality NE 196.196.148.85:443 ← barabama
- 516ms vless/reality LV 72.56.53.26:443 ← barry-far
- 811ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 788ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1006ms vless/reality LV 94.183.234.245:443 ← barabama
- 56ms vless/reality US 47.253.226.114:443 ← pattn-verified
- 51ms vless/reality US 5.161.16.83:443 ← barabama
- 68ms vless/reality US 5.161.29.23:443 ← barabama
- 71ms vless/reality US 185.95.231.156:443 ← barabama
- 154ms vless/reality RU 45.128.131.24:443 ← pattn-verified
- 114ms vless/reality US 45.144.112.55:443 ← barabama
- 131ms vless/reality US 38.125.120.177:443 ← barabama
- 139ms vless/reality CA 209.200.246.148:443 ← barabama
- 179ms vless/reality US 5.34.178.120:443 ← barabama
- 190ms vless/reality US 154.40.137.87:443 ← barabama
- 211ms vless/reality US 82.148.230.249:443 ← barabama
- 195ms vless/reality US 217.177.75.164:443 ← node-sub-zixf
- 265ms vless/reality US 23.238.110.6:443 ← barabama
- 267ms vless/reality US 82.148.230.250:443 ← barabama
- 272ms vless/reality US 179.254.92.134:443 ← barabama
- 281ms vless/reality US 38.76.150.25:443 ← barabama
- 239ms vless/reality US 38.145.220.193:443 ← node-sub-zixf
- 312ms vless/reality US 5.161.18.186:443 ← barabama
- 395ms vless/reality RU 189.74.117.42:443 ← pattn-verified
- 374ms vless/reality DE 9.247.23.209:443 ← barry-far
- 377ms vless/reality GB 104.164.82.74:443 ← barry-far
- 297ms vless/reality US 179.254.94.184:443 ← node-sub-zixf
- 384ms vless/reality DE 144.31.125.60:443 ← barry-far
- 389ms vless/reality NL 195.206.235.74:443 ← barry-far
- 321ms vless/reality US 15.204.73.189:443 ← node-sub-zixf
