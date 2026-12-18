# 节点收割报告

- 时间：2026-12-18 00:31 UTC
- TCP 预筛存活：3703 个进池；sing-box 真测通过：474/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 56, 1: 62, 2: 1173, 3: 2473}；TCP 存活分层：{0: 38, 1: 42, 2: 848, 3: 2094}
- 未知地区 Reality：geo 前 925 -> geo 后 24
- 真测候选分层：{0: 36, 1: 34, 2: 730}；通过分层：{0: 27, 1: 29, 2: 418}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 36, 2: 34, 3: 15, 4: 715}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 22, 1: 21, 2: 37}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 9, 'SG': 15, 'KR': 6, 'IN': 5, 'RO': 2, 'BG': 2, 'EE': 8, 'LV': 2, 'AL': 2, 'NE': 3, 'SK': 3, 'AT': 2, 'IL': 5, 'GR': 1, 'NG': 1, 'IS': 1}（近大陆 HK/TW/JP/SG/KR/MO=43，亚洲其它=5，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 9, ('vless', 'SG'): 15, ('vless', 'KR'): 6, ('vless', 'IN'): 5, ('vless', 'RO'): 2, ('vless', 'BG'): 2, ('vless', 'EE'): 8, ('vless', 'LV'): 2, ('vless', 'AL'): 2, ('vless', 'NE'): 3, ('vless', 'SK'): 3, ('vless', 'AT'): 2, ('vless', 'IL'): 5, ('vless', 'GR'): 1, ('vless', 'NG'): 1, ('vless', 'IS'): 1}
- 延迟 ms：min 371 / median 864 / max 7695

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 795 | 400 |  |
| barry-far | 8933 | 400 |  |
| ghafas-all-plain | 1494 | 400 |  |
| pawdroid | 18 | 18 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 144 |  |
| patterniha | 78 | 46 |  |
| tgparse-mixed | 8323 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 384 | 383 |  |
| barabama | 3055 | 400 |  |
| ermaozi | 435 | 317 |  |
| peasoft | 371 | 0 |  |
| node-sub-zixf | 1312 | 400 |  |
| free-nodes | 61 | 26 |  |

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

- 669ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 658ms vless/reality JP 38.207.136.179:443 ← barabama
- 660ms vless/reality JP 116.206.93.33:443 ← barabama
- 660ms vless/reality JP 158.101.151.157:443 ← barabama
- 661ms vless/reality JP 116.206.93.33:443 ← barabama
- 665ms vless/reality JP 103.137.215.121:443 ← barabama
- 647ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 710ms vless/reality JP 103.137.215.121:443 ← barabama
- 849ms vless/reality JP 31.76.91.98:443 ← barry-far
- 755ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 2005ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 843ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 852ms vless/reality HK 8.217.1.203:8443 ← barabama
- 1820ms vless/reality HK 82.24.145.123:443 ← tgparse-mixed
- 601ms vless/reality HK 82.24.145.46:443 ← tgparse-mixed
- 783ms vless/reality JP 23.175.24.62:443 ← barabama
- 828ms vless/reality HK 191.223.39.92:443 ← ermaozi
- 3967ms vless/reality HK 8.210.92.38:443 ← barry-far
- 4761ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 864ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 1170ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 3683ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 939ms vless/reality SG 163.128.99.186:443 ← barry-far
- 928ms vless/reality SG 163.128.99.186:443 ← barry-far
- 850ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 940ms vless/reality SG 66.90.116.78:443 ← free18
- 945ms vless/reality SG 66.90.116.78:443 ← free18
- 837ms vless/reality KR 8.220.198.29:443 ← barabama
- 944ms vless/reality SG 66.90.116.135:443 ← barabama
- 950ms vless/reality SG 140.245.113.33:443 ← barabama
- 953ms vless/reality SG 66.90.116.135:443 ← barabama
- 2002ms vless/reality SG 5.34.177.164:443 ← barabama
- 2255ms vless/reality SG 5.34.177.164:443 ← barabama
- 1512ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1952ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1435ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1389ms vless/reality KR 141.164.34.105:8443 ← node-sub-zixf
- 895ms vless/reality SG 149.88.106.72:52014 ← barabama
- 898ms vless/reality SG 149.88.106.72:52014 ← barabama
- 1381ms vless/reality SG 146.235.18.14:47776 ← barabama
- 1275ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 895ms vless/reality SG 178.83.114.52:52014 ← node-sub-zixf
- 902ms vless/reality SG 178.83.114.52:52014 ← tgparse-mixed
- 812ms vless/reality IN 178.212.35.198:443 ← barabama
- 964ms vless/reality IN 178.212.35.198:443 ← barabama
- 987ms vless/reality IN in.smrtai.top:443 ← barabama
- 1060ms vless/reality IN in.smrtai.top:443 ← barabama
- 894ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 586ms vless/reality RO 46.28.67.55:443 ← pattn-verified
- 567ms vless/reality BG 195.123.226.21:443 ← barry-far
- 562ms vless/reality RO 46.28.67.55:443 ← barabama
- 796ms vless/reality EE 79.182.72.146:443 ← barry-far
- 587ms vless/reality LV 72.56.53.26:443 ← barry-far
- 692ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 456ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 461ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 420ms vless/reality EE 178.130.46.77:443 ← node-sub-zixf
- 685ms vless/reality NE 196.196.148.85:443 ← barabama
- 819ms vless/reality EE 79.182.72.146:443 ← free18
- 699ms vless/reality EE 79.182.72.116:443 ← barabama
- 551ms vless/reality SK 196.245.153.104:443 ← barabama
- 443ms vless/reality EE 178.130.46.77:443 ← ghafas-all-plain
- 1624ms vless/reality NE 196.196.148.85:443 ← tgparse-mixed
- 2586ms vless/reality NE 196.196.148.187:443 ← barabama
- 2801ms vless/reality AT 45.88.183.55:443 ← barabama
- 3493ms vless/reality AT 45.88.183.55:443 ← barabama
- 578ms vless/reality BG 195.123.226.21:443 ← barabama
- 517ms vless/reality IL 109.66.98.89:443 ← tgparse-mixed
- 546ms vless/reality SK 196.245.153.104:443 ← tgparse-mixed
- 555ms vless/reality GR 85.90.197.220:443 ← tgparse-mixed
- 3681ms vless/reality IL 76574ct.nl8.h1clayd.click:443 ← pawdroid
- 665ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← pawdroid
- 3434ms vless/reality SK 196.245.153.111:443 ← barabama
- 5819ms vless/reality NG 196.196.149.4:443 ← barabama
- 1618ms vless/reality EE 79.182.72.77:443 ← barry-far
- 560ms vless/reality LV 72.56.53.26:443 ← barry-far
- 7695ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← pawdroid
- 6031ms vless/reality IL da1c91t.es2.hopnode.icu:443 ← barabama
- 376ms vless/reality EE 158.173.197.7:52014 ← ghafas-all-plain
- 371ms vless/reality IS 158.173.199.16:52014 ← ghafas-all-plain
