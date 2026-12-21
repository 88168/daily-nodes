# 节点收割报告

- 时间：2026-12-21 05:32 UTC
- TCP 预筛存活：5796 个进池；sing-box 真测通过：752/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 73, 1: 69, 2: 2241, 3: 3526}；TCP 存活分层：{0: 63, 1: 60, 2: 1795, 3: 3065}
- 未知地区 Reality：geo 前 1911 -> geo 后 66
- 真测候选分层：{0: 57, 1: 51, 2: 1092}；通过分层：{0: 41, 1: 44, 2: 667}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 51, 3: 20, 4: 1072}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 32, 1: 33, 2: 15}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 34, 1: 33, 2: 13}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 22, 'HK': 10, 'SG': 26, 'KR': 7, 'IN': 9, 'ID': 2, 'KH': 2, 'PH': 1, 'AT': 1}（近大陆 HK/TW/JP/SG/KR/MO=65，亚洲其它=14，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 10, ('vless', 'SG'): 26, ('vless', 'KR'): 7, ('vless', 'IN'): 9, ('vless', 'ID'): 2, ('vless', 'KH'): 2, ('vless', 'PH'): 1, ('vless', 'AT'): 1}
- 延迟 ms：min 418 / median 922 / max 6546

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 917 | 800 |  |
| barry-far | 9175 | 800 |  |
| ghafas-all-plain | 1493 | 800 |  |
| pawdroid | 5 | 5 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 135 |  |
| patterniha | 54 | 24 |  |
| tgparse-mixed | 8539 | 800 |  |
| lemonnova-nodes | 40 | 29 |  |
| free18 | 4 | 3 |  |
| barabama | 8316 | 800 |  |
| ermaozi | 471 | 371 |  |
| peasoft | 441 | 183 |  |
| node-sub-zixf | 1441 | 800 |  |
| free-nodes | 61 | 33 |  |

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

- 655ms vless/reality JP 103.137.215.121:443 ← barry-far
- 640ms vless/reality JP 103.137.215.121:443 ← barabama
- 645ms vless/reality JP 116.206.93.33:443 ← barabama
- 646ms vless/reality JP 158.101.151.157:443 ← barabama
- 658ms vless/reality JP 158.101.151.157:443 ← barabama
- 659ms vless/reality JP 116.206.93.33:443 ← barabama
- 664ms vless/reality JP 38.207.136.179:443 ← barabama
- 678ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 959ms vless/reality HK 210.0.244.253:443 ← barabama
- 5784ms vless/reality HK 82.24.145.31:443 ← barabama
- 5063ms vless/reality HK 82.24.145.31:443 ← barabama
- 1452ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 418ms vless/reality HK 82.24.145.139:443 ← pattn-verified
- 1022ms vless/reality JP 23.175.24.78:443 ← barry-far
- 699ms vless/reality JP 82.47.148.25:52014 ← pattn-verified
- 6546ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 691ms vless/reality JP 82.47.148.25:52014 ← barabama
- 691ms vless/reality JP 82.47.148.7:52014 ← barabama
- 698ms vless/reality JP 82.47.148.16:52014 ← barabama
- 698ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 690ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 698ms vless/reality JP 82.47.148.34:52014 ← node-sub-zixf
- 903ms vless/reality HK 151.247.44.7:52014 ← barabama
- 695ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 1026ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1025ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 5905ms vless/reality HK 151.247.44.7:52014 ← ghafas-all-plain
- 1016ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 884ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 4912ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 4827ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 930ms vless/reality HK 187.54.52.254:15670 ← node-sub-zixf
- 979ms vless/reality SG 163.128.99.186:443 ← barry-far
- 833ms vless/reality KR 203.227.191.97:443 ← barry-far
- 832ms vless/reality KR 8.220.198.29:443 ← pattn-verified
- 4422ms vless/reality SG 5.34.177.164:443 ← barry-far
- 833ms vless/reality KR 8.220.198.29:443 ← barabama
- 838ms vless/reality KR 203.227.191.97:443 ← barabama
- 963ms vless/reality SG 66.90.116.78:443 ← barabama
- 966ms vless/reality SG 66.90.116.135:443 ← barabama
- 968ms vless/reality SG 66.90.116.78:443 ← barabama
- 968ms vless/reality SG 140.245.113.33:443 ← barabama
- 969ms vless/reality SG 66.90.116.135:443 ← barabama
- 1020ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1017ms vless/reality SG 163.128.98.104:443 ← barry-far
- 5471ms vless/reality SG 5.34.177.164:443 ← barabama
- 4308ms vless/reality KR 47.80.19.173:2053 ← barabama
- 1296ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1319ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1253ms vless/reality SG 149.88.107.38:8443 ← node-sub-zixf
- 912ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 900ms vless/reality SG 178.83.114.25:52014 ← barabama
- 903ms vless/reality SG 149.88.106.72:52014 ← barabama
- 910ms vless/reality SG 178.83.114.34:52014 ← barabama
- 922ms vless/reality SG 178.83.114.88:52014 ← barabama
- 922ms vless/reality SG 178.83.114.115:52014 ← barabama
- 928ms vless/reality SG 178.83.114.88:52014 ← barabama
- 938ms vless/reality SG 178.83.114.25:52014 ← barabama
- 943ms vless/reality SG 178.83.114.52:52014 ← barabama
- 916ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 920ms vless/reality SG 178.83.114.115:52014 ← node-sub-zixf
- 912ms vless/reality SG 149.88.107.38:52014 ← node-sub-zixf
- 1655ms vless/reality SG sg.075661.xyz:47776 ← barry-far
- 3422ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1319ms vless/reality SG 146.235.18.14:47776 ← barabama
- 999ms vless/reality IN in.smrtai.top:443 ← barabama
- 1005ms vless/reality IN 178.212.35.198:443 ← barabama
- 1112ms vless/reality IN in.smrtai.top:443 ← barabama
- 1062ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 1161ms vless/reality IN 194.61.31.126:2053 ← node-sub-zixf
- 898ms vless/reality IN 155.117.141.7:52014 ← barabama
- 909ms vless/reality IN 155.117.141.16:52014 ← barabama
- 917ms vless/reality ID 87.229.48.7:52014 ← barabama
- 921ms vless/reality IN 155.117.141.16:52014 ← barabama
- 922ms vless/reality KH 164.37.216.7:52014 ← barabama
- 900ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 926ms vless/reality KH 164.37.216.7:52014 ← ghafas-all-plain
- 921ms vless/reality IN 155.117.141.7:52014 ← node-sub-zixf
- 907ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 442ms vless/reality AT 62.60.239.64:443 ← barry-far
