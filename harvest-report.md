# 节点收割报告

- 时间：2026-12-23 04:32 UTC
- TCP 预筛存活：5947 个进池；sing-box 真测通过：658/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 66, 1: 74, 2: 2220, 3: 3640}；TCP 存活分层：{0: 53, 1: 62, 2: 1756, 3: 2738}
- 未知地区 Reality：geo 前 1732 -> geo 后 69
- 真测候选分层：{0: 46, 1: 21, 2: 783, 3: 350}；通过分层：{0: 36, 1: 17, 2: 489, 3: 116}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 46, 2: 21, 3: 13, 4: 770, 5: 350}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 23, 1: 10, 2: 7, 3: 40}；QX 专用 80 个（含 reality+ws 1 个），分层 {0: 24, 1: 10, 2: 6, 3: 40}
- 协议：{'vless': 51, 'trojan': 7, 'hysteria2': 6, 'vmess': 6, 'ss': 10}
- 传输：{'reality': 40, 'ws-tls': 13, 'tls': 6, 'hy2': 6, 'plain': 5, 'ss': 10}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 36, 'HK': 13, 'KR': 4, 'SG': 15, 'IN': 2, 'EE': 2, 'AL': 1, 'GR': 1, 'RO': 1, 'OTHER': 1, 'CR': 1, 'TW': 3}（近大陆 HK/TW/JP/SG/KR/MO=71，亚洲其它=2，未知 OTHER=1，远地区=0）
- 协议×地区：{('vless', 'JP'): 22, ('vless', 'HK'): 8, ('vless', 'KR'): 4, ('vless', 'SG'): 10, ('vless', 'IN'): 2, ('vless', 'EE'): 2, ('vless', 'AL'): 1, ('vless', 'GR'): 1, ('vless', 'RO'): 1, ('trojan', 'JP'): 1, ('trojan', 'HK'): 2, ('trojan', 'OTHER'): 1, ('trojan', 'CR'): 1, ('hysteria2', 'HK'): 3, ('hysteria2', 'TW'): 2, ('trojan', 'SG'): 1, ('vmess', 'JP'): 6, ('trojan', 'TW'): 1, ('ss', 'JP'): 6, ('ss', 'SG'): 4, ('hysteria2', 'JP'): 1}
- 延迟 ms：min 75 / median 726 / max 7339

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 902 | 800 |  |
| barry-far | 8327 | 800 |  |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 8 | 8 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 115 |  |
| patterniha | 42 | 22 |  |
| tgparse-mixed | 7759 | 800 |  |
| lemonnova-nodes | 0 | 0 |  |
| free18 | 4 | 3 |  |
| barabama | 4287 | 800 |  |
| ermaozi | 454 | 314 |  |
| peasoft | 389 | 76 |  |
| node-sub-zixf | 1403 | 800 |  |
| free-nodes | 61 | 33 |  |
| passionsu-cn | 37 | 37 |  |
| passionsu-jp | 16 | 2 |  |
| passionsu-sg | 8 | 4 |  |
| alirewa-sub1 | 100 | 88 |  |
| iboxz-mix | 346 | 276 |  |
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

- 416ms vless/reality JP 38.207.136.179:443 ← barabama
- 424ms vless/reality JP 158.101.151.157:443 ← barabama
- 430ms vless/reality JP 103.137.215.121:443 ← barabama
- 436ms vless/reality JP 116.206.93.33:443 ← barabama
- 438ms vless/reality JP 158.101.151.157:443 ← barabama
- 440ms vless/reality JP 103.137.215.121:443 ← barabama
- 415ms vless/reality JP 38.207.136.179:443 ← node-sub-zixf
- 436ms vless/reality JP 116.206.93.33:443 ← node-sub-zixf
- 411ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 949ms vless/reality HK 82.24.145.119:443 ← barabama
- 860ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 609ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 497ms vless/reality JP 82.47.148.16:52014 ← barabama
- 496ms vless/reality JP 82.47.148.25:52014 ← barabama
- 407ms vless/reality JP 82.41.50.104:20057 ← barabama
- 813ms vless/reality JP 140.238.55.215:46935 ← barabama
- 1115ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← iboxz-mix
- 1550ms vless/reality JP 177.3.88.104:46977 ← barry-far
- 1036ms vless/reality HK cdn-usa.peregrine-sub.net:25323 ← tgparse-mixed
- 2225ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 3607ms vless/reality HK 82.24.145.31:443 ← barabama
- 610ms vless/reality KR 8.220.198.29:443 ← barabama
- 740ms vless/reality SG 163.128.98.245:443 ← barry-far
- 747ms vless/reality SG 163.128.99.186:443 ← barry-far
- 759ms vless/reality SG 140.245.113.33:443 ← barabama
- 726ms vless/reality SG 163.128.98.104:443 ← barry-far
- 732ms vless/reality SG 163.128.98.104:443 ← barry-far
- 764ms vless/reality KR 203.227.191.97:443 ← node-sub-zixf
- 1002ms vless/reality SG 66.90.116.78:443 ← barabama
- 1002ms vless/reality KR 203.227.191.97:443 ← barabama
- 967ms vless/reality SG 103.106.229.177:21001 ← tgparse-mixed
- 4210ms vless/reality JP 23.175.24.78:443 ← iboxz-mix
- 1074ms vless/reality IN in.smrtai.top:443 ← barabama
- 1074ms vless/reality IN 178.212.35.198:443 ← node-sub-zixf
- 677ms vless/reality EE 79.182.72.98:443 ← barry-far
- 738ms vless/reality AL 144.31.129.48:443 ← barry-far
- 724ms vless/reality EE 79.182.72.77:443 ← barabama
- 777ms vless/reality GR 85.90.197.220:443 ← barry-far
- 781ms vless/reality RO 46.28.67.55:443 ← barabama
- 7339ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 617ms vless/ws-tls JP 45.32.250.130:443 ← barabama
- 438ms trojan/tls JP logical-kodiak.otter826.click:443 ← passionsu-jp
- 909ms vless/ws-tls HK 43.159.1.170:443 ← barabama
- 989ms vless/ws-tls HK 124.244.55.157:443 ← barabama
- 888ms trojan/tls HK peaceful-lamprey.otter826.click:443 ← ghafas-all-plain
- 510ms trojan/ws-tls OTHER proxy.csctvawtfagent.com:443 ← morpheusadam-lite
- 662ms trojan/ws-tls CR 190.93.246.83:443 ← morpheusadam-best
- 698ms hysteria2/hy2 HK 202.146.222.54:443 ← ghafas-all-plain
- 748ms hysteria2/hy2 HK 202.146.222.29:443 ← ghafas-all-plain
- 547ms hysteria2/hy2 TW 160.187.100.109:443 ← ghafas-all-plain
- 555ms hysteria2/hy2 TW 103.115.109.49:443 ← ghafas-all-plain
- 452ms trojan/ws-tls SG www.wto.org:8443 ← morpheusadam-best
- 754ms vless/ws-tls JP 107.191.53.86:4798 ← barabama
- 504ms vmess/tls JP 82.47.148.26:1270 ← node-sub-zixf
- 512ms vmess/tls JP 163.8.44.17:1270 ← ghafas-all-plain
- 1398ms vless/ws-tls SG 142.91.101.39:627 ← iboxz-mix
- 1170ms vless/ws-tls SG 142.91.101.39:627 ← barabama
- 846ms trojan/tls TW iikk.j7qe.47mb.a.rros.cc:9444 ← ghafas-all-plain
- 417ms vmess/plain JP 168.110.63.247:8081 ← ghafas-all-plain
- 443ms vmess/plain JP 168.138.43.75:80 ← ghafas-all-plain
- 426ms vmess/plain JP 172.111.146.64:80 ← node-sub-zixf
- 448ms vmess/plain JP 161.33.20.255:8880 ← ghafas-all-plain
- 324ms ss/ss JP 8.216.17.86:6666 ← ghafas-all-plain
- 535ms ss/ss JP 8.209.236.2:5555 ← ghafas-all-plain
- 778ms ss/ss JP 84.247.155.196:80 ← ghafas-all-plain
- 1135ms ss/ss JP 8.216.17.189:5555 ← passionsu-cn
- 75ms vless/plain SG 104.26.13.31:8080 ← ermaozi
- 2119ms ss/ss JP 47.74.17.125:5555 ← ermaozi
- 651ms hysteria2/hy2 HK 152.32.254.68:5010 ← ghafas-all-plain
- 611ms vless/ws-tls JP 154.31.112.237:26418 ← barabama
- 833ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 918ms vless/ws-tls JP 203.137.165.164:57554 ← barabama
- 1249ms trojan/tls HK 152.175.12.244:55619 ← ghafas-all-plain
- 313ms ss/ss JP 149.88.103.207:19999 ← ghafas-all-plain
- 562ms ss/ss SG 149.88.107.47:19999 ← ermaozi
- 496ms ss/ss SG 149.88.107.74:19999 ← ermaozi
- 535ms ss/ss SG 149.88.106.74:19999 ← passionsu-sg
- 475ms ss/ss SG 155.117.215.18:19999 ← ghafas-all-plain
- 1266ms hysteria2/hy2 JP 8.209.253.145:16888 ← ghafas-all-plain
- 3087ms vless/ws-tls KR 123.111.169.70:443 ← barabama
