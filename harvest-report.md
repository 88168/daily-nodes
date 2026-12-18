# 节点收割报告

- 时间：2026-12-18 17:41 UTC
- TCP 预筛存活：3759 个进池；sing-box 真测通过：482/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 69, 1: 52, 2: 1542, 3: 2158}；TCP 存活分层：{0: 57, 1: 36, 2: 1178, 3: 1766}
- 未知地区 Reality：geo 前 1142 -> geo 后 24
- 真测候选分层：{0: 56, 1: 21, 2: 723}；通过分层：{0: 43, 1: 19, 2: 420}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 56, 2: 21, 3: 14, 4: 709}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 36, 1: 19, 2: 25}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 26, 'HK': 10, 'SG': 16, 'KR': 3, 'IN': 7, 'VN': 2, 'EE': 5, 'IL': 3, 'RO': 2, 'SK': 1, 'AL': 2, 'NE': 2, 'AT': 1}（近大陆 HK/TW/JP/SG/KR/MO=55，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 26, ('vless', 'HK'): 10, ('vless', 'SG'): 16, ('vless', 'KR'): 3, ('vless', 'IN'): 7, ('vless', 'VN'): 2, ('vless', 'EE'): 5, ('vless', 'IL'): 3, ('vless', 'RO'): 2, ('vless', 'SK'): 1, ('vless', 'AL'): 2, ('vless', 'NE'): 2, ('vless', 'AT'): 1}
- 延迟 ms：min 540 / median 807 / max 6570

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 960 | 400 |  |
| barry-far | 8761 | 400 |  |
| ghafas-all-plain | 1494 | 400 |  |
| pawdroid | 19 | 17 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 146 |  |
| patterniha | 30 | 17 |  |
| tgparse-mixed | 8143 | 400 |  |
| lemonnova-nodes | 24 | 24 |  |
| free18 | 517 | 400 |  |
| barabama | 1997 | 400 |  |
| ermaozi | 442 | 348 |  |
| peasoft | 378 | 0 |  |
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

- 600ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 567ms vless/reality JP 38.207.136.179:443 ← barabama
- 567ms vless/reality JP 158.101.151.157:443 ← barabama
- 570ms vless/reality JP 116.206.93.33:443 ← barabama
- 579ms vless/reality JP 116.206.93.33:443 ← barabama
- 581ms vless/reality JP 103.137.215.121:443 ← barabama
- 583ms vless/reality JP 103.137.215.121:443 ← barabama
- 571ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 743ms vless/reality HK 210.0.244.253:443 ← ghafas-all-plain
- 1671ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 696ms vless/reality JP 139.162.91.137:443 ← free18
- 698ms vless/reality JP 45.63.127.213:443 ← free18
- 705ms vless/reality JP 139.162.91.247:443 ← free18
- 711ms vless/reality JP 45.76.100.165:443 ← free18
- 712ms vless/reality JP 139.162.91.182:443 ← free18
- 690ms vless/reality HK 82.24.145.129:443 ← pattn-verified
- 702ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 694ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 698ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 786ms vless/reality HK 82.24.145.31:443 ← barabama
- 724ms vless/reality HK 82.24.145.222:443 ← tgparse-mixed
- 1201ms vless/reality HK 82.24.145.172:443 ← tgparse-mixed
- 625ms vless/reality JP 82.47.148.7:52014 ← free18
- 777ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 793ms vless/reality HK 151.247.44.16:52014 ← free18
- 645ms vless/reality JP 82.47.148.34:52014 ← free18
- 630ms vless/reality JP 82.47.148.25:52014 ← node-sub-zixf
- 614ms vless/reality JP 82.47.148.34:52014 ← pattn-verified
- 626ms vless/reality JP 82.47.148.7:52014 ← pattn-verified
- 672ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 615ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 620ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 766ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 1932ms vless/reality JP 177.3.88.104:46977 ← free18
- 2155ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 4265ms vless/reality HK my001.dw.sh-cloudflare.sbs:18801 ← tgparse-mixed
- 862ms vless/reality SG 66.90.116.78:443 ← barry-far
- 754ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 866ms vless/reality SG 66.90.116.78:443 ← free18
- 1472ms vless/reality SG 163.128.99.186:443 ← barry-far
- 874ms vless/reality SG 66.90.116.135:443 ← barabama
- 875ms vless/reality SG 66.90.116.135:443 ← barabama
- 1530ms vless/reality SG 163.128.99.186:443 ← barry-far
- 6121ms vless/reality SG 5.34.177.164:443 ← tgparse-mixed
- 1354ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1317ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 812ms vless/reality SG 149.88.106.72:52014 ← barabama
- 2335ms vless/reality SG 146.235.18.14:47776 ← barabama
- 812ms vless/reality SG 149.88.106.72:52014 ← tgparse-mixed
- 811ms vless/reality SG 178.83.114.34:52014 ← free18
- 805ms vless/reality SG 178.83.114.52:52014 ← ghafas-all-plain
- 844ms vless/reality SG 178.83.114.88:52014 ← free18
- 822ms vless/reality SG 178.83.114.115:52014 ← tgparse-mixed
- 1109ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1114ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 923ms vless/reality IN 178.212.35.198:443 ← barabama
- 1007ms vless/reality IN 178.212.35.198:443 ← barabama
- 1044ms vless/reality IN in.smrtai.top:443 ← barabama
- 819ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 807ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 808ms vless/reality IN 155.117.141.16:52014 ← free18
- 812ms vless/reality IN 155.117.141.16:52014 ← pattn-verified
- 5090ms vless/reality VN 103.163.24.22:56026 ← barabama
- 4962ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 1961ms vless/reality EE 79.182.72.146:443 ← barry-far
- 705ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 698ms vless/reality RO 46.28.67.55:443 ← barabama
- 752ms vless/reality IL 109.66.98.89:443 ← free18
- 656ms vless/reality SK 196.245.153.104:443 ← barabama
- 627ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 978ms vless/reality RO 46.28.67.55:443 ← barabama
- 953ms vless/reality AL 144.31.129.48:443 ← ghafas-all-plain
- 1793ms vless/reality NE 196.196.148.85:443 ← barabama
- 4359ms vless/reality AT 45.88.183.55:443 ← barabama
- 1809ms vless/reality NE 196.196.148.85:443 ← barabama
- 540ms vless/reality EE 178.130.46.77:443 ← barabama
- 784ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 4508ms vless/reality IL 109.66.98.63:443 ← free18
- 1006ms vless/reality EE 79.182.72.116:443 ← free18
- 6570ms vless/reality EE 79.182.72.77:443 ← barry-far
