# 节点收割报告

- 时间：2026-12-16 05:31 UTC
- 测速池：354 个（去重后）
- TCP 预筛存活：3429 个进池；sing-box 真测通过：354/800（generate_204 两次成功，协议鉴权+转发全链路）
- 选出：80 个
- 协议：{'trojan': 12, 'vless': 44, 'vmess': 16, 'ss': 4, 'hysteria2': 4}
- 传输：{'ws-tls': 2, 'reality': 43, 'tls': 27, 'ss': 4, 'hy2': 4}（reality/ws-tls/tls 为优先档，ss/plain/hy2 为限额档）
- 地区：{'SG': 22, 'KR': 9, 'JP': 24, 'HK': 16, 'PH': 1, 'OTHER': 8}（近大陆 HK/TW/JP/SG/KR/MO=71，亚洲其它=1，未知 OTHER=8，远地区=0）
- 协议×地区：{('trojan', 'SG'): 6, ('vless', 'SG'): 10, ('vless', 'KR'): 8, ('vless', 'JP'): 18, ('vless', 'HK'): 8, ('trojan', 'JP'): 2, ('trojan', 'HK'): 4, ('vmess', 'KR'): 1, ('vmess', 'HK'): 4, ('vmess', 'SG'): 6, ('vmess', 'PH'): 1, ('vmess', 'OTHER'): 4, ('ss', 'JP'): 4, ('hysteria2', 'OTHER'): 4}
- 延迟 ms：min 123 / median 752 / max 7862

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 400 |  |
| pattn-verified | 808 | 400 |  |
| barry-far | 8614 | 400 |  |
| ghafas-all-plain | 1489 | 400 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 139 |  |
| patterniha | 114 | 44 |  |
| tgparse-mixed | 8061 | 400 |  |
| lemonnova-nodes | 12 | 12 |  |
| free18 | 205 | 199 |  |
| barabama | 3333 | 400 |  |
| ermaozi | 423 | 270 |  |
| peasoft | 365 | 0 |  |
| node-sub-zixf | 844 | 400 |  |
| free-nodes | 61 | 25 |  |

## 说明

- 入选节点全部经 sing-box 真连通测试（两次 generate_204 成功），
  不是 TCP/TLS 假存活；但 Actions 在海外测，不保证国内不被墙，
  延迟为海外真测延迟，最终靠手机 QX url-test 自动选最快。
- v4 按国内可达性筛选：近大陆 + Reality/ws+TLS/TLS 优先，
  明文 ss/vmess 与 hy2(UDP) 限额。QX 实测后请对照上面构成，
  记下活的节点名（带 [延迟 地区 传输] 前缀），下一轮按实测收敛。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 175ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-lite
- 1003ms vless/reality SG 163.128.98.245:443 ← pattn-verified
- 2489ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 505ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 505ms vless/reality JP 116.206.93.33:443 ← pattn-verified
- 520ms vless/reality JP 116.206.93.33:443 ← barry-far
- 507ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 510ms vless/reality JP 38.207.136.179:443 ← pattn-verified
- 500ms vless/reality JP 38.207.136.179:443 ← barabama
- 518ms vless/reality JP 158.101.151.157:443 ← pattn-verified
- 537ms vless/reality JP 103.137.215.121:443 ← pattn-verified
- 695ms vless/reality HK 210.0.244.253:443 ← pattn-verified
- 856ms vless/reality SG 66.90.116.78:443 ← barry-far
- 627ms vless/reality JP 45.63.127.213:443 ← free18
- 626ms vless/reality JP 139.162.91.235:443 ← free18
- 622ms vless/reality JP 172.105.197.24:443 ← free18
- 630ms vless/reality JP 45.76.100.165:443 ← free18
- 1575ms vless/reality JP 139.162.91.247:443 ← free18
- 1142ms vless/reality HK 191.223.39.67:443 ← free18
- 1572ms vless/reality JP 107.148.1.37:443 ← free18
- 849ms vless/reality SG 66.90.116.78:443 ← free18
- 2317ms vless/reality KR 107.149.126.54:443 ← free18
- 2192ms vless/reality SG 107.149.188.211:443 ← free18
- 626ms vless/reality JP 172.105.197.24:443 ← pattn-verified
- 630ms vless/reality JP 45.76.100.165:443 ← pattn-verified
- 1764ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 5628ms vless/reality KR 203.227.191.97:443 ← pattn-verified
- 691ms vless/reality JP 31.76.91.98:443 ← barry-far
- 685ms vless/reality KR 43.155.208.90:443 ← barry-far
- 669ms vless/reality KR 43.155.208.90:443 ← barabama
- 1000ms vless/reality KR 8.220.198.29:443 ← barabama
- 667ms vless/reality KR w.fugui.us:443 ← barabama
- 898ms vless/reality SG 163.128.99.186:443 ← barabama
- 788ms vless/reality SG 140.245.113.33:443 ← barabama
- 832ms vless/reality SG 163.128.98.245:443 ← barabama
- 945ms vless/reality SG 163.128.99.186:443 ← barabama
- 627ms vless/reality JP 139.162.91.209:443 ← node-sub-zixf
- 7862ms vless/reality HK 82.24.145.123:443 ← node-sub-zixf
- 4967ms vless/reality HK 82.24.145.46:443 ← node-sub-zixf
- 3822ms vless/reality HK bdc5a0t.lt4.h1clayd.click:443 ← ghafas-all-plain
- 849ms vless/reality HK 8.217.1.203:8443 ← barabama
- 1268ms vless/reality HK 38.207.178.28:20086 ← pattn-verified
- 755ms trojan/tls SG 45.135.228.80:443 ← ghafas-all-plain
- 1058ms vless/reality SG 103.106.229.177:21003 ← pattn-verified
- 1050ms vless/reality SG 103.106.229.177:21004 ← pattn-verified
- 1074ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 509ms trojan/tls JP 94.177.131.173:443 ← barabama
- 512ms trojan/tls JP 94.177.131.173:443 ← node-sub-zixf
- 904ms trojan/tls HK 185.14.47.138:443 ← ghafas-all-plain
- 763ms trojan/tls SG 45.135.228.80:443 ← pattn-verified
- 926ms trojan/tls HK 185.14.47.138:443 ← barabama
- 946ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 879ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 801ms trojan/tls SG 86.38.247.109:2087 ← barabama
- 694ms vmess/tls KR 141.164.34.105:1270 ← ermaozi
- 732ms vmess/tls HK 151.247.44.8:1270 ← ermaozi
- 734ms vmess/tls HK 151.247.44.8:1270 ← ermaozi
- 753ms vmess/tls SG 178.83.114.62:1270 ← ermaozi
- 752ms vmess/tls SG 178.83.114.62:1270 ← ermaozi
- 805ms trojan/tls SG 86.38.247.109:2087 ← ghafas-all-plain
- 739ms vmess/tls HK 151.247.44.17:1270 ← free18
- 773ms vmess/tls SG 178.83.114.71:1270 ← free18
- 756ms vmess/tls SG 178.83.114.116:1270 ← free18
- 757ms vmess/tls SG 149.88.107.51:1270 ← pattn-verified
- 752ms vmess/tls SG 149.88.107.51:1270 ← barry-far
- 777ms vmess/tls HK 151.247.44.6:11371 ← ermaozi
- 1395ms trojan/tls SG 45.129.228.124:20003 ← ghafas-all-plain
- 902ms vmess/tls PH 217.119.143.10:1270 ← ermaozi
- 123ms vmess/tls OTHER 162.251.60.97:1270 ← node-sub-zixf
- 143ms vmess/tls OTHER 38.128.66.212:1270 ← barabama
- 138ms vmess/tls OTHER 38.64.138.187:1270 ← node-sub-zixf
- 143ms vmess/tls OTHER 38.64.138.135:1270 ← node-sub-zixf
- 379ms ss/ss JP 8.216.9.154:5555 ← openproxylist
- 382ms ss/ss JP 8.216.18.189:5555 ← openproxylist
- 382ms ss/ss JP 8.209.249.190:5555 ← openproxylist
- 386ms ss/ss JP 47.74.18.249:5555 ← openproxylist
- 352ms hysteria2/hy2 OTHER 179.254.94.184:8443 ← ermaozi
- 552ms hysteria2/hy2 OTHER 38.207.136.9:443 ← ermaozi
- 557ms hysteria2/hy2 OTHER 217.60.94.247:443 ← ermaozi
- 573ms hysteria2/hy2 OTHER 31.58.118.183:443 ← ermaozi
