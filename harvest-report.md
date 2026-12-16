# 节点收割报告

- 时间：2026-12-16 06:19 UTC
- TCP 预筛存活：3492 个进池；sing-box 真测通过：422/800（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 真测候选分层：{0: 38, 1: 31, 2: 601, 3: 130}；通过分层：{0: 29, 1: 27, 2: 336, 3: 30}（0=JP/HK Reality，1=SG/KR/TW Reality，2=其它 Reality，3=非 Reality）
- 选出：80 个，分层 {0: 29, 1: 27, 2: 24}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v5 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 21, 'HK': 8, 'SG': 18, 'KR': 9, 'ID': 3, 'IN': 7, 'OTHER': 9, 'LV': 1, 'AL': 1, 'EE': 2, 'RO': 1}（近大陆 HK/TW/JP/SG/KR/MO=56，亚洲其它=10，未知 OTHER=9，远地区=0）
- 协议×地区：{('vless', 'JP'): 21, ('vless', 'HK'): 8, ('vless', 'SG'): 18, ('vless', 'KR'): 9, ('vless', 'ID'): 3, ('vless', 'IN'): 7, ('vless', 'OTHER'): 9, ('vless', 'LV'): 1, ('vless', 'AL'): 1, ('vless', 'EE'): 2, ('vless', 'RO'): 1}
- 延迟 ms：min 245 / median 882 / max 9022

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 834 | 400 |  |
| barry-far | 8614 | 400 |  |
| ghafas-all-plain | 1489 | 400 |  |
| pawdroid | 11 | 10 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 146 | 131 |  |
| patterniha | 255 | 149 |  |
| tgparse-mixed | 8178 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 205 | 201 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 423 | 276 |  |
| peasoft | 365 | 0 |  |
| node-sub-zixf | 844 | 400 |  |
| free-nodes | 61 | 25 |  |

## 说明

- 入选节点全部经 sing-box 真连通测试（三目标任二 204），
  不是 TCP/TLS 假存活；但 Actions 在海外测，不保证国内不被墙，
  名字里的延迟是海外真测延迟（JP/HK 节点海外延迟高、国内反而低），
  最终靠手机 QX url-test 自动选最快。
- v5 按 v4 国内实测收敛：活的全是 JP/HK VLESS Reality，
  故只选 Reality 并分层 JP/HK -> SG/KR/TW -> 其它地区；
  Reality 不足 80 也不拿 ss/hy2/明文/TLS 凑数。
  QX 实测后请对照上面分层构成，记下活的节点名
  （带 [延迟 地区 传输] 前缀），下一轮按实测收敛。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 666ms vless/reality JP 116.206.93.33:443 ← barry-far
- 638ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 644ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 638ms vless/reality JP 38.207.136.179:443 ← barabama
- 3867ms vless/reality HK 82.24.145.123:443 ← ghafas-all-plain
- 658ms vless/reality JP 158.101.151.157:443 ← barabama
- 791ms vless/reality JP 45.63.127.213:443 ← free18
- 792ms vless/reality JP 45.76.100.165:443 ← free18
- 797ms vless/reality JP 139.162.91.247:443 ← free18
- 677ms vless/reality JP 103.137.215.121:443 ← barabama
- 801ms vless/reality JP 172.105.197.24:443 ← free18
- 681ms vless/reality JP 103.137.215.121:443 ← barabama
- 694ms vless/reality JP 116.206.93.33:443 ← barabama
- 832ms vless/reality JP 139.162.91.235:443 ← free18
- 793ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 767ms vless/reality JP 31.76.91.98:443 ← barry-far
- 809ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 815ms vless/reality JP 139.162.91.209:443 ← pattn-verified
- 882ms vless/reality HK 191.223.39.67:443 ← free18
- 823ms vless/reality JP 139.162.91.182:443 ← free18
- 793ms vless/reality JP 45.63.127.213:443 ← node-sub-zixf
- 859ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 1940ms vless/reality JP 104.192.82.94:443 ← free18
- 3727ms vless/reality HK 82.24.145.123:443 ← node-sub-zixf
- 2993ms vless/reality HK 82.24.145.46:443 ← node-sub-zixf
- 715ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 3595ms vless/reality HK bdc5a0t.lt4.h1clayd.click:443 ← ghafas-all-plain
- 909ms vless/reality HK 151.247.44.7:52014 ← pattn-verified
- 902ms vless/reality HK 151.247.44.7:52014 ← ermaozi
- 2219ms vless/reality SG 163.128.99.186:443 ← barry-far
- 829ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 1008ms vless/reality SG 66.90.116.78:443 ← barry-far
- 1257ms vless/reality SG 163.128.99.186:443 ← barry-far
- 800ms vless/reality KR w.fugui.us:443 ← barabama
- 818ms vless/reality KR 43.155.208.90:443 ← barabama
- 968ms vless/reality SG 66.90.116.78:443 ← free18
- 848ms vless/reality KR 8.220.198.29:443 ← barabama
- 1050ms vless/reality KR 107.149.126.54:443 ← free18
- 9022ms vless/reality SG 107.149.188.211:443 ← free18
- 972ms vless/reality SG 140.245.113.33:443 ← barabama
- 1068ms vless/reality SG 163.128.98.245:443 ← barabama
- 872ms vless/reality KR 43.155.208.90:443 ← barry-far
- 5654ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1062ms vless/reality SG 163.128.98.245:443 ← node-sub-zixf
- 969ms vless/reality SG 66.90.116.135:443 ← barabama
- 1002ms vless/reality SG 66.90.116.135:443 ← barabama
- 4546ms vless/reality SG 5.34.177.164:443 ← barabama
- 4374ms vless/reality SG 5.34.177.164:443 ← barabama
- 5666ms vless/reality KR 203.227.191.97:443 ← tgparse-mixed
- 1325ms vless/reality KR 141.164.34.105:8443 ← pattn-verified
- 1226ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1218ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 945ms vless/reality SG 149.88.106.72:52014 ← barabama
- 951ms vless/reality SG 149.88.106.72:52014 ← barabama
- 1411ms vless/reality SG 146.235.18.14:47776 ← barabama
- 1306ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 407ms vless/reality ID 31.59.197.10:443 ← pattn-verified
- 406ms vless/reality ID 31.59.197.38:443 ← pattn-verified
- 407ms vless/reality ID 31.59.197.17:443 ← pattn-verified
- 2863ms vless/reality IN in.smrtai.top:443 ← barabama
- 2882ms vless/reality IN 178.212.35.198:443 ← barabama
- 4014ms vless/reality IN 178.212.35.198:443 ← barabama
- 1456ms vless/reality IN 194.61.31.126:2053 ← barabama
- 1672ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 906ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 906ms vless/reality IN 155.117.141.7:52014 ← pattn-verified
- 493ms vless/reality OTHER de1.0a0.uk:443 ← pattn-verified
- 591ms vless/reality LV 72.56.53.26:443 ← pattn-verified
- 475ms vless/reality AL 144.31.129.48:443 ← pattn-verified
- 338ms vless/reality EE 31.58.212.10:443 ← pattn-verified
- 411ms vless/reality OTHER edge.bookmai.com:443 ← pattn-verified
- 627ms vless/reality OTHER tajomk.co.uk:2083 ← pattn-verified
- 428ms vless/reality OTHER leviko-de6323.shopingggg.ir:443 ← pattn-verified
- 245ms vless/reality OTHER rail-data.top:443 ← pattn-verified
- 910ms vless/reality RO 46.28.67.55:443 ← pattn-verified
- 334ms vless/reality EE 31.58.212.162:443 ← pattn-verified
- 735ms vless/reality OTHER ge.eclipsecore.is:443 ← barry-far
- 435ms vless/reality OTHER edge.bookmai.com:443 ← pattn-verified
- 1599ms vless/reality OTHER 8d3887t.nl25.h1clayd.shop:443 ← barry-far
- 1528ms vless/reality OTHER se.shahankhan.ir:443 ← barry-far
