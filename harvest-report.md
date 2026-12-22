# 节点收割报告

- 时间：2026-12-22 01:05 UTC
- TCP 预筛存活：5782 个进池；sing-box 真测通过：813/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 75, 1: 82, 2: 2003, 3: 3730}；TCP 存活分层：{0: 60, 1: 72, 2: 1558, 3: 3065}
- 未知地区 Reality：geo 前 1702 -> geo 后 61
- 真测候选分层：{0: 55, 1: 60, 2: 1085}；通过分层：{0: 42, 1: 54, 2: 717}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 55, 2: 60, 3: 21, 4: 1064}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 28, 2: 29}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 25, 1: 28, 2: 27}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 16, 'HK': 7, 'KR': 11, 'SG': 16, 'TW': 1, 'IN': 4, 'MY': 1, 'KH': 1, 'ID': 1, 'PH': 2, 'AT': 2, 'EE': 3, 'AL': 1, 'SK': 1, 'LV': 2, 'RO': 2, 'GR': 1, 'BG': 1, 'NE': 2, 'IL': 2, 'IE': 1, 'MX': 2}（近大陆 HK/TW/JP/SG/KR/MO=51，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'HK'): 7, ('vless', 'KR'): 11, ('vless', 'SG'): 16, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'MY'): 1, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 2, ('vless', 'AT'): 2, ('vless', 'EE'): 3, ('vless', 'AL'): 1, ('vless', 'SK'): 1, ('vless', 'LV'): 2, ('vless', 'RO'): 2, ('vless', 'GR'): 1, ('vless', 'BG'): 1, ('vless', 'NE'): 2, ('vless', 'IL'): 2, ('vless', 'IE'): 1, ('vless', 'MX'): 2}
- 延迟 ms：min 245 / median 903 / max 7464

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 882 | 800 |  |
| barry-far | 9073 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 122 |  |
| patterniha | 183 | 111 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 455 | 341 |  |
| peasoft | 399 | 0 |  |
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

- 688ms vless/reality JP 158.101.151.157:443 ← barabama
- 718ms vless/reality JP 116.206.93.33:443 ← barabama
- 724ms vless/reality JP 103.137.215.121:443 ← barabama
- 752ms vless/reality JP 38.207.136.179:443 ← barabama
- 761ms vless/reality HK 82.24.145.119:443 ← barabama
- 688ms vless/reality JP 104.192.82.52:443 ← node-sub-zixf
- 803ms vless/reality JP 23.175.24.62:443 ← barry-far
- 750ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 1537ms vless/reality HK 82.24.145.31:443 ← barabama
- 1075ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 2195ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 745ms vless/reality JP 82.47.148.25:52014 ← barabama
- 757ms vless/reality JP 82.47.148.7:52014 ← barabama
- 759ms vless/reality JP 82.47.148.16:52014 ← barabama
- 739ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 604ms vless/reality JP 82.41.50.104:20057 ← barabama
- 900ms vless/reality HK 151.247.44.7:52014 ← barabama
- 905ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 826ms vless/reality KR 8.220.198.29:443 ← barabama
- 1020ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 951ms vless/reality SG 66.90.116.78:443 ← barabama
- 999ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1005ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1179ms vless/reality SG 140.245.113.33:443 ← barabama
- 1029ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 997ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1028ms vless/reality KR 47.80.19.173:2053 ← barabama
- 1469ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1348ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 927ms vless/reality SG 178.83.114.88:52014 ← barabama
- 678ms vless/reality TW 136.176.200.7:52014 ← node-sub-zixf
- 942ms vless/reality SG 178.83.114.52:52014 ← barabama
- 953ms vless/reality SG 178.83.114.34:52014 ← barabama
- 1337ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1004ms vless/reality SG 149.88.106.72:52014 ← barabama
- 949ms vless/reality KR 141.164.34.105:52014 ← ghafas-all-plain
- 1349ms vless/reality SG 146.235.18.14:47776 ← barabama
- 987ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 920ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 926ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 943ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 946ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 950ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 953ms vless/reality KR 158.247.197.93:52014 ← node-sub-zixf
- 992ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 1003ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 4133ms vless/reality JP 23.175.24.78:443 ← barry-far
- 7464ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 5816ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 5951ms vless/reality JP 140.238.55.215:46935 ← barabama
- 820ms vless/reality IN in.smrtai.top:443 ← barabama
- 821ms vless/reality IN 178.212.35.198:443 ← barabama
- 6674ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 2241ms vless/reality MY 104.233.251.173:443 ← ermaozi
- 888ms vless/reality KH 164.37.216.7:52014 ← barabama
- 895ms vless/reality ID 87.229.48.7:52014 ← barabama
- 899ms vless/reality IN 155.117.141.16:52014 ← barabama
- 903ms vless/reality IN 155.117.141.7:52014 ← barabama
- 901ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 886ms vless/reality PH 217.119.143.18:52014 ← ghafas-all-plain
- 460ms vless/reality AT 62.60.239.64:443 ← barry-far
- 454ms vless/reality EE 79.182.72.77:443 ← barabama
- 411ms vless/reality EE 185.88.37.245:443 ← barry-far
- 552ms vless/reality AL 144.31.129.48:443 ← barry-far
- 554ms vless/reality SK 196.245.153.104:443 ← barabama
- 617ms vless/reality LV 94.183.234.245:443 ← pattn-verified
- 563ms vless/reality RO 46.28.67.55:443 ← barabama
- 590ms vless/reality GR 85.90.197.220:443 ← barry-far
- 517ms vless/reality LV 72.56.53.26:443 ← barry-far
- 640ms vless/reality BG 195.123.226.21:443 ← barry-far
- 620ms vless/reality NE 196.196.148.85:443 ← barabama
- 697ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 617ms vless/reality RO 79.108.166.145:443 ← barabama
- 759ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 1294ms vless/reality AT 45.88.183.55:443 ← ermaozi
- 2074ms vless/reality EE 79.182.72.146:443 ← barry-far
- 402ms vless/reality IE 212.80.221.206:3939 ← tgparse-mixed
- 1824ms vless/reality NE 196.196.148.187:443 ← barry-far
- 245ms vless/reality MX 151.242.20.7:52014 ← node-sub-zixf
- 255ms vless/reality MX 151.242.20.34:52014 ← node-sub-zixf
