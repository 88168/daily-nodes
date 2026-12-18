# 节点收割报告

- 时间：2026-12-18 21:55 UTC
- TCP 预筛存活：3829 个进池；sing-box 真测通过：476/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 67, 1: 51, 2: 1554, 3: 2219}；TCP 存活分层：{0: 55, 1: 36, 2: 1192, 3: 1935}
- 未知地区 Reality：geo 前 1147 -> geo 后 27
- 真测候选分层：{0: 55, 1: 21, 2: 724}；通过分层：{0: 44, 1: 19, 2: 413}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 55, 2: 21, 3: 13, 4: 711}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 37, 1: 19, 2: 24}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 12, 'SG': 16, 'KR': 3, 'IN': 6, 'VN': 2, 'IL': 2, 'SK': 1, 'EE': 5, 'RO': 2, 'AL': 2, 'NE': 2, 'BG': 1, 'AT': 1}（近大陆 HK/TW/JP/SG/KR/MO=56，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 25, ('vless', 'HK'): 12, ('vless', 'SG'): 16, ('vless', 'KR'): 3, ('vless', 'IN'): 6, ('vless', 'VN'): 2, ('vless', 'IL'): 2, ('vless', 'SK'): 1, ('vless', 'EE'): 5, ('vless', 'RO'): 2, ('vless', 'AL'): 2, ('vless', 'NE'): 2, ('vless', 'BG'): 1, ('vless', 'AT'): 1}
- 延迟 ms：min 440 / median 890 / max 10039

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 853 | 400 |  |
| barry-far | 8703 | 400 |  |
| ghafas-all-plain | 1494 | 400 |  |
| pawdroid | 20 | 18 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 143 |  |
| patterniha | 30 | 12 |  |
| tgparse-mixed | 8231 | 400 |  |
| lemonnova-nodes | 24 | 24 |  |
| free18 | 517 | 400 |  |
| barabama | 1997 | 400 |  |
| ermaozi | 442 | 364 |  |
| peasoft | 355 | 75 |  |
| node-sub-zixf | 1498 | 400 |  |
| free-nodes | 61 | 38 |  |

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

- 656ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 653ms vless/reality JP 38.207.136.179:443 ← barabama
- 654ms vless/reality JP 116.206.93.33:443 ← barabama
- 656ms vless/reality JP 103.137.215.121:443 ← barabama
- 656ms vless/reality JP 116.206.93.33:443 ← barabama
- 656ms vless/reality JP 103.137.215.121:443 ← barabama
- 658ms vless/reality JP 158.101.151.157:443 ← barabama
- 655ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 577ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 467ms vless/reality HK 82.24.145.31:443 ← barabama
- 856ms vless/reality JP 139.162.91.247:443 ← free18
- 867ms vless/reality JP 45.63.127.213:443 ← free18
- 871ms vless/reality JP 45.76.100.165:443 ← free18
- 876ms vless/reality JP 139.162.91.182:443 ← free18
- 1042ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 896ms vless/reality JP 139.162.91.137:443 ← free18
- 811ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 902ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 603ms vless/reality HK 82.24.145.222:443 ← tgparse-mixed
- 1780ms vless/reality HK 82.24.145.172:443 ← tgparse-mixed
- 674ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 695ms vless/reality JP 82.47.148.7:52014 ← free18
- 701ms vless/reality JP 82.47.148.34:52014 ← free18
- 865ms vless/reality HK 151.247.44.16:52014 ← free18
- 693ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 693ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 927ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 695ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 696ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 694ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 895ms vless/reality JP 177.3.88.104:46977 ← free18
- 855ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 1535ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 10039ms vless/reality HK 156.226.168.221:35193 ← barabama
- 9182ms vless/reality HK 156.226.168.221:35193 ← barabama
- 7456ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 7716ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 1031ms vless/reality SG 163.128.99.186:443 ← barry-far
- 948ms vless/reality SG 66.90.116.78:443 ← free18
- 958ms vless/reality SG 66.90.116.78:443 ← barry-far
- 943ms vless/reality SG 66.90.116.135:443 ← barabama
- 946ms vless/reality SG 66.90.116.135:443 ← barabama
- 972ms vless/reality SG 163.128.99.186:443 ← barry-far
- 2419ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1435ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1346ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1013ms vless/reality KR 47.80.19.173:2053 ← pattn-verified
- 922ms vless/reality SG 149.88.106.72:52014 ← barabama
- 902ms vless/reality SG 178.83.114.115:52014 ← barry-far
- 2570ms vless/reality SG 146.235.18.14:47776 ← barabama
- 893ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 895ms vless/reality SG 178.83.114.34:52014 ← free18
- 901ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 3545ms vless/reality SG 178.83.114.88:52014 ← free18
- 1193ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1192ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 832ms vless/reality IN 178.212.35.198:443 ← barabama
- 851ms vless/reality IN in.smrtai.top:443 ← barabama
- 880ms vless/reality IN 178.212.35.198:443 ← barabama
- 890ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 882ms vless/reality IN 155.117.141.16:52014 ← free18
- 890ms vless/reality IN 155.117.141.16:52014 ← ghafas-all-plain
- 3698ms vless/reality VN 103.163.24.22:56026 ← barabama
- 3678ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 555ms vless/reality IL 109.66.98.89:443 ← free18
- 737ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 560ms vless/reality SK 196.245.153.104:443 ← barabama
- 1505ms vless/reality EE 79.182.72.146:443 ← barry-far
- 595ms vless/reality RO 46.28.67.55:443 ← barabama
- 606ms vless/reality RO 46.28.67.55:443 ← barabama
- 470ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 476ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 1617ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 440ms vless/reality EE 178.130.46.77:443 ← barabama
- 1562ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1703ms vless/reality NE 196.196.148.85:443 ← barabama
- 3597ms vless/reality AT 45.88.183.55:443 ← barabama
- 730ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 570ms vless/reality EE 79.182.72.87:443 ← free18
- 899ms vless/reality EE 79.182.72.116:443 ← free18
