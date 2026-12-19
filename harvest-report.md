# 节点收割报告

- 时间：2026-12-19 23:52 UTC
- TCP 预筛存活：5937 个进池；sing-box 真测通过：766/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 62, 2: 2328, 3: 3542}；TCP 存活分层：{0: 59, 1: 50, 2: 1851, 3: 2778}
- 未知地区 Reality：geo 前 1793 -> geo 后 65
- 真测候选分层：{0: 57, 1: 42, 2: 1101}；通过分层：{0: 38, 1: 40, 2: 688}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 57, 2: 42, 3: 17, 4: 1084}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 25, 1: 31, 2: 24}；QX 专用 80 个（含 reality+ws 6 个），分层 {0: 31, 1: 31, 2: 18}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'HK': 7, 'JP': 18, 'SG': 25, 'KR': 6, 'IN': 8, 'KH': 1, 'BG': 2, 'ID': 1, 'PH': 1, 'AL': 2, 'LV': 1, 'EE': 6, 'NE': 1, 'SK': 1}（近大陆 HK/TW/JP/SG/KR/MO=56，亚洲其它=11，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'HK'): 7, ('vless', 'JP'): 18, ('vless', 'SG'): 25, ('vless', 'KR'): 6, ('vless', 'IN'): 8, ('vless', 'KH'): 1, ('vless', 'BG'): 2, ('vless', 'ID'): 1, ('vless', 'PH'): 1, ('vless', 'AL'): 2, ('vless', 'LV'): 1, ('vless', 'EE'): 6, ('vless', 'NE'): 1, ('vless', 'SK'): 1}
- 延迟 ms：min 419 / median 899 / max 5581

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 897 | 800 |  |
| barry-far | 9111 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 20 | 19 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 129 |  |
| patterniha | 54 | 25 |  |
| tgparse-mixed | 8551 | 800 |  |
| lemonnova-nodes | 28 | 25 |  |
| free18 | 418 | 416 |  |
| barabama | 4535 | 800 |  |
| ermaozi | 423 | 322 |  |
| peasoft | 417 | 167 |  |
| node-sub-zixf | 1398 | 800 |  |
| free-nodes | 61 | 24 |  |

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

- 419ms vless/reality HK 82.24.145.31:443 ← barabama
- 660ms vless/reality JP 103.137.215.121:443 ← barry-far
- 661ms vless/reality JP 103.137.215.121:443 ← barabama
- 664ms vless/reality JP 38.207.136.179:443 ← barabama
- 675ms vless/reality JP 158.101.151.157:443 ← barabama
- 708ms vless/reality JP 158.101.151.157:443 ← barabama
- 841ms vless/reality HK 210.0.244.253:443 ← barabama
- 807ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 835ms vless/reality HK 210.0.244.253:443 ← node-sub-zixf
- 671ms vless/reality JP 116.206.93.33:443 ← barabama
- 715ms vless/reality JP 116.206.93.33:443 ← barabama
- 687ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 697ms vless/reality JP 82.47.148.34:52014 ← free18
- 699ms vless/reality JP 82.47.148.25:52014 ← barabama
- 849ms vless/reality HK 151.247.44.16:52014 ← free18
- 698ms vless/reality JP 82.47.148.34:52014 ← ghafas-all-plain
- 702ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 708ms vless/reality JP 82.47.148.7:52014 ← ghafas-all-plain
- 710ms vless/reality JP 82.47.148.16:52014 ← ghafas-all-plain
- 903ms vless/reality HK 151.247.44.7:52014 ← barabama
- 868ms vless/reality HK 151.247.44.7:52014 ← node-sub-zixf
- 846ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 933ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1023ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 990ms vless/reality JP 140.238.55.215:46935 ← node-sub-zixf
- 943ms vless/reality SG 66.90.116.78:443 ← free18
- 939ms vless/reality SG 66.90.116.78:443 ← barabama
- 945ms vless/reality SG 66.90.116.135:443 ← barabama
- 971ms vless/reality SG 5.34.177.164:443 ← barry-far
- 957ms vless/reality SG 66.90.116.135:443 ← barabama
- 1072ms vless/reality SG 5.34.177.164:443 ← barabama
- 887ms vless/reality KR 8.220.198.29:443 ← barabama
- 964ms vless/reality SG 140.245.113.33:443 ← barabama
- 922ms vless/reality SG 163.128.99.186:443 ← barry-far
- 925ms vless/reality SG 163.128.98.104:443 ← barry-far
- 929ms vless/reality SG 163.128.99.186:443 ← barabama
- 1387ms vless/reality KR 141.164.34.105:8443 ← barry-far
- 1351ms vless/reality KR 141.164.34.105:8443 ← barabama
- 867ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1031ms vless/reality KR 47.80.19.173:2053 ← barry-far
- 1054ms vless/reality KR 47.80.19.173:2053 ← barabama
- 903ms vless/reality SG 178.83.114.88:52014 ← free18
- 906ms vless/reality SG 178.83.114.34:52014 ← free18
- 915ms vless/reality SG 178.83.114.88:52014 ← pattn-verified
- 909ms vless/reality SG 149.88.106.72:52014 ← barry-far
- 900ms vless/reality SG 149.88.106.72:52014 ← barabama
- 900ms vless/reality SG 178.83.114.25:52014 ← barabama
- 902ms vless/reality SG 178.83.114.115:52014 ← barabama
- 904ms vless/reality SG 178.83.114.25:52014 ← node-sub-zixf
- 5581ms vless/reality SG 178.83.114.52:52014 ← barabama
- 1383ms vless/reality SG 146.235.18.14:47776 ← barabama
- 952ms vless/reality SG 178.83.114.34:52014 ← node-sub-zixf
- 1016ms vless/reality SG 178.83.114.115:52014 ← ghafas-all-plain
- 1383ms vless/reality SG sg.075661.xyz:47776 ← barabama
- 1200ms vless/reality SG 103.106.229.177:21004 ← node-sub-zixf
- 1206ms vless/reality SG 103.106.229.177:21003 ← node-sub-zixf
- 827ms vless/reality IN 178.212.35.198:443 ← barabama
- 823ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 988ms vless/reality IN in.smrtai.top:443 ← barabama
- 1012ms vless/reality IN in.smrtai.top:443 ← barabama
- 894ms vless/reality IN 155.117.141.16:52014 ← free18
- 899ms vless/reality IN 155.117.141.7:52014 ← barabama
- 903ms vless/reality IN 155.117.141.16:52014 ← barabama
- 888ms vless/reality IN 155.117.141.7:52014 ← ghafas-all-plain
- 898ms vless/reality KH 164.37.216.7:52014 ← node-sub-zixf
- 574ms vless/reality BG 195.123.226.21:443 ← barry-far
- 899ms vless/reality ID 87.229.48.7:52014 ← node-sub-zixf
- 905ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 561ms vless/reality AL 144.31.129.48:443 ← barry-far
- 580ms vless/reality LV 72.56.53.26:443 ← barry-far
- 424ms vless/reality EE 178.130.46.77:443 ← barabama
- 516ms vless/reality AL 144.31.129.48:443 ← barry-far
- 531ms vless/reality EE 178.130.46.77:443 ← barabama
- 839ms vless/reality EE 79.182.72.146:443 ← barry-far
- 675ms vless/reality BG 195.123.226.21:443 ← barabama
- 967ms vless/reality EE 79.182.72.146:443 ← barabama
- 636ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 494ms vless/reality EE 79.182.72.77:443 ← barry-far
- 489ms vless/reality EE 79.182.72.77:443 ← barabama
- 545ms vless/reality SK 196.245.153.104:443 ← barabama
