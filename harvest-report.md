# 节点收割报告

- 时间：2026-12-17 12:57 UTC
- TCP 预筛存活：3654 个进池；sing-box 真测通过：416/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 63, 1: 73, 2: 1246, 3: 2332}；TCP 存活分层：{0: 44, 1: 50, 2: 933, 3: 1907}
- 未知地区 Reality：geo 前 1023 -> geo 后 25
- 真测候选分层：{0: 42, 1: 42, 2: 716}；通过分层：{0: 30, 1: 29, 2: 357}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 42, 2: 42, 3: 17, 4: 699}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 25, 1: 19, 2: 36}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 15, 'HK': 10, 'SG': 15, 'KR': 4, 'IN': 4, 'ID': 2, 'VN': 2, 'LV': 2, 'RO': 2, 'BA': 1, 'EE': 7, 'NE': 3, 'IL': 4, 'AT': 2, 'SK': 2, 'NG': 1, 'AL': 2, 'LU': 1, 'GR': 1}（近大陆 HK/TW/JP/SG/KR/MO=44，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 15, ('vless', 'HK'): 10, ('vless', 'SG'): 15, ('vless', 'KR'): 4, ('vless', 'IN'): 4, ('vless', 'ID'): 2, ('vless', 'VN'): 2, ('vless', 'LV'): 2, ('vless', 'RO'): 2, ('vless', 'BA'): 1, ('vless', 'EE'): 7, ('vless', 'NE'): 3, ('vless', 'IL'): 4, ('vless', 'AT'): 2, ('vless', 'SK'): 2, ('vless', 'NG'): 1, ('vless', 'AL'): 2, ('vless', 'LU'): 1, ('vless', 'GR'): 1}
- 延迟 ms：min 454 / median 1284 / max 7501

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 865 | 400 |  |
| barry-far | 8904 | 400 |  |
| ghafas-all-plain | 1491 | 400 |  |
| pawdroid | 16 | 16 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 147 |  |
| patterniha | 54 | 24 |  |
| tgparse-mixed | 8470 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 384 | 381 |  |
| barabama | 3055 | 400 |  |
| ermaozi | 431 | 311 |  |
| peasoft | 367 | 0 |  |
| node-sub-zixf | 1066 | 400 |  |
| free-nodes | 61 | 25 |  |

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

- 457ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 454ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 454ms vless/reality JP 116.206.93.33:443 ← barabama
- 459ms vless/reality JP 158.101.151.157:443 ← barabama
- 459ms vless/reality JP 103.137.215.121:443 ← barabama
- 464ms vless/reality JP 116.206.93.33:443 ← barabama
- 467ms vless/reality JP 38.207.136.179:443 ← barabama
- 460ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 668ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 672ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 3826ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 612ms vless/reality JP 23.175.24.62:443 ← pattn-verified
- 3661ms vless/reality JP 31.76.91.98:443 ← barry-far
- 2427ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 748ms vless/reality HK 210.0.244.253:443 ← barry-far
- 1890ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 6881ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 665ms vless/reality JP 23.175.24.62:443 ← barabama
- 5682ms vless/reality HK 8.217.1.203:8443 ← barabama
- 2596ms vless/reality HK 8.217.1.203:8443 ← morpheusadam-best
- 3994ms vless/reality HK 94.74.111.192:443 ← tgparse-mixed
- 1523ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 1619ms vless/reality HK 156.226.168.221:35193 ← barabama
- 1589ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 1611ms vless/reality HK 156.226.168.221:35193 ← barabama
- 906ms vless/reality SG 163.128.99.186:443 ← pattn-verified
- 713ms vless/reality SG 66.90.116.78:443 ← pattn-verified
- 1010ms vless/reality SG 163.128.99.186:443 ← barry-far
- 706ms vless/reality SG 66.90.116.78:443 ← free18
- 648ms vless/reality KR 8.220.198.29:443 ← barabama
- 712ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 706ms vless/reality SG 66.90.116.135:443 ← barabama
- 1191ms vless/reality SG 140.245.113.33:443 ← barabama
- 6109ms vless/reality SG 5.34.177.164:443 ← barabama
- 7131ms vless/reality SG 5.34.177.164:443 ← barabama
- 6581ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1245ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 730ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 739ms vless/reality SG 149.88.106.72:52014 ← pattn-verified
- 1284ms vless/reality KR 141.164.34.105:8443 ← node-sub-zixf
- 1171ms vless/reality SG 146.235.18.14:47776 ← morpheusadam-best
- 1062ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1002ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1126ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 1098ms vless/reality IN 178.212.35.198:443 ← barabama
- 1014ms vless/reality IN 178.212.35.198:443 ← barabama
- 1040ms vless/reality IN in.smrtai.top:443 ← barabama
- 1118ms vless/reality IN in.smrtai.top:443 ← barabama
- 2792ms vless/reality ID 31.59.197.17:443 ← node-sub-zixf
- 2864ms vless/reality ID 31.59.197.10:443 ← node-sub-zixf
- 7501ms vless/reality VN 103.163.24.22:56026 ← barabama
- 7469ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 1815ms vless/reality LV 72.56.53.26:443 ← barry-far
- 828ms vless/reality RO 46.28.67.55:443 ← barabama
- 833ms vless/reality RO 46.28.67.55:443 ← barabama
- 1061ms vless/reality BA 45.8.147.155:443 ← pattn-verified
- 638ms vless/reality EE 178.130.46.77:443 ← pattn-verified
- 2000ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 713ms vless/reality IL 109.66.98.59:443 ← free18
- 7482ms vless/reality EE 79.182.72.116:443 ← lemonnova-nodes
- 4712ms vless/reality NE 196.196.148.187:443 ← barabama
- 4111ms vless/reality AT 45.88.183.55:443 ← barabama
- 4068ms vless/reality AT 45.88.183.55:443 ← barabama
- 2132ms vless/reality EE 79.182.72.146:443 ← free18
- 935ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← pawdroid
- 3189ms vless/reality SK 196.245.153.111:443 ← barabama
- 2157ms vless/reality NE 196.196.148.85:443 ← barabama
- 7473ms vless/reality EE 79.182.72.116:443 ← barabama
- 1693ms vless/reality EE 79.182.72.146:443 ← barabama
- 5923ms vless/reality NG 196.196.149.4:443 ← barabama
- 7385ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 5578ms vless/reality AL 144.31.129.48:443 ← tgparse-mixed
- 3730ms vless/reality IL 109.66.98.89:443 ← pattn-verified
- 2827ms vless/reality IL e335681c.al4.quillpoint.pics:443 ← pattn-verified
- 1006ms vless/reality SK 196.245.153.104:443 ← barabama
- 5971ms vless/reality LU fi-pool-rw.hpdata.click:443 ← ghafas-all-plain
- 7095ms vless/reality GR 85.90.197.220:443 ← tgparse-mixed
- 7416ms vless/reality EE s9.cz2.chillguy.pro:443 ← ghafas-all-plain
- 1244ms vless/reality EE 79.182.72.77:443 ← tgparse-mixed
- 3685ms vless/reality LV 95.182.80.144:8443 ← barabama
