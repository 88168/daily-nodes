# 节点收割报告

- 时间：2026-12-20 17:17 UTC
- TCP 预筛存活：5935 个进池；sing-box 真测通过：737/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 74, 1: 68, 2: 2203, 3: 3655}；TCP 存活分层：{0: 64, 1: 55, 2: 1738, 3: 2877}
- 未知地区 Reality：geo 前 1747 -> geo 后 66
- 真测候选分层：{0: 59, 1: 44, 2: 1097}；通过分层：{0: 41, 1: 41, 2: 655}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 59, 2: 44, 3: 22, 4: 1075}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 30, 1: 32, 2: 18}；QX 专用 80 个（含 reality+ws 5 个），分层 {0: 35, 1: 32, 2: 13}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 20, 'HK': 10, 'SG': 25, 'KR': 7, 'IN': 9, 'ID': 2, 'KH': 2, 'BG': 2, 'AL': 2, 'LV': 1}（近大陆 HK/TW/JP/SG/KR/MO=62，亚洲其它=13，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 20, ('vless', 'HK'): 10, ('vless', 'SG'): 25, ('vless', 'KR'): 7, ('vless', 'IN'): 9, ('vless', 'ID'): 2, ('vless', 'KH'): 2, ('vless', 'BG'): 2, ('vless', 'AL'): 2, ('vless', 'LV'): 1}
- 延迟 ms：min 451 / median 739 / max 8500

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 818 | 800 |  |
| barry-far | 9217 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 20 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 146 |  |
| patterniha | 54 | 24 |  |
| tgparse-mixed | 8657 | 800 |  |
| lemonnova-nodes | 37 | 37 |  |
| free18 | 539 | 536 |  |
| barabama | 8316 | 800 |  |
| ermaozi | 450 | 344 |  |
| peasoft | 362 | 111 |  |
| node-sub-zixf | 1408 | 800 |  |
| free-nodes | 61 | 35 |  |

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

- 477ms vless/reality JP 103.137.215.121:443 ← barry-far
- 462ms vless/reality JP 38.207.136.179:443 ← barabama
- 469ms vless/reality JP 103.137.215.121:443 ← barabama
- 474ms vless/reality JP 158.101.151.157:443 ← barabama
- 490ms vless/reality JP 158.101.151.157:443 ← barabama
- 454ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 692ms vless/reality HK 210.0.244.253:443 ← barabama
- 688ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 467ms vless/reality JP 116.206.93.33:443 ← barabama
- 473ms vless/reality JP 116.206.93.33:443 ← barabama
- 2738ms vless/reality HK 82.24.145.31:443 ← barabama
- 2401ms vless/reality HK 82.24.145.31:443 ← barabama
- 482ms vless/reality JP 82.47.148.34:52014 ← free18
- 451ms vless/reality JP 82.47.148.7:52014 ← barabama
- 454ms vless/reality JP 82.47.148.16:52014 ← barabama
- 484ms vless/reality JP 82.47.148.25:52014 ← barabama
- 474ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 474ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 480ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 484ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 680ms vless/reality HK 151.247.44.7:52014 ← barabama
- 663ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 879ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1109ms vless/reality HK 151.247.44.16:52014 ← free18
- 668ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 910ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 468ms vless/reality JP 82.41.50.104:20057 ← barabama
- 746ms vless/reality HK 187.54.52.254:15670 ← ghafas-all-plain
- 8500ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 6381ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 744ms vless/reality SG 66.90.116.78:443 ← free18
- 675ms vless/reality KR 8.220.198.29:443 ← barabama
- 948ms vless/reality SG 163.128.99.186:443 ← barry-far
- 747ms vless/reality SG 66.90.116.78:443 ← barabama
- 756ms vless/reality SG 66.90.116.135:443 ← barabama
- 759ms vless/reality SG 66.90.116.135:443 ← barabama
- 794ms vless/reality SG 140.245.113.33:443 ← barabama
- 839ms vless/reality SG 163.128.98.104:443 ← barry-far
- 821ms vless/reality SG 163.128.99.186:443 ← barabama
- 4961ms vless/reality SG 5.34.177.164:443 ← barry-far
- 4651ms vless/reality SG 5.34.177.164:443 ← barabama
- 736ms vless/reality KR 203.227.191.97:443 ← barabama
- 1507ms vless/reality KR 203.227.191.97:443 ← barry-far
- 3186ms vless/reality KR 47.80.19.173:2053 ← barry-far
- 2548ms vless/reality KR 47.80.19.173:2053 ← barabama
- 1204ms vless/reality SG 84.32.23.68:443 ← ermaozi
- 725ms vless/reality SG 178.83.114.34:52014 ← free18
- 732ms vless/reality SG 178.83.114.88:52014 ← free18
- 726ms vless/reality SG 178.83.114.88:52014 ← barabama
- 727ms vless/reality SG 178.83.114.34:52014 ← barabama
- 727ms vless/reality SG 178.83.114.115:52014 ← barabama
- 739ms vless/reality SG 149.88.106.72:52014 ← barabama
- 740ms vless/reality SG 149.88.106.72:52014 ← barabama
- 748ms vless/reality SG 178.83.114.25:52014 ← barabama
- 759ms vless/reality SG 178.83.114.52:52014 ← barabama
- 770ms vless/reality SG 178.83.114.25:52014 ← barabama
- 1253ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1254ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1151ms vless/reality SG 149.88.107.38:8443 ← node-sub-zixf
- 732ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 1035ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1063ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 952ms vless/reality IN 178.212.35.198:443 ← barabama
- 955ms vless/reality IN in.smrtai.top:443 ← barabama
- 961ms vless/reality IN in.smrtai.top:443 ← barabama
- 945ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 724ms vless/reality IN 155.117.141.16:52014 ← free18
- 712ms vless/reality ID 87.229.48.7:52014 ← barabama
- 717ms vless/reality KH 164.37.216.7:52014 ← barabama
- 718ms vless/reality IN 155.117.141.16:52014 ← barabama
- 720ms vless/reality IN 155.117.141.7:52014 ← barabama
- 723ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 715ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 728ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 1050ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 2602ms vless/reality BG 195.123.226.21:443 ← barry-far
- 682ms vless/reality AL 144.31.129.48:443 ← barry-far
- 787ms vless/reality LV 72.56.53.26:443 ← barry-far
- 689ms vless/reality AL 144.31.129.48:443 ← barry-far
- 1928ms vless/reality BG 195.123.226.21:443 ← barabama
