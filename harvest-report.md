# 节点收割报告

- 时间：2026-12-19 21:14 UTC
- TCP 预筛存活：5938 个进池；sing-box 真测通过：738/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 63, 2: 2309, 3: 3560}；TCP 存活分层：{0: 59, 1: 50, 2: 1821, 3: 2788}
- 未知地区 Reality：geo 前 1774 -> geo 后 66
- 真测候选分层：{0: 57, 1: 39, 2: 1104}；通过分层：{0: 36, 1: 37, 2: 665}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 39, 3: 18, 4: 1086}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 24, 1: 28, 2: 28}；QX 专用 80 个（含 reality+ws 6 个），分层 {0: 30, 1: 28, 2: 22}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 17, 'HK': 7, 'SG': 23, 'KR': 5, 'IN': 8, 'KH': 1, 'ID': 1, 'PH': 1, 'BG': 2, 'AL': 2, 'LV': 1, 'EE': 8, 'IL': 1, 'NE': 1, 'SK': 1, 'AT': 1}（近大陆 HK/TW/JP/SG/KR/MO=52，亚洲其它=11，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 17, ('vless', 'HK'): 7, ('vless', 'SG'): 23, ('vless', 'KR'): 5, ('vless', 'IN'): 8, ('vless', 'KH'): 1, ('vless', 'ID'): 1, ('vless', 'PH'): 1, ('vless', 'BG'): 2, ('vless', 'AL'): 2, ('vless', 'LV'): 1, ('vless', 'EE'): 8, ('vless', 'IL'): 1, ('vless', 'NE'): 1, ('vless', 'SK'): 1, ('vless', 'AT'): 1}
- 延迟 ms：min 527 / median 809 / max 4982

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 897 | 800 |  |
| barry-far | 9095 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 17 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 130 |  |
| patterniha | 54 | 25 |  |
| tgparse-mixed | 8535 | 800 |  |
| lemonnova-nodes | 28 | 25 |  |
| free18 | 418 | 415 |  |
| barabama | 4535 | 800 |  |
| ermaozi | 423 | 324 |  |
| peasoft | 367 | 110 |  |
| node-sub-zixf | 1386 | 800 |  |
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

- 615ms vless/reality JP 103.137.215.121:443 ← barry-far
- 563ms vless/reality JP 158.101.151.157:443 ← barabama
- 564ms vless/reality JP 38.207.136.179:443 ← barabama
- 567ms vless/reality JP 103.137.215.121:443 ← barabama
- 604ms vless/reality HK 82.24.145.31:443 ← barabama
- 568ms vless/reality JP 158.101.151.157:443 ← node-sub-zixf
- 569ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 738ms vless/reality HK 210.0.244.253:443 ← barabama
- 764ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 626ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 703ms vless/reality JP 82.47.148.34:52014 ← free18
- 751ms vless/reality HK 151.247.44.16:52014 ← free18
- 631ms vless/reality JP 82.47.148.34:52014 ← node-sub-zixf
- 704ms vless/reality JP 82.47.148.25:52014 ← barabama
- 708ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 712ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 757ms vless/reality HK 151.247.44.7:52014 ← barabama
- 756ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 786ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 584ms vless/reality JP 82.41.50.104:20057 ← barabama
- 1174ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 1970ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 932ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 945ms vless/reality JP 140.238.55.215:46935 ← barabama
- 870ms vless/reality SG 66.90.116.78:443 ← free18
- 854ms vless/reality SG 66.90.116.78:443 ← barabama
- 859ms vless/reality SG 66.90.116.135:443 ← node-sub-zixf
- 962ms vless/reality SG 66.90.116.135:443 ← barabama
- 4982ms vless/reality SG 5.34.177.164:443 ← barry-far
- 4449ms vless/reality SG 5.34.177.164:443 ← barabama
- 751ms vless/reality KR 8.220.198.29:443 ← barabama
- 869ms vless/reality SG 163.128.99.186:443 ← barry-far
- 886ms vless/reality SG 140.245.113.33:443 ← barabama
- 1301ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1317ms vless/reality KR 141.164.34.105:8443 ← barabama
- 840ms vless/reality SG 163.128.99.186:443 ← barry-far
- 841ms vless/reality SG 163.128.98.104:443 ← barry-far
- 2080ms vless/reality KR 47.80.19.173:2053 ← barry-far
- 2579ms vless/reality KR 47.80.19.173:2053 ← barabama
- 803ms vless/reality SG 178.83.114.34:52014 ← free18
- 804ms vless/reality SG 178.83.114.88:52014 ← free18
- 806ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 816ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 809ms vless/reality SG 178.83.114.52:52014 ← barabama
- 811ms vless/reality SG 149.88.106.72:52014 ← barabama
- 805ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 814ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 808ms vless/reality SG 178.83.114.25:52014 ← barabama
- 813ms vless/reality SG 178.83.114.115:52014 ← barabama
- 1241ms vless/reality SG 146.235.18.14:47776 ← barabama
- 811ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 1273ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 887ms vless/reality IN 178.212.35.198:443 ← barabama
- 959ms vless/reality IN in.smrtai.top:443 ← barabama
- 935ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 1032ms vless/reality IN in.smrtai.top:443 ← barabama
- 808ms vless/reality IN 155.117.141.16:52014 ← free18
- 811ms vless/reality IN 155.117.141.16:52014 ← barabama
- 814ms vless/reality IN 155.117.141.7:52014 ← barabama
- 806ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 811ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 810ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 819ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 4619ms vless/reality BG 195.123.226.21:443 ← barry-far
- 609ms vless/reality AL 144.31.129.48:443 ← barry-far
- 705ms vless/reality LV 72.56.53.26:443 ← barry-far
- 527ms vless/reality EE 178.130.46.77:443 ← barabama
- 539ms vless/reality EE 178.130.46.77:443 ← barabama
- 601ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1030ms vless/reality EE 79.182.72.146:443 ← barry-far
- 622ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← pawdroid
- 4168ms vless/reality BG 195.123.226.21:443 ← barabama
- 1514ms vless/reality EE 79.182.72.146:443 ← barabama
- 695ms vless/reality EE 79.182.72.116:443 ← free18
- 765ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 744ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 556ms vless/reality EE 79.182.72.77:443 ← barry-far
- 552ms vless/reality EE 79.182.72.77:443 ← barabama
- 644ms vless/reality SK 196.245.153.104:443 ← barabama
- 1021ms vless/reality AT 45.88.183.55:443 ← pawdroid
