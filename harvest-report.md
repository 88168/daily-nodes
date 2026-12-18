# 节点收割报告

- 时间：2026-12-18 22:38 UTC
- TCP 预筛存活：5874 个进池；sing-box 真测通过：742/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 67, 1: 56, 2: 2199, 3: 3678}；TCP 存活分层：{0: 54, 1: 40, 2: 1695, 3: 3127}
- 未知地区 Reality：geo 前 1798 -> geo 后 57
- 真测候选分层：{0: 54, 1: 34, 2: 1112}；通过分层：{0: 45, 1: 32, 2: 665}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 54, 2: 34, 3: 14, 4: 1098}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 32, 1: 23, 2: 25}；QX 专用 80 个（含 reality+ws 7 个），分层 {0: 39, 1: 23, 2: 18}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'HK': 13, 'JP': 19, 'SG': 19, 'KR': 4, 'IN': 6, 'VN': 2, 'AL': 2, 'KH': 1, 'IL': 2, 'EE': 5, 'RO': 2, 'SK': 1, 'NE': 2, 'BG': 1, 'LV': 1}（近大陆 HK/TW/JP/SG/KR/MO=55，亚洲其它=9，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'HK'): 13, ('vless', 'JP'): 19, ('vless', 'SG'): 19, ('vless', 'KR'): 4, ('vless', 'IN'): 6, ('vless', 'VN'): 2, ('vless', 'AL'): 2, ('vless', 'KH'): 1, ('vless', 'IL'): 2, ('vless', 'EE'): 5, ('vless', 'RO'): 2, ('vless', 'SK'): 1, ('vless', 'NE'): 2, ('vless', 'BG'): 1, ('vless', 'LV'): 1}
- 延迟 ms：min 408 / median 872 / max 6887

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 853 | 800 |  |
| barry-far | 8789 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 15 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 149 | 100 |  |
| patterniha | 30 | 12 |  |
| tgparse-mixed | 8231 | 800 |  |
| lemonnova-nodes | 24 | 23 |  |
| free18 | 517 | 511 |  |
| barabama | 1997 | 800 |  |
| ermaozi | 442 | 289 |  |
| peasoft | 355 | 74 |  |
| node-sub-zixf | 1379 | 800 |  |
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

- 604ms vless/reality HK 82.24.145.222:443 ← barry-far
- 655ms vless/reality JP 103.137.215.121:443 ← barry-far
- 436ms vless/reality HK 82.24.145.31:443 ← barabama
- 615ms vless/reality HK 82.24.145.46:443 ← barry-far
- 661ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 642ms vless/reality JP 38.207.136.179:443 ← barabama
- 642ms vless/reality JP 103.137.215.121:443 ← barabama
- 664ms vless/reality JP 116.206.93.33:443 ← barabama
- 537ms vless/reality HK 82.24.145.172:443 ← barry-far
- 667ms vless/reality JP 158.101.151.157:443 ← barabama
- 696ms vless/reality JP 116.206.93.33:443 ← barabama
- 677ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 855ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 4959ms vless/reality JP 23.175.24.62:443 ← barabama
- 689ms vless/reality JP 82.47.148.34:52014 ← free18
- 705ms vless/reality JP 82.47.148.7:52014 ← free18
- 672ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 680ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 688ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 688ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 688ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 852ms vless/reality HK 151.247.44.16:52014 ← free18
- 723ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 3250ms vless/reality JP 177.3.88.104:46977 ← free18
- 866ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 3221ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 869ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 894ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 2749ms vless/reality HK 156.226.168.221:35193 ← barabama
- 2766ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 2920ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 2498ms vless/reality HK 156.226.168.221:35193 ← barabama
- 947ms vless/reality SG 163.128.99.186:443 ← barry-far
- 959ms vless/reality SG 66.90.116.78:443 ← free18
- 952ms vless/reality SG 163.128.99.186:443 ← barry-far
- 955ms vless/reality SG 66.90.116.78:443 ← barry-far
- 953ms vless/reality SG 66.90.116.135:443 ← barabama
- 955ms vless/reality SG 66.90.116.135:443 ← barabama
- 1023ms vless/reality SG 5.34.177.164:443 ← barry-far
- 1347ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1421ms vless/reality KR 141.164.34.105:8443 ← barabama
- 812ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 994ms vless/reality KR 47.80.19.173:2053 ← pattn-verified
- 923ms vless/reality SG 178.83.114.34:52014 ← free18
- 962ms vless/reality SG 178.83.114.88:52014 ← free18
- 929ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 925ms vless/reality SG 149.88.106.72:52014 ← barabama
- 892ms vless/reality SG 178.83.114.52:52014 ← ghafas-all-plain
- 916ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 1625ms vless/reality SG 146.235.18.14:47776 ← barabama
- 904ms vless/reality SG 149.88.106.72:52014 ← tgparse-mixed
- 916ms vless/reality SG 178.83.114.115:52014 ← barry-far
- 920ms vless/reality SG 178.83.114.25:52014 ← barry-far
- 901ms vless/reality SG 178.83.114.25:52014 ← node-sub-zixf
- 915ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 838ms vless/reality IN in.smrtai.top:443 ← barabama
- 872ms vless/reality IN 178.212.35.198:443 ← barabama
- 875ms vless/reality IN 178.212.35.198:443 ← barabama
- 924ms vless/reality IN 155.117.141.16:52014 ← free18
- 932ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 5992ms vless/reality VN 103.163.24.22:56026 ← barabama
- 6887ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 911ms vless/reality IN 155.117.141.16:52014 ← ghafas-all-plain
- 482ms vless/reality AL 144.31.129.48:443 ← barry-far
- 485ms vless/reality AL 144.31.129.48:443 ← barry-far
- 917ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 527ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 518ms vless/reality IL 109.66.98.89:443 ← free18
- 883ms vless/reality EE 79.182.72.146:443 ← barry-far
- 408ms vless/reality EE 178.130.46.77:443 ← barabama
- 566ms vless/reality RO 46.28.67.55:443 ← barabama
- 567ms vless/reality RO 46.28.67.55:443 ← barabama
- 570ms vless/reality SK 196.245.153.104:443 ← barabama
- 607ms vless/reality NE 196.196.148.85:443 ← barabama
- 609ms vless/reality NE 196.196.148.85:443 ← barabama
- 4617ms vless/reality BG 195.123.226.21:443 ← barry-far
- 773ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 589ms vless/reality LV 72.56.53.26:443 ← barry-far
- 747ms vless/reality EE 79.182.72.116:443 ← free18
- 580ms vless/reality EE 79.182.72.87:443 ← free18
