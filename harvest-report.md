# 节点收割报告

- 时间：2026-12-17 19:43 UTC
- TCP 预筛存活：3758 个进池；sing-box 真测通过：431/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 61, 1: 60, 2: 1239, 3: 2458}；TCP 存活分层：{0: 40, 1: 39, 2: 919, 3: 2051}
- 未知地区 Reality：geo 前 1021 -> geo 后 24
- 真测候选分层：{0: 38, 1: 34, 2: 728}；通过分层：{0: 30, 1: 28, 2: 373}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 38, 2: 34, 3: 14, 4: 714}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 25, 1: 19, 2: 36}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 12, 'SG': 15, 'KR': 4, 'IN': 5, 'VN': 2, 'RO': 2, 'EE': 7, 'NE': 3, 'BG': 2, 'SK': 2, 'AT': 2, 'IL': 3, 'NG': 1, 'AL': 2, 'BA': 2, 'KZ': 1, 'GR': 1, 'IS': 1}（近大陆 HK/TW/JP/SG/KR/MO=44，亚洲其它=7，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 12, ('vless', 'SG'): 15, ('vless', 'KR'): 4, ('vless', 'IN'): 5, ('vless', 'VN'): 2, ('vless', 'RO'): 2, ('vless', 'EE'): 7, ('vless', 'NE'): 3, ('vless', 'BG'): 2, ('vless', 'SK'): 2, ('vless', 'AT'): 2, ('vless', 'IL'): 3, ('vless', 'NG'): 1, ('vless', 'AL'): 2, ('vless', 'BA'): 2, ('vless', 'KZ'): 1, ('vless', 'GR'): 1, ('vless', 'IS'): 1}
- 延迟 ms：min 505 / median 1065 / max 8838

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 865 | 400 |  |
| barry-far | 8934 | 400 |  |
| ghafas-all-plain | 1491 | 400 |  |
| pawdroid | 17 | 15 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 148 |  |
| patterniha | 78 | 47 |  |
| tgparse-mixed | 8376 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 384 | 382 |  |
| barabama | 3055 | 400 |  |
| ermaozi | 431 | 305 |  |
| peasoft | 378 | 97 |  |
| node-sub-zixf | 1175 | 400 |  |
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

- 581ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 561ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 560ms vless/reality JP 38.207.136.179:443 ← barabama
- 564ms vless/reality JP 103.137.215.121:443 ← barabama
- 568ms vless/reality JP 158.101.151.157:443 ← barabama
- 572ms vless/reality JP 116.206.93.33:443 ← barabama
- 598ms vless/reality JP 116.206.93.33:443 ← barabama
- 568ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 693ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 795ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 7951ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 3815ms vless/reality JP 31.76.91.98:443 ← barry-far
- 3502ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 765ms vless/reality HK 8.217.1.203:8443 ← barabama
- 6751ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1065ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 728ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 739ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 5485ms vless/reality HK 8.210.92.38:443 ← barry-far
- 8838ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 752ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 5834ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6053ms vless/reality HK 156.226.168.221:35193 ← barabama
- 5772ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 5880ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 888ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 963ms vless/reality SG 163.128.99.186:443 ← barry-far
- 914ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 861ms vless/reality SG 66.90.116.78:443 ← free18
- 743ms vless/reality KR 8.220.198.29:443 ← barabama
- 875ms vless/reality SG 140.245.113.33:443 ← barabama
- 913ms vless/reality SG 66.90.116.135:443 ← barabama
- 1108ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 771ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1516ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1458ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1222ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1313ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 807ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 821ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 1105ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1105ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 2285ms vless/reality SG 146.235.18.14:47776 ← barabama
- 2268ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 934ms vless/reality IN 178.212.35.198:443 ← barabama
- 973ms vless/reality IN 178.212.35.198:443 ← barabama
- 1043ms vless/reality IN in.smrtai.top:443 ← barabama
- 1011ms vless/reality IN in.smrtai.top:443 ← barabama
- 6461ms vless/reality VN 103.163.24.22:56026 ← barabama
- 5930ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 814ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 993ms vless/reality RO 46.28.67.55:443 ← barabama
- 1018ms vless/reality RO 46.28.67.55:443 ← barabama
- 1021ms vless/reality EE 79.182.72.146:443 ← barry-far
- 770ms vless/reality NE 196.196.148.85:443 ← tgparse-mixed
- 1012ms vless/reality BG 195.123.226.21:443 ← barry-far
- 892ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 536ms vless/reality EE 178.130.46.77:443 ← node-sub-zixf
- 777ms vless/reality NE 196.196.148.85:443 ← barabama
- 800ms vless/reality EE 79.182.72.116:443 ← barabama
- 660ms vless/reality SK 196.245.153.104:443 ← barabama
- 1776ms vless/reality AT 45.88.183.55:443 ← barabama
- 4949ms vless/reality NE 196.196.148.187:443 ← barabama
- 1695ms vless/reality AT 45.88.183.55:443 ← barabama
- 2669ms vless/reality EE 79.182.72.146:443 ← free18
- 1281ms vless/reality EE 178.130.46.77:443 ← pattn-verified
- 5639ms vless/reality IL 76574ct.nl8.h1clayd.click:443 ← pawdroid
- 4065ms vless/reality IL 76574ct.nl8.h1clayd.click:443 ← pawdroid
- 2440ms vless/reality NG 196.196.149.4:443 ← barabama
- 4030ms vless/reality SK 196.245.153.111:443 ← barabama
- 1709ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 4039ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 2569ms vless/reality IL 109.66.98.89:443 ← pattn-verified
- 1890ms vless/reality BA 45.8.147.155:443 ← pattn-verified
- 3403ms vless/reality EE 79.182.72.77:443 ← barry-far
- 6075ms vless/reality BG 195.123.226.21:443 ← barabama
- 2752ms vless/reality KZ 176.12.79.55:443 ← barabama
- 4242ms vless/reality GR 85.90.197.220:443 ← tgparse-mixed
- 3231ms vless/reality BA 45.8.147.155:443 ← tgparse-mixed
- 505ms vless/reality IS 158.173.199.16:52014 ← ermaozi
