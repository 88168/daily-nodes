# 节点收割报告

- 时间：2026-12-18 21:34 UTC
- TCP 预筛存活：3850 个进池；sing-box 真测通过：484/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 69, 1: 51, 2: 1559, 3: 2231}；TCP 存活分层：{0: 57, 1: 36, 2: 1195, 3: 1952}
- 未知地区 Reality：geo 前 1155 -> geo 后 28
- 真测候选分层：{0: 56, 1: 21, 2: 723}；通过分层：{0: 45, 1: 19, 2: 420}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 56, 2: 21, 3: 14, 4: 709}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 38, 1: 19, 2: 23}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 13, 'KR': 3, 'SG': 16, 'IN': 7, 'VN': 2, 'IL': 2, 'SK': 1, 'EE': 3, 'RO': 2, 'BG': 1, 'AL': 2, 'NE': 2, 'AT': 1}（近大陆 HK/TW/JP/SG/KR/MO=57，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 25, ('vless', 'HK'): 13, ('vless', 'KR'): 3, ('vless', 'SG'): 16, ('vless', 'IN'): 7, ('vless', 'VN'): 2, ('vless', 'IL'): 2, ('vless', 'SK'): 1, ('vless', 'EE'): 3, ('vless', 'RO'): 2, ('vless', 'BG'): 1, ('vless', 'AL'): 2, ('vless', 'NE'): 2, ('vless', 'AT'): 1}
- 延迟 ms：min 436 / median 848 / max 9197

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 960 | 400 |  |
| barry-far | 8703 | 400 |  |
| ghafas-all-plain | 1494 | 400 |  |
| pawdroid | 20 | 18 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 143 |  |
| patterniha | 30 | 15 |  |
| tgparse-mixed | 8231 | 400 |  |
| lemonnova-nodes | 24 | 24 |  |
| free18 | 517 | 400 |  |
| barabama | 1997 | 400 |  |
| ermaozi | 442 | 364 |  |
| peasoft | 355 | 75 |  |
| node-sub-zixf | 1498 | 400 |  |
| free-nodes | 61 | 36 |  |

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

- 661ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 650ms vless/reality JP 116.206.93.33:443 ← barabama
- 655ms vless/reality JP 158.101.151.157:443 ← barabama
- 657ms vless/reality JP 103.137.215.121:443 ← barabama
- 658ms vless/reality JP 38.207.136.179:443 ← barabama
- 689ms vless/reality JP 116.206.93.33:443 ← barabama
- 651ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 651ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 848ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 560ms vless/reality HK 82.24.145.129:443 ← pattn-verified
- 646ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 436ms vless/reality HK 82.24.145.31:443 ← barabama
- 802ms vless/reality JP 139.162.91.247:443 ← free18
- 802ms vless/reality JP 139.162.91.137:443 ← free18
- 809ms vless/reality JP 45.63.127.213:443 ← free18
- 819ms vless/reality JP 45.76.100.165:443 ← free18
- 895ms vless/reality JP 139.162.91.182:443 ← free18
- 799ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 814ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 517ms vless/reality HK 82.24.145.172:443 ← tgparse-mixed
- 585ms vless/reality HK 82.24.145.222:443 ← tgparse-mixed
- 838ms vless/reality HK 151.247.44.16:52014 ← free18
- 701ms vless/reality JP 82.47.148.34:52014 ← free18
- 703ms vless/reality JP 82.47.148.7:52014 ← free18
- 858ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 691ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 694ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 699ms vless/reality JP 82.47.148.34:52014 ← pattn-verified
- 742ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 670ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 694ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 9184ms vless/reality JP 177.3.88.104:46977 ← free18
- 845ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 9197ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 4312ms vless/reality HK 156.226.168.221:35193 ← barabama
- 4321ms vless/reality HK 156.226.168.221:35193 ← barabama
- 4133ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 4123ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 835ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 1071ms vless/reality SG 163.128.99.186:443 ← barry-far
- 941ms vless/reality SG 66.90.116.78:443 ← free18
- 945ms vless/reality SG 66.90.116.78:443 ← barry-far
- 938ms vless/reality SG 66.90.116.135:443 ← barabama
- 942ms vless/reality SG 66.90.116.135:443 ← barabama
- 1067ms vless/reality SG 163.128.99.186:443 ← barabama
- 6874ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1401ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1346ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 892ms vless/reality SG 149.88.106.72:52014 ← barabama
- 1371ms vless/reality SG 146.235.18.14:47776 ← barabama
- 898ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 895ms vless/reality SG 178.83.114.115:52014 ← barry-far
- 892ms vless/reality SG 178.83.114.34:52014 ← free18
- 898ms vless/reality SG 178.83.114.88:52014 ← free18
- 899ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 1192ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1192ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 891ms vless/reality IN 178.212.35.198:443 ← barabama
- 929ms vless/reality IN 178.212.35.198:443 ← barabama
- 1018ms vless/reality IN in.smrtai.top:443 ← barabama
- 889ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 887ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 886ms vless/reality IN 155.117.141.16:52014 ← free18
- 894ms vless/reality IN 155.117.141.16:52014 ← pattn-verified
- 4105ms vless/reality VN 103.163.24.22:56026 ← barabama
- 3986ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 553ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 594ms vless/reality IL 109.66.98.89:443 ← free18
- 570ms vless/reality SK 196.245.153.104:443 ← barabama
- 1281ms vless/reality EE 79.182.72.146:443 ← barry-far
- 587ms vless/reality RO 46.28.67.55:443 ← barabama
- 588ms vless/reality RO 46.28.67.55:443 ← barabama
- 572ms vless/reality BG 195.123.226.21:443 ← barry-far
- 525ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 529ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 1648ms vless/reality NE 196.196.148.85:443 ← barabama
- 1609ms vless/reality NE 196.196.148.85:443 ← barabama
- 1678ms vless/reality AT 45.88.183.55:443 ← barabama
- 472ms vless/reality EE 178.130.46.77:443 ← barabama
- 752ms vless/reality EE 79.182.72.116:443 ← free18
