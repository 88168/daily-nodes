# 节点收割报告

- 时间：2026-12-18 22:26 UTC
- TCP 预筛存活：3787 个进池；sing-box 真测通过：471/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 59, 1: 50, 2: 1567, 3: 2173}；TCP 存活分层：{0: 47, 1: 37, 2: 1210, 3: 1903}
- 未知地区 Reality：geo 前 1154 -> geo 后 27
- 真测候选分层：{0: 47, 1: 20, 2: 733}；通过分层：{0: 36, 1: 18, 2: 417}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 47, 2: 20, 3: 14, 4: 719}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 31, 1: 18, 2: 31}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 18, 'HK': 13, 'SG': 14, 'KR': 4, 'IN': 6, 'VN': 2, 'KH': 1, 'IL': 3, 'EE': 6, 'BG': 1, 'SK': 1, 'RO': 2, 'AL': 2, 'NE': 2, 'AT': 1, 'LV': 1, 'LU': 1, 'BE': 1, 'GR': 1}（近大陆 HK/TW/JP/SG/KR/MO=49，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'HK'): 13, ('vless', 'SG'): 14, ('vless', 'KR'): 4, ('vless', 'IN'): 6, ('vless', 'VN'): 2, ('vless', 'KH'): 1, ('vless', 'IL'): 3, ('vless', 'EE'): 6, ('vless', 'BG'): 1, ('vless', 'SK'): 1, ('vless', 'RO'): 2, ('vless', 'AL'): 2, ('vless', 'NE'): 2, ('vless', 'AT'): 1, ('vless', 'LV'): 1, ('vless', 'LU'): 1, ('vless', 'BE'): 1, ('vless', 'GR'): 1}
- 延迟 ms：min 504 / median 812 / max 6697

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
| openproxylist | 149 | 144 |  |
| patterniha | 30 | 12 |  |
| tgparse-mixed | 8231 | 400 |  |
| lemonnova-nodes | 24 | 24 |  |
| free18 | 517 | 400 |  |
| barabama | 1997 | 400 |  |
| ermaozi | 442 | 337 |  |
| peasoft | 355 | 74 |  |
| node-sub-zixf | 1379 | 400 |  |
| free-nodes | 61 | 37 |  |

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

- 566ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 563ms vless/reality JP 103.137.215.121:443 ← barabama
- 563ms vless/reality JP 158.101.151.157:443 ← barabama
- 564ms vless/reality JP 103.137.215.121:443 ← barabama
- 571ms vless/reality JP 38.207.136.179:443 ← barabama
- 584ms vless/reality JP 116.206.93.33:443 ← barabama
- 623ms vless/reality JP 116.206.93.33:443 ← barabama
- 572ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 690ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 1055ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 809ms vless/reality HK 82.24.145.31:443 ← barabama
- 638ms vless/reality HK 82.24.145.172:443 ← tgparse-mixed
- 683ms vless/reality HK 82.24.145.222:443 ← tgparse-mixed
- 630ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 623ms vless/reality JP 82.47.148.34:52014 ← free18
- 629ms vless/reality JP 82.47.148.7:52014 ← free18
- 629ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 616ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 625ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 3361ms vless/reality HK 151.247.44.16:52014 ← free18
- 866ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 765ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 2346ms vless/reality JP 177.3.88.104:46977 ← free18
- 4595ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 4488ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 2415ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 3182ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 6664ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6416ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6697ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 6696ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 859ms vless/reality SG 163.128.99.186:443 ← barry-far
- 854ms vless/reality SG 66.90.116.78:443 ← free18
- 852ms vless/reality SG 163.128.99.186:443 ← barry-far
- 854ms vless/reality SG 66.90.116.78:443 ← barry-far
- 859ms vless/reality SG 66.90.116.135:443 ← barabama
- 865ms vless/reality SG 66.90.116.135:443 ← barabama
- 1059ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1250ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1227ms vless/reality KR 141.164.34.105:8443 ← barabama
- 752ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 916ms vless/reality KR 47.80.19.173:2053 ← pattn-verified
- 803ms vless/reality SG 149.88.106.72:52014 ← barabama
- 808ms vless/reality SG 178.83.114.34:52014 ← free18
- 809ms vless/reality SG 178.83.114.88:52014 ← free18
- 844ms vless/reality SG 178.83.114.52:52014 ← ghafas-all-plain
- 809ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 810ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 1288ms vless/reality SG 146.235.18.14:47776 ← barabama
- 915ms vless/reality IN 178.212.35.198:443 ← barabama
- 919ms vless/reality IN 178.212.35.198:443 ← barabama
- 920ms vless/reality IN in.smrtai.top:443 ← barabama
- 819ms vless/reality IN 155.117.141.16:52014 ← free18
- 812ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 829ms vless/reality IN 155.117.141.16:52014 ← ghafas-all-plain
- 5168ms vless/reality VN 103.163.24.22:56026 ← barabama
- 5167ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 818ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 634ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 629ms vless/reality IL 109.66.98.89:443 ← free18
- 1283ms vless/reality EE 79.182.72.146:443 ← barry-far
- 807ms vless/reality BG 195.123.226.21:443 ← barry-far
- 701ms vless/reality SK 196.245.153.104:443 ← barabama
- 708ms vless/reality RO 46.28.67.55:443 ← barabama
- 589ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 596ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 538ms vless/reality EE 178.130.46.77:443 ← barabama
- 809ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 778ms vless/reality EE 79.182.72.116:443 ← free18
- 2055ms vless/reality RO 46.28.67.55:443 ← barabama
- 1788ms vless/reality NE 196.196.148.85:443 ← barabama
- 1751ms vless/reality NE 196.196.148.85:443 ← barabama
- 1400ms vless/reality AT 45.88.183.55:443 ← barabama
- 670ms vless/reality EE 79.182.72.87:443 ← free18
- 5103ms vless/reality LV 72.56.53.26:443 ← barry-far
- 504ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 506ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 528ms vless/reality BE 82.152.192.93:52014 ← pattn-verified
- 5139ms vless/reality IL 109.66.98.63:443 ← free18
- 674ms vless/reality GR 85.90.197.220:443 ← tgparse-mixed
