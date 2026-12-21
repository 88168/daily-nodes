# 节点收割报告

- 时间：2026-12-21 14:21 UTC
- TCP 预筛存活：5755 个进池；sing-box 真测通过：780/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 75, 1: 75, 2: 2047, 3: 3669}；TCP 存活分层：{0: 63, 1: 66, 2: 1622, 3: 3183}
- 未知地区 Reality：geo 前 1749 -> geo 后 59
- 真测候选分层：{0: 58, 1: 51, 2: 1091}；通过分层：{0: 43, 1: 44, 2: 693}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 51, 3: 21, 4: 1070}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 22, 1: 18, 2: 40}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 24, 1: 18, 2: 38}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 14, 'HK': 8, 'SG': 13, 'KR': 5, 'IN': 5, 'KH': 1, 'ID': 1, 'PH': 1, 'AT': 1, 'AL': 1, 'LV': 3, 'SK': 3, 'NE': 1, 'RO': 2, 'GR': 1, 'BG': 2, 'EE': 3, 'BA': 1, 'IE': 3, 'HU': 1, 'BE': 3, 'NP': 2, 'CZ': 1, 'HR': 2, 'NO': 2}（近大陆 HK/TW/JP/SG/KR/MO=40，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 14, ('vless', 'HK'): 8, ('vless', 'SG'): 13, ('vless', 'KR'): 5, ('vless', 'IN'): 5, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 1, ('vless', 'AT'): 1, ('vless', 'AL'): 1, ('vless', 'LV'): 3, ('vless', 'SK'): 3, ('vless', 'NE'): 1, ('vless', 'RO'): 2, ('vless', 'GR'): 1, ('vless', 'BG'): 2, ('vless', 'EE'): 3, ('vless', 'BA'): 1, ('vless', 'IE'): 3, ('vless', 'HU'): 1, ('vless', 'BE'): 3, ('vless', 'NP'): 2, ('vless', 'CZ'): 1, ('vless', 'HR'): 2, ('vless', 'NO'): 2}
- 延迟 ms：min 164 / median 734 / max 6870

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 837 | 800 |  |
| barry-far | 9102 | 800 |  |
| ghafas-all-plain | 1500 | 800 |  |
| pawdroid | 9 | 7 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 113 |  |
| patterniha | 117 | 117 |  |
| tgparse-mixed | 8506 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 500 | 371 |  |
| peasoft | 372 | 105 |  |
| node-sub-zixf | 1419 | 800 |  |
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

- 419ms vless/reality JP 116.206.93.33:443 ← barabama
- 422ms vless/reality JP 38.207.136.179:443 ← barabama
- 426ms vless/reality JP 158.101.151.157:443 ← barabama
- 610ms vless/reality HK 210.0.244.253:443 ← barabama
- 437ms vless/reality JP 23.175.24.62:443 ← barry-far
- 1511ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 1264ms vless/reality JP 23.175.24.80:443 ← pattn-verified
- 1021ms vless/reality HK 82.24.145.119:443 ← barabama
- 618ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 475ms vless/reality JP 82.47.148.25:52014 ← barabama
- 479ms vless/reality JP 82.47.148.7:52014 ← barabama
- 541ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 414ms vless/reality JP 82.41.50.104:20057 ← barabama
- 555ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 726ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 788ms vless/reality JP 140.238.55.215:46935 ← barabama
- 812ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 753ms vless/reality HK 187.54.52.254:15670 ← ghafas-all-plain
- 679ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 838ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 981ms vless/reality SG 163.128.98.104:443 ← pattn-verified
- 734ms vless/reality SG 66.90.116.78:443 ← barabama
- 735ms vless/reality SG 66.90.116.135:443 ← barabama
- 809ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 766ms vless/reality KR 203.227.191.97:443 ← barabama
- 1481ms vless/reality KR 8.220.198.29:443 ← barabama
- 1390ms vless/reality SG 140.245.113.33:443 ← barabama
- 1217ms vless/reality KR 141.164.34.105:8443 ← barabama
- 2135ms vless/reality KR 47.80.19.173:2053 ← barabama
- 658ms vless/reality SG 178.83.114.52:52014 ← barabama
- 675ms vless/reality SG 178.83.114.34:52014 ← barabama
- 676ms vless/reality SG 178.83.114.88:52014 ← barabama
- 682ms vless/reality SG 149.88.106.72:52014 ← barabama
- 599ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 713ms vless/reality SG 149.88.107.38:52014 ← ghafas-all-plain
- 1146ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 979ms vless/reality SG 103.106.229.177:21001 ← node-sub-zixf
- 1115ms vless/reality SG 146.235.18.14:47776 ← barabama
- 5711ms vless/reality JP 23.175.24.78:443 ← barry-far
- 6870ms vless/reality HK 82.24.145.31:443 ← barabama
- 1136ms vless/reality IN in.smrtai.top:443 ← pattn-verified
- 959ms vless/reality IN 178.212.35.198:443 ← barabama
- 1175ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 636ms vless/reality IN 155.117.141.16:52014 ← barabama
- 638ms vless/reality KH 164.37.216.7:52014 ← barabama
- 643ms vless/reality ID 87.229.48.7:52014 ← barabama
- 649ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 699ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 684ms vless/reality AT 62.60.239.64:443 ← pattn-verified
- 712ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 793ms vless/reality LV 72.56.53.26:443 ← barry-far
- 838ms vless/reality SK 196.245.153.104:443 ← barabama
- 851ms vless/reality NE 196.196.148.85:443 ← barabama
- 776ms vless/reality RO 46.28.67.55:443 ← barry-far
- 922ms vless/reality GR 85.90.197.220:443 ← barabama
- 868ms vless/reality RO 79.108.166.145:443 ← barry-far
- 1112ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1551ms vless/reality SK 196.245.153.111:443 ← barabama
- 1729ms vless/reality EE 79.182.72.77:443 ← barabama
- 1222ms vless/reality BA 45.8.147.155:443 ← barry-far
- 1608ms vless/reality LV 94.183.234.245:443 ← openproxylist
- 164ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 170ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 2200ms vless/reality EE 79.182.72.146:443 ← barabama
- 614ms vless/reality EE 158.173.197.7:52014 ← pattn-verified
- 712ms vless/reality HU 87.229.35.7:52014 ← pattn-verified
- 623ms vless/reality IE 151.245.149.7:52014 ← barabama
- 666ms vless/reality BE 82.152.192.30:52014 ← barabama
- 645ms vless/reality NP 147.136.86.7:52014 ← node-sub-zixf
- 650ms vless/reality NP 147.136.86.16:52014 ← node-sub-zixf
- 731ms vless/reality CZ 91.146.124.16:52014 ← barabama
- 733ms vless/reality HR 82.47.142.7:52014 ← barabama
- 598ms vless/reality LV 87.82.206.16:52014 ← ghafas-all-plain
- 741ms vless/reality HR 82.47.142.16:52014 ← barabama
- 653ms vless/reality BE 82.152.192.224:52014 ← barabama
- 914ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 764ms vless/reality NO 82.40.51.16:52014 ← barabama
- 664ms vless/reality BE 82.152.192.176:52014 ← barabama
- 812ms vless/reality NO 82.40.51.7:52014 ← barabama
- 732ms vless/reality SK 178.83.150.16:52014 ← barabama
