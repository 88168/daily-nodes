# 节点收割报告

- 时间：2026-12-18 09:30 UTC
- TCP 预筛存活：3815 个进池；sing-box 真测通过：500/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 70, 2: 1349, 3: 2393}；TCP 存活分层：{0: 51, 1: 48, 2: 997, 3: 2007}
- 未知地区 Reality：geo 前 995 -> geo 后 24
- 真测候选分层：{0: 51, 1: 26, 2: 723}；通过分层：{0: 44, 1: 21, 2: 435}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 51, 2: 26, 3: 12, 4: 711}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 38, 1: 21, 2: 21}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 25, 'HK': 13, 'SG': 17, 'KR': 4, 'IN': 6, 'NE': 3, 'EE': 1, 'AL': 2, 'BG': 1, 'IL': 2, 'RO': 2, 'AT': 2, 'SK': 2}（近大陆 HK/TW/JP/SG/KR/MO=59，亚洲其它=6，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 25, ('vless', 'HK'): 13, ('vless', 'SG'): 17, ('vless', 'KR'): 4, ('vless', 'IN'): 6, ('vless', 'NE'): 3, ('vless', 'EE'): 1, ('vless', 'AL'): 2, ('vless', 'BG'): 1, ('vless', 'IL'): 2, ('vless', 'RO'): 2, ('vless', 'AT'): 2, ('vless', 'SK'): 2}
- 延迟 ms：min 423 / median 809 / max 7740

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 771 | 400 |  |
| barry-far | 8883 | 400 |  |
| ghafas-all-plain | 1494 | 400 |  |
| pawdroid | 20 | 20 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 150 |  |
| patterniha | 78 | 31 |  |
| tgparse-mixed | 8203 | 400 |  |
| lemonnova-nodes | 24 | 24 |  |
| free18 | 517 | 400 |  |
| barabama | 3055 | 400 |  |
| ermaozi | 435 | 336 |  |
| peasoft | 365 | 90 |  |
| node-sub-zixf | 1394 | 400 |  |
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

- 430ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 423ms vless/reality JP 158.101.151.157:443 ← barabama
- 437ms vless/reality JP 38.207.136.179:443 ← barabama
- 438ms vless/reality JP 116.206.93.33:443 ← barabama
- 439ms vless/reality JP 103.137.215.121:443 ← barabama
- 443ms vless/reality JP 116.206.93.33:443 ← barabama
- 444ms vless/reality JP 103.137.215.121:443 ← barabama
- 435ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 636ms vless/reality HK 210.0.244.253:443 ← ghafas-all-plain
- 1776ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 515ms vless/reality JP 45.63.127.213:443 ← free18
- 516ms vless/reality JP 139.162.91.182:443 ← free18
- 533ms vless/reality JP 139.162.91.137:443 ← free18
- 548ms vless/reality JP 45.76.100.165:443 ← free18
- 1194ms vless/reality JP 31.76.91.98:443 ← barry-far
- 1394ms vless/reality HK 82.24.145.123:443 ← tgparse-mixed
- 7740ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 517ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 716ms vless/reality JP 139.162.91.247:443 ← free18
- 2441ms vless/reality HK 8.217.1.203:8443 ← barabama
- 838ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 2796ms vless/reality JP 23.175.24.62:443 ← barabama
- 1360ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 1090ms vless/reality HK 82.24.145.129:443 ← pattn-verified
- 483ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 478ms vless/reality JP 82.47.148.7:52014 ← free18
- 479ms vless/reality JP 82.47.148.34:52014 ← free18
- 501ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 672ms vless/reality HK 151.247.44.16:52014 ← free18
- 673ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 499ms vless/reality JP 82.47.148.16:52014 ← pattn-verified
- 535ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 673ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 3356ms vless/reality JP 177.3.88.104:46977 ← free18
- 6236ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6404ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6677ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 6681ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 778ms vless/reality SG 163.128.99.186:443 ← barry-far
- 621ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 809ms vless/reality SG 163.128.99.186:443 ← barry-far
- 631ms vless/reality KR 8.220.198.29:443 ← barabama
- 747ms vless/reality SG 66.90.116.135:443 ← barabama
- 758ms vless/reality SG 66.90.116.135:443 ← barabama
- 1485ms vless/reality SG 66.90.116.78:443 ← free18
- 1448ms vless/reality SG 66.90.116.78:443 ← barry-far
- 993ms vless/reality SG 140.245.113.33:443 ← barabama
- 6136ms vless/reality SG 5.34.177.164:443 ← barabama
- 6158ms vless/reality SG 5.34.177.164:443 ← node-sub-zixf
- 1232ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1203ms vless/reality KR 141.164.34.105:8443 ← node-sub-zixf
- 679ms vless/reality SG 149.88.106.72:52014 ← barabama
- 684ms vless/reality SG 149.88.106.72:52014 ← barabama
- 2051ms vless/reality SG 146.235.18.14:47776 ← barabama
- 684ms vless/reality SG 178.83.114.34:52014 ← free18
- 676ms vless/reality SG 178.83.114.52:52014 ← ghafas-all-plain
- 689ms vless/reality SG 178.83.114.88:52014 ← free18
- 1463ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 677ms vless/reality SG 178.83.114.115:52014 ← pattn-verified
- 948ms vless/reality IN 178.212.35.198:443 ← barabama
- 958ms vless/reality IN 178.212.35.198:443 ← barabama
- 990ms vless/reality IN in.smrtai.top:443 ← barabama
- 1025ms vless/reality IN in.smrtai.top:443 ← barabama
- 654ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 655ms vless/reality IN 155.117.141.16:52014 ← free18
- 3878ms vless/reality NE 196.196.148.187:443 ← free18
- 3112ms vless/reality EE 79.182.72.146:443 ← barry-far
- 740ms vless/reality AL 144.31.129.48:443 ← ghafas-all-plain
- 7175ms vless/reality BG 195.123.226.21:443 ← barry-far
- 809ms vless/reality IL 109.66.98.89:443 ← lemonnova-nodes
- 778ms vless/reality IL 109.66.98.89:443 ← free18
- 6062ms vless/reality RO 46.28.67.55:443 ← barabama
- 3144ms vless/reality AT 45.88.183.55:443 ← barabama
- 2535ms vless/reality AT 45.88.183.55:443 ← barabama
- 5072ms vless/reality RO 46.28.67.55:443 ← barabama
- 820ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 786ms vless/reality SK 196.245.153.104:443 ← barabama
- 2002ms vless/reality SK 196.245.153.111:443 ← barabama
- 2000ms vless/reality NE 196.196.148.85:443 ← barabama
- 1885ms vless/reality NE 196.196.148.85:443 ← barabama
