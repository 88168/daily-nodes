# 节点收割报告

- 时间：2026-12-23 08:17 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：626/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 68, 1: 73, 2: 2450, 3: 3409}；TCP 存活分层：{0: 50, 1: 61, 2: 1995, 3: 2491}
- 未知地区 Reality：geo 前 1958 -> geo 后 70
- 真测候选分层：{0: 44, 1: 23, 2: 783, 3: 350}；通过分层：{0: 32, 1: 19, 2: 466, 3: 109}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 44, 2: 23, 3: 12, 4: 771, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 8, 2: 13, 3: 40}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 21, 1: 8, 2: 11, 3: 40}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 69 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（入选 82 海外经节点测）：Google 81，Google+AI 69（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 44, 'trojan': 16, 'hysteria2': 3, 'vmess': 7, 'ss': 10}
- 传输：{'reality': 40, 'tls': 17, 'ws-tls': 5, 'hy2': 3, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 35, 'HK': 15, 'KR': 1, 'SG': 10, 'IN': 2, 'NE': 1, 'EE': 2, 'RO': 1, 'IL': 1, 'BG': 1, 'BA': 1, 'US': 4, 'OTHER': 4, 'TW': 2}（近大陆 HK/TW/JP/SG/KR/MO=63，亚洲其它=2，未知 OTHER=4，远地区=4）
- 协议×地区：{('vless', 'JP'): 16, ('vless', 'HK'): 4, ('vless', 'KR'): 1, ('vless', 'SG'): 7, ('vless', 'IN'): 2, ('vless', 'NE'): 1, ('vless', 'EE'): 2, ('vless', 'RO'): 1, ('vless', 'IL'): 1, ('vless', 'BG'): 1, ('vless', 'BA'): 1, ('vless', 'US'): 4, ('trojan', 'JP'): 4, ('trojan', 'HK'): 6, ('trojan', 'SG'): 3, ('vless', 'OTHER'): 3, ('trojan', 'OTHER'): 1, ('hysteria2', 'HK'): 3, ('vmess', 'JP'): 5, ('trojan', 'TW'): 2, ('vmess', 'HK'): 2, ('ss', 'JP'): 10}
- 延迟 ms：min 38 / median 850 / max 5948

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 905 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 5 | 4 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 107 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 313 |  |
| peasoft | 389 | 72 |  |
| node-sub-zixf | 1410 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 21 | 2 |  |
| passionsu-sg | 7 | 1 |  |
| alirewa-sub1 | 100 | 85 |  |
| iboxz-mix | 346 | 272 |  |
| shaoyouvip | 46 | 36 |  |
| wlget | 24 | 20 |  |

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

- 634ms vless/reality JP 38.207.136.179:443 ← barabama
- 643ms vless/reality JP 158.101.151.157:443 ← barabama
- 647ms vless/reality JP 103.137.215.121:443 ← barabama
- 652ms vless/reality JP 103.137.215.121:443 ← barabama
- 665ms vless/reality JP 116.206.93.33:443 ← barabama
- 683ms vless/reality JP 158.101.151.157:443 ← barabama
- 731ms vless/reality HK 82.24.145.119:443 ← barabama
- 691ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 634ms vless/reality JP 38.207.136.179:443 ← ghafas-all-plain
- 1157ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 680ms vless/reality JP 82.47.148.16:52014 ← barabama
- 690ms vless/reality JP 82.47.148.25:52014 ← barabama
- 728ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 748ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 1001ms vless/reality JP 140.238.55.215:46935 ← barabama
- 2650ms vless/reality HK 82.24.145.31:443 ← barabama
- 2716ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 820ms vless/reality KR 8.220.198.29:443 ← barabama
- 1028ms vless/reality SG 163.128.99.186:443 ← barry-far
- 1056ms vless/reality SG 163.128.99.186:443 ← barry-far
- 986ms vless/reality SG 66.90.116.78:443 ← barabama
- 1109ms vless/reality SG 140.245.113.33:443 ← barabama
- 1037ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1005ms vless/reality SG 163.128.98.104:443 ← barry-far
- 1667ms vless/reality SG 163.128.98.245:443 ← barry-far
- 5948ms vless/reality HK 82.24.145.31:443 ← barabama
- 879ms vless/reality IN in.smrtai.top:443 ← barabama
- 948ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 619ms vless/reality NE 196.196.148.85:443 ← pattn-verified
- 499ms vless/reality EE 79.182.72.98:443 ← barry-far
- 500ms vless/reality EE 79.182.72.77:443 ← barabama
- 573ms vless/reality RO 46.28.67.55:443 ← barabama
- 690ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 711ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1043ms vless/reality BA 45.8.147.155:443 ← barry-far
- 38ms vless/reality US 5.161.29.23:443 ← pattn-verified
- 156ms vless/reality US 207.244.243.12:443 ← pattn-verified
- 57ms vless/reality US 47.253.226.114:443 ← pattn-verified
- 44ms vless/reality US 5.161.16.83:443 ← pattn-verified
- 5885ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 685ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 626ms trojan/tls JP 94.177.131.173:443 ← barabama
- 631ms trojan/tls JP 94.177.131.173:443 ← barabama
- 646ms trojan/tls JP logical-kodiak.otter826.click:443 ← barabama
- 1224ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← barabama
- 1028ms trojan/tls HK 185.14.47.138:443 ← barabama
- 1020ms trojan/tls HK 185.14.47.138:443 ← barabama
- 1042ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 904ms trojan/tls SG 45.135.228.80:443 ← barabama
- 905ms trojan/tls SG 45.135.228.80:443 ← barabama
- 914ms trojan/tls SG 43.156.36.253:443 ← ghafas-all-plain
- 487ms vless/ws-tls OTHER dh4vwwgmsx80v.cloudfront.net:443 ← pattn-verified
- 540ms vless/ws-tls OTHER s4.ir-learn.com:443 ← alirewa-sub1
- 604ms vless/ws-tls OTHER s4.ir-learn.com:443 ← pattn-verified
- 1439ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 890ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 2323ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 675ms vmess/tls JP 82.47.148.26:1270 ← pattn-verified
- 699ms vmess/tls JP 163.8.44.17:1270 ← ghafas-all-plain
- 1072ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← barabama
- 1100ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 657ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 787ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 670ms vmess/plain JP 172.111.146.64:80 ← ghafas-all-plain
- 1181ms vmess/plain HK 38.55.96.246:2082 ← ghafas-all-plain
- 1316ms ss/ss JP 8.209.249.190:5555 ← ermaozi
- 698ms ss/ss JP 47.74.18.249:5555 ← ghafas-all-plain
- 491ms ss/ss JP 47.74.41.139:5555 ← ghafas-all-plain
- 1276ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 902ms ss/ss JP 47.245.32.129:5555 ← ghafas-all-plain
- 904ms ss/ss JP 8.209.221.90:5555 ← ghafas-all-plain
- 904ms ss/ss JP 8.216.17.86:6666 ← ghafas-all-plain
- 1299ms ss/ss JP 47.91.18.202:5555 ← ghafas-all-plain
- 1292ms ss/ss JP 8.216.14.94:5555 ← openproxylist
- 850ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 819ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 1651ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1840ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 1893ms vmess/plain HK 156.245.232.239:35043 ← ghafas-all-plain
- 488ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
