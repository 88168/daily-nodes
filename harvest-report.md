# 节点收割报告

- 时间：2026-12-19 11:58 UTC
- TCP 预筛存活：5934 个进池；sing-box 真测通过：728/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 66, 1: 70, 2: 2376, 3: 3488}；TCP 存活分层：{0: 56, 1: 53, 2: 1861, 3: 2955}
- 未知地区 Reality：geo 前 1835 -> geo 后 68
- 真测候选分层：{0: 55, 1: 40, 2: 1105}；通过分层：{0: 42, 1: 37, 2: 649}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 55, 1: 2, 2: 40, 3: 20, 4: 1083}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 33, 1: 28, 2: 19}；QX 专用 80 个（含 reality+ws 3 个），分层 {0: 36, 1: 28, 2: 16}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 21, 'HK': 12, 'SG': 23, 'KR': 5, 'IN': 8, 'KH': 1, 'BG': 1, 'PH': 1, 'ID': 1, 'EE': 3, 'AL': 2, 'LV': 1, 'SK': 1}（近大陆 HK/TW/JP/SG/KR/MO=61，亚洲其它=11，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 21, ('vless', 'HK'): 12, ('vless', 'SG'): 23, ('vless', 'KR'): 5, ('vless', 'IN'): 8, ('vless', 'KH'): 1, ('vless', 'BG'): 1, ('vless', 'PH'): 1, ('vless', 'ID'): 1, ('vless', 'EE'): 3, ('vless', 'AL'): 2, ('vless', 'LV'): 1, ('vless', 'SK'): 1}
- 延迟 ms：min 560 / median 816 / max 7661

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 852 | 800 |  |
| barry-far | 8791 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 18 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 88 |  |
| patterniha | 30 | 12 |  |
| tgparse-mixed | 8215 | 800 |  |
| lemonnova-nodes | 28 | 23 |  |
| free18 | 418 | 416 |  |
| barabama | 4535 | 800 |  |
| ermaozi | 415 | 289 |  |
| peasoft | 360 | 99 |  |
| node-sub-zixf | 1369 | 800 |  |
| free-nodes | 61 | 23 |  |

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

- 584ms vless/reality JP 103.137.215.121:443 ← barry-far
- 899ms vless/reality HK 82.24.145.222:443 ← barry-far
- 560ms vless/reality JP 158.101.151.157:443 ← barabama
- 563ms vless/reality JP 158.101.151.157:443 ← barabama
- 572ms vless/reality JP 116.206.93.33:443 ← barabama
- 575ms vless/reality JP 38.207.136.179:443 ← barabama
- 579ms vless/reality JP 103.137.215.121:443 ← barabama
- 615ms vless/reality JP 116.206.93.33:443 ← barabama
- 562ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 664ms vless/reality HK 82.24.145.31:443 ← barabama
- 751ms vless/reality HK 210.0.244.253:443 ← barabama
- 768ms vless/reality HK 82.24.145.46:443 ← barabama
- 801ms vless/reality HK 82.24.145.46:443 ← barry-far
- 803ms vless/reality HK 82.24.145.222:443 ← barabama
- 833ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 759ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 778ms vless/reality HK 151.247.44.16:52014 ← free18
- 618ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 709ms vless/reality JP 82.47.148.25:52014 ← barabama
- 715ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 723ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 714ms vless/reality JP 82.47.148.7:52014 ← node-sub-zixf
- 614ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 4902ms vless/reality JP 82.47.148.34:52014 ← free18
- 750ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 1048ms vless/reality HK 151.247.44.7:52014 ← barabama
- 1126ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 5804ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 6043ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 7661ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 578ms vless/reality JP 82.41.50.104:20057 ← barabama
- 3733ms vless/reality JP 140.238.55.215:46935 ← barabama
- 3630ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 905ms vless/reality SG 66.90.116.78:443 ← free18
- 882ms vless/reality SG 66.90.116.78:443 ← barry-far
- 873ms vless/reality SG 66.90.116.135:443 ← barabama
- 877ms vless/reality SG 66.90.116.135:443 ← barabama
- 5324ms vless/reality SG 5.34.177.164:443 ← barry-far
- 6239ms vless/reality SG 5.34.177.164:443 ← barabama
- 1312ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1320ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 744ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 756ms vless/reality KR 8.220.198.29:443 ← barabama
- 1053ms vless/reality SG 140.245.113.33:443 ← barabama
- 804ms vless/reality SG 178.83.114.34:52014 ← free18
- 811ms vless/reality SG 178.83.114.88:52014 ← free18
- 811ms vless/reality SG 178.83.114.88:52014 ← barabama
- 816ms vless/reality SG 178.83.114.52:52014 ← barabama
- 817ms vless/reality SG 149.88.106.72:52014 ← barabama
- 871ms vless/reality SG 149.88.106.72:52014 ← barabama
- 922ms vless/reality KR 47.80.19.173:2053 ← barabama
- 812ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 1297ms vless/reality SG 146.235.18.14:47776 ← barabama
- 5279ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 810ms vless/reality SG 178.83.114.115:52014 ← pattn-verified
- 812ms vless/reality SG 178.83.114.25:52014 ← pattn-verified
- 845ms vless/reality SG 178.83.114.61:52014 ← ermaozi
- 1207ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1102ms vless/reality SG 103.106.229.177:21002 ← node-sub-zixf
- 3017ms vless/reality SG j7shlf7de.szf-1ebtukit4v5o-node.552213.xyz:25105 ← ghafas-all-plain
- 2986ms vless/reality SG p46v816ze.szf-1ebtukit4v5o-node.552213.xyz:25105 ← ghafas-all-plain
- 1048ms vless/reality IN 178.212.35.198:443 ← barabama
- 1034ms vless/reality IN in.smrtai.top:443 ← barabama
- 1027ms vless/reality IN in.smrtai.top:443 ← barabama
- 1048ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 812ms vless/reality IN 155.117.141.16:52014 ← free18
- 817ms vless/reality IN 155.117.141.16:52014 ← pattn-verified
- 807ms vless/reality IN 155.117.141.7:52014 ← barabama
- 816ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 821ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 702ms vless/reality BG 195.123.226.21:443 ← barry-far
- 804ms vless/reality PH 217.119.143.9:52014 ← ghafas-all-plain
- 819ms vless/reality ID 87.229.48.7:52014 ← ghafas-all-plain
- 563ms vless/reality EE 178.130.46.77:443 ← barabama
- 4874ms vless/reality AL 144.31.129.48:443 ← barry-far
- 2208ms vless/reality EE 79.182.72.146:443 ← barry-far
- 593ms vless/reality EE 178.130.46.77:443 ← barabama
- 726ms vless/reality LV 72.56.53.26:443 ← barry-far
- 661ms vless/reality AL 144.31.129.48:443 ← barry-far
- 664ms vless/reality SK 196.245.153.104:443 ← barabama
