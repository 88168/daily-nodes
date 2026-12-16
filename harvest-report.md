# 节点收割报告

- 时间：2026-12-16 14:18 UTC
- TCP 预筛存活：3452 个进池；sing-box 真测通过：464/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 84, 1: 66, 2: 1268, 3: 2099}；TCP 存活分层：{0: 65, 1: 47, 2: 933, 3: 1604}
- 未知地区 Reality：geo 前 1068 -> geo 后 29
- 真测候选分层：{0: 58, 1: 39, 2: 703}；通过分层：{0: 43, 1: 34, 2: 387}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 58, 2: 39, 3: 20, 4: 683}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：80 个，分层 {0: 38, 1: 23, 2: 19}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 24, 'HK': 14, 'SG': 16, 'KR': 7, 'IN': 8, 'ID': 2, 'VN': 2, 'LV': 1, 'EE': 3, 'IL': 2, 'RO': 1}（近大陆 HK/TW/JP/SG/KR/MO=61，亚洲其它=12，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 24, ('vless', 'HK'): 14, ('vless', 'SG'): 16, ('vless', 'KR'): 7, ('vless', 'IN'): 8, ('vless', 'ID'): 2, ('vless', 'VN'): 2, ('vless', 'LV'): 1, ('vless', 'EE'): 3, ('vless', 'IL'): 2, ('vless', 'RO'): 1}
- 延迟 ms：min 415 / median 979 / max 7013

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 823 | 400 |  |
| barry-far | 8734 | 400 |  |
| ghafas-all-plain | 1490 | 400 |  |
| pawdroid | 9 | 9 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 133 | 114 |  |
| patterniha | 255 | 100 |  |
| tgparse-mixed | 8178 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 205 | 203 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 417 | 289 |  |
| peasoft | 355 | 0 |  |
| node-sub-zixf | 968 | 400 |  |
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

- 428ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 430ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 680ms vless/reality JP 31.76.91.98:443 ← pattn-verified
- 542ms vless/reality JP 116.206.93.33:443 ← barry-far
- 428ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 433ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 515ms vless/reality JP 139.162.91.235:443 ← free18
- 519ms vless/reality JP 45.76.100.165:443 ← free18
- 533ms vless/reality JP 139.162.91.247:443 ← free18
- 415ms vless/reality JP 38.207.136.179:443 ← barabama
- 548ms vless/reality JP 172.105.197.24:443 ← free18
- 444ms vless/reality JP 158.101.151.157:443 ← barabama
- 568ms vless/reality JP 45.63.127.213:443 ← free18
- 448ms vless/reality JP 158.101.151.157:443 ← barabama
- 530ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 544ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 563ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 534ms vless/reality JP 139.162.91.247:443 ← node-sub-zixf
- 549ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 583ms vless/reality JP 139.162.91.182:443 ← free18
- 687ms vless/reality JP 31.76.91.98:443 ← barry-far
- 625ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1987ms vless/reality HK 55661dt.nl15.fenwould.pics:443 ← barry-far
- 3108ms vless/reality JP 23.175.24.62:443 ← barabama
- 3385ms vless/reality HK f776ae32.al4.hopnode.icu:443 ← barabama
- 6759ms vless/reality HK bdc5a0t.lt3.h1clayd.click:443 ← barabama
- 2997ms vless/reality HK 159.138.131.122:443 ← node-sub-zixf
- 2994ms vless/reality HK 159.138.41.45:443 ← node-sub-zixf
- 2997ms vless/reality HK 159.138.41.30:443 ← node-sub-zixf
- 2709ms vless/reality HK 82.24.145.177:443 ← node-sub-zixf
- 7013ms vless/reality HK 82.24.145.172:443 ← node-sub-zixf
- 6077ms vless/reality JP 23.175.24.78:443 ← tgparse-mixed
- 4739ms vless/reality HK 8.217.1.203:8443 ← barabama
- 711ms vless/reality HK 151.247.44.7:52014 ← pattn-verified
- 5967ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6149ms vless/reality HK 156.226.168.221:35193 ← barabama
- 6006ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 6153ms vless/reality HK hk3n.wxgqlfx.vip:35193 ← barabama
- 1070ms vless/reality SG 163.128.99.186:443 ← barry-far
- 735ms vless/reality SG 66.90.116.78:443 ← free18
- 993ms vless/reality SG 66.90.116.78:443 ← barry-far
- 1146ms vless/reality SG 163.128.99.186:443 ← barry-far
- 832ms vless/reality KR w.fugui.us:443 ← barabama
- 915ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 761ms vless/reality SG 66.90.116.135:443 ← barry-far
- 744ms vless/reality SG 66.90.116.135:443 ← barabama
- 916ms vless/reality SG 140.245.113.33:443 ← barabama
- 1164ms vless/reality KR 43.155.208.90:443 ← pattn-verified
- 2065ms vless/reality KR 8.220.198.29:443 ← barabama
- 3776ms vless/reality KR 43.155.208.90:443 ← barabama
- 1120ms vless/reality SG 163.128.98.245:443 ← barabama
- 1436ms vless/reality SG 163.128.98.245:443 ← barabama
- 4702ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 4394ms vless/reality SG 5.34.177.164:443 ← barabama
- 4970ms vless/reality SG 5.34.177.164:443 ← barabama
- 4121ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 670ms vless/reality SG 149.88.106.72:52014 ← barabama
- 683ms vless/reality SG 149.88.106.72:52014 ← barabama
- 967ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 979ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 1467ms vless/reality SG 146.235.18.14:47776 ← barabama
- 953ms vless/reality IN in.smrtai.top:443 ← barry-far
- 928ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 1195ms vless/reality IN 178.212.35.198:443 ← barabama
- 1256ms vless/reality IN in.smrtai.top:443 ← barabama
- 3900ms vless/reality ID 31.59.197.10:443 ← node-sub-zixf
- 3534ms vless/reality ID 31.59.197.17:443 ← node-sub-zixf
- 992ms vless/reality IN 194.61.31.126:2053 ← barabama
- 1019ms vless/reality IN 194.61.31.126:2053 ← barabama
- 650ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 659ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 6143ms vless/reality VN 103.163.24.22:56026 ← barabama
- 6143ms vless/reality VN kir3.crackerbinam.org:56026 ← barabama
- 812ms vless/reality LV 72.56.53.26:443 ← pattn-verified
- 575ms vless/reality EE 31.58.212.10:443 ← pattn-verified
- 2482ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 2616ms vless/reality IL 8d3887t.nl25.h1clayd.shop:443 ← pawdroid
- 584ms vless/reality EE 31.58.212.10:443 ← pattn-verified
- 1143ms vless/reality RO 46.28.67.55:443 ← pattn-verified
- 587ms vless/reality EE 31.58.212.162:443 ← pattn-verified
