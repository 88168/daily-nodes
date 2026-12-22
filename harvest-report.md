# 节点收割报告

- 时间：2026-12-22 10:05 UTC
- TCP 预筛存活：5885 个进池；sing-box 真测通过：810/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 81, 1: 98, 2: 2154, 3: 3665}；TCP 存活分层：{0: 68, 1: 87, 2: 1739, 3: 2975}
- 未知地区 Reality：geo 前 1881 -> geo 后 57
- 真测候选分层：{0: 60, 1: 68, 2: 1072}；通过分层：{0: 42, 1: 61, 2: 707}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 60, 2: 68, 3: 22, 4: 1050}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 20, 1: 25, 2: 35}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 22, 1: 25, 2: 33}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 14, 'HK': 6, 'KR': 10, 'SG': 15, 'IN': 4, 'PH': 2, 'ID': 1, 'KH': 1, 'AT': 1, 'AL': 2, 'RO': 2, 'EE': 2, 'SK': 1, 'NE': 1, 'BG': 1, 'BA': 1, 'IL': 2, 'GR': 1, 'LV': 1, 'BE': 3, 'MX': 2, 'LU': 2, 'IE': 2, 'CZ': 1, 'CO': 1, 'EG': 1}（近大陆 HK/TW/JP/SG/KR/MO=45，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'HK'): 6, ('vless', 'KR'): 10, ('vless', 'SG'): 15, ('vless', 'IN'): 4, ('vless', 'PH'): 2, ('vless', 'ID'): 1, ('vless', 'KH'): 1, ('vless', 'AT'): 1, ('vless', 'AL'): 2, ('vless', 'RO'): 2, ('vless', 'EE'): 2, ('vless', 'SK'): 1, ('vless', 'NE'): 1, ('vless', 'BG'): 1, ('vless', 'BA'): 1, ('vless', 'IL'): 2, ('vless', 'GR'): 1, ('vless', 'LV'): 1, ('vless', 'BE'): 3, ('vless', 'MX'): 2, ('vless', 'LU'): 2, ('vless', 'IE'): 2, ('vless', 'CZ'): 1, ('vless', 'CO'): 1, ('vless', 'EG'): 1}
- 延迟 ms：min 244 / median 863 / max 6562

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 939 | 800 |  |
| barry-far | 8994 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 12 | 12 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 129 |  |
| patterniha | 183 | 175 |  |
| tgparse-mixed | 8233 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 455 | 334 |  |
| peasoft | 388 | 80 |  |
| node-sub-zixf | 1423 | 800 |  |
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

- 636ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 645ms vless/reality JP 38.207.136.179:443 ← barabama
- 659ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 642ms vless/reality JP 116.206.93.33:443 ← barabama
- 745ms vless/reality HK 82.24.145.119:443 ← barabama
- 823ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 1908ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 706ms vless/reality JP 82.47.148.16:52014 ← barabama
- 715ms vless/reality JP 82.47.148.25:52014 ← barabama
- 695ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 648ms vless/reality JP 82.41.50.104:20057 ← barabama
- 850ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 923ms vless/reality HK 151.247.44.7:52014 ← barabama
- 900ms vless/reality HK 151.247.44.16:52014 ← node-sub-zixf
- 996ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 1013ms vless/reality JP 140.238.55.215:46935 ← barabama
- 821ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 952ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 962ms vless/reality SG 66.90.116.78:443 ← barabama
- 1250ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1357ms vless/reality SG 140.245.113.33:443 ← barabama
- 1005ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1117ms vless/reality KR 203.227.191.97:443 ← barry-far
- 1084ms vless/reality SG 163.128.98.245:443 ← barry-far
- 1389ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1260ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 796ms vless/reality KR 141.164.54.56:52014 ← pattn-verified
- 798ms vless/reality KR 158.247.239.153:52014 ← pattn-verified
- 799ms vless/reality KR 158.247.218.240:52014 ← pattn-verified
- 809ms vless/reality KR 158.247.233.85:52014 ← pattn-verified
- 817ms vless/reality KR 141.164.37.134:52014 ← pattn-verified
- 863ms vless/reality KR 158.247.197.93:52014 ← pattn-verified
- 835ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 899ms vless/reality SG 178.83.114.52:52014 ← barabama
- 901ms vless/reality SG 178.83.114.88:52014 ← barabama
- 916ms vless/reality SG 149.88.106.72:52014 ← barabama
- 930ms vless/reality SG 178.83.114.34:52014 ← barabama
- 907ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 953ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 1137ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 2373ms vless/reality SG 146.235.18.14:47776 ← barabama
- 6219ms vless/reality HK 82.24.145.31:443 ← barabama
- 6273ms vless/reality JP 23.175.24.78:443 ← barry-far
- 6562ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 4833ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 1206ms vless/reality IN 178.212.35.198:443 ← barabama
- 1385ms vless/reality IN in.smrtai.top:443 ← barabama
- 913ms vless/reality PH 217.119.143.18:52014 ← pattn-verified
- 895ms vless/reality IN 155.117.141.16:52014 ← barabama
- 901ms vless/reality IN 155.117.141.7:52014 ← barabama
- 912ms vless/reality ID 87.229.48.7:52014 ← barabama
- 921ms vless/reality KH 164.37.216.7:52014 ← barabama
- 906ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 464ms vless/reality AT 62.60.239.64:443 ← barry-far
- 566ms vless/reality AL 144.31.129.48:443 ← barry-far
- 481ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 563ms vless/reality RO 46.28.67.55:443 ← barabama
- 488ms vless/reality EE 79.182.72.98:443 ← barry-far
- 571ms vless/reality SK 196.245.153.104:443 ← barabama
- 625ms vless/reality NE 196.196.148.85:443 ← barabama
- 669ms vless/reality EE 79.182.72.77:443 ← barabama
- 587ms vless/reality RO 79.108.166.145:443 ← barry-far
- 743ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1457ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1354ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 1686ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 1555ms vless/reality GR 85.90.197.220:443 ← barabama
- 2089ms vless/reality LV 94.183.234.245:443 ← barabama
- 446ms vless/reality BE 82.152.192.7:52014 ← pattn-verified
- 262ms vless/reality MX 151.242.20.34:52014 ← node-sub-zixf
- 392ms vless/reality LU 158.173.198.7:52014 ← pattn-verified
- 305ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 315ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 445ms vless/reality BE 82.152.192.176:52014 ← pattn-verified
- 244ms vless/reality MX 151.242.20.7:52014 ← node-sub-zixf
- 466ms vless/reality CZ 91.146.124.16:52014 ← pattn-verified
- 432ms vless/reality BE 82.152.192.160:52014 ← barabama
- 400ms vless/reality LU leviko-lu9294.shopingggg.ir:52014 ← ghafas-all-plain
- 368ms vless/reality CO 78.105.114.7:52014 ← pattn-verified
- 375ms vless/reality EG 87.83.235.16:52014 ← pattn-verified
