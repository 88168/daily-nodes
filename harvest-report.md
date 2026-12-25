# 节点收割报告

- 时间：2026-12-25 01:17 UTC
- TCP 预筛存活：6082 个进池；sing-box 真测通过：1467/2000（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 42, 1: 39, 2: 1690, 3: 4421}；TCP 存活分层：{0: 40, 1: 35, 2: 1577, 3: 3769}
- 未知地区 Reality：geo 前 650 -> geo 后 14
- 真测候选分层：{0: 35, 1: 32, 2: 1111, 3: 822}；通过分层：{0: 31, 1: 32, 2: 1018, 3: 386}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 35, 2: 32, 3: 13, 4: 1098, 5: 822}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 17, 1: 10, 2: 13, 3: 40}；QX 专用 300 个（含 reality+ws 2 个），分层 {0: 19, 1: 10, 2: 134, 3: 137}
- 国内反馈：黑名单排除 0，活命中 0，源外保留 0，反馈库 287 条（QX 手机真测回写，dead 7天/alive 14天过期）
- 解锁（QX前80∪Loon入选共 120 海外经节点测）：Google 119，Google+AI 114（api.openai.com 401=可达，403=地区封锁）
- 协议：{'vless': 75, 'trojan': 4, 'vmess': 1}
- 传输：{'reality': 40, 'ws-tls': 40}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 18, 'SG': 10, 'KR': 1, 'TH': 1, 'LT': 3, 'NE': 2, 'EE': 3, 'BG': 1, 'AL': 1, 'SK': 1, 'LV': 1, 'OTHER': 10, 'MX': 2, 'IE': 3, 'CR': 1, 'US': 17, 'CA': 4, 'DE': 1}（近大陆 HK/TW/JP/SG/KR/MO=29，亚洲其它=1，未知 OTHER=10，远地区=22）
- 协议×地区：{('vless', 'JP'): 18, ('vless', 'SG'): 10, ('vless', 'KR'): 1, ('vless', 'TH'): 1, ('vless', 'LT'): 3, ('vless', 'NE'): 2, ('vless', 'EE'): 3, ('vless', 'BG'): 1, ('vless', 'AL'): 1, ('vless', 'SK'): 1, ('vless', 'LV'): 1, ('vless', 'OTHER'): 10, ('vless', 'MX'): 2, ('vless', 'IE'): 3, ('trojan', 'CR'): 1, ('vless', 'US'): 13, ('vless', 'CA'): 4, ('trojan', 'US'): 3, ('vmess', 'US'): 1, ('vless', 'DE'): 1}
- 延迟 ms：min 125 / median 690 / max 4696

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 276 | 276 |  |
| morpheusadam-best | 1292 | 800 |  |
| pattn-verified | 992 | 800 |  |
| barry-far | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| ghafas-all-plain | 1495 | 800 |  |
| pawdroid | 12 | 9 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 150 | 94 |  |
| patterniha | 57 | 55 |  |
| tgparse-mixed | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| lemonnova-nodes | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| free18 | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| barabama | 3901 | 800 |  |
| ermaozi | 412 | 237 |  |
| peasoft | 363 | 91 |  |
| node-sub-zixf | 1491 | 800 |  |
| free-nodes | 61 | 34 |  |
| passionsu-cn | 37 | 36 |  |
| passionsu-jp | 15 | 2 |  |
| passionsu-sg | 12 | 10 |  |
| alirewa-sub1 | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| iboxz-mix | 343 | 278 |  |
| shaoyouvip | 36 | 36 |  |
| wlget | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| mhdi-mix | 1779 | 800 |  |
| alirewa-sub2 | 100 | 96 |  |
| alirewa-sub3 | 100 | 99 |  |
| iboxz-vless | 225 | 0 |  |
| passionsu-hk | 2 | 0 |  |
| passionsu-tw | 2 | 0 |  |
| passionsu-kr | 2 | 2 |  |
| matin-all | 0 | 0 | HTTP Error 503: Backend.max_conn reached |
| 4n0nymou3 | 1614 | 800 |  |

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

- 457ms vless/reality JP 38.207.136.179:443 ← morpheusadam-best
- 466ms vless/reality JP 158.101.151.157:443 ← barabama
- 469ms vless/reality JP 38.207.136.179:443 ← barabama
- 488ms vless/reality JP 158.101.151.157:443 ← barabama
- 495ms vless/reality JP 103.137.215.121:443 ← barabama
- 496ms vless/reality JP 88.216.193.204:443 ← barabama
- 461ms vless/reality JP 116.206.93.33:443 ← barabama
- 522ms vless/reality JP 103.137.215.121:443 ← node-sub-zixf
- 491ms vless/reality JP 116.206.93.33:443 ← barabama
- 489ms vless/reality JP 88.216.193.204:443 ← ghafas-all-plain
- 498ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 575ms vless/reality JP 31.76.91.98:443 ← 4n0nymou3
- 498ms vless/reality JP 82.47.148.16:52014 ← barabama
- 442ms vless/reality JP 82.47.148.25:52014 ← ghafas-all-plain
- 3390ms vless/reality JP 23.175.24.62:443 ← 4n0nymou3
- 728ms vless/reality SG 203.27.106.51:443 ← pattn-verified
- 774ms vless/reality SG 163.128.98.245:443 ← node-sub-zixf
- 780ms vless/reality SG 66.90.116.78:443 ← node-sub-zixf
- 792ms vless/reality SG 163.128.98.104:443 ← node-sub-zixf
- 814ms vless/reality SG 140.245.113.33:443 ← morpheusadam-best
- 763ms vless/reality SG 163.128.98.104:443 ← 4n0nymou3
- 781ms vless/reality SG 163.128.99.186:443 ← 4n0nymou3
- 807ms vless/reality SG 163.128.98.245:443 ← 4n0nymou3
- 1210ms vless/reality KR 203.227.191.97:443 ← 4n0nymou3
- 2583ms vless/reality JP 177.3.88.104:46977 ← morpheusadam-best
- 3279ms vless/reality JP 177.3.88.104:46977 ← ghafas-all-plain
- 1006ms vless/reality SG 103.106.229.177:21001 ← ghafas-all-plain
- 885ms vless/reality TH 119.59.98.52:443 ← pattn-verified
- 704ms vless/reality LT 84.32.215.27:443 ← ermaozi
- 813ms vless/reality NE 196.196.148.85:443 ← morpheusadam-best
- 643ms vless/reality EE 79.182.72.77:443 ← morpheusadam-best
- 705ms vless/reality LT 93.115.24.245:443 ← node-sub-zixf
- 801ms vless/reality BG 195.123.226.21:443 ← 4n0nymou3
- 685ms vless/reality AL 144.31.129.48:443 ← morpheusadam-best
- 727ms vless/reality LT 84.32.215.40:443 ← 4n0nymou3
- 854ms vless/reality EE 79.182.72.14:443 ← ermaozi
- 734ms vless/reality SK 196.245.153.104:443 ← morpheusadam-best
- 731ms vless/reality LV 72.56.53.26:443 ← 4n0nymou3
- 902ms vless/reality EE 79.182.72.75:443 ← morpheusadam-best
- 1104ms vless/reality NE 5889fet.es18.fenwould.pics:443 ← 4n0nymou3
- 195ms vless/ws-tls JP www.price.com.hk:443 ← passionsu-jp
- 452ms vless/ws-tls SG www.wto.org:443 ← ermaozi
- 545ms vless/ws-tls OTHER aws26-31bb.ir-learn.com:443 ← pattn-verified
- 489ms vless/ws-tls MX 216.238.78.167:443 ← barabama
- 564ms vless/ws-tls OTHER aws48-a255.ir-learn.com:443 ← pattn-verified
- 903ms vless/ws-tls OTHER aws13-e282.ir-learn.com:443 ← pattn-verified
- 622ms vless/ws-tls OTHER aws12-4383.ir-learn.com:443 ← pattn-verified
- 693ms vless/ws-tls OTHER aws50-3e74.ir-learn.com:443 ← pattn-verified
- 636ms vless/ws-tls MX 38.213.228.141:443 ← barabama
- 736ms vless/ws-tls IE 63.33.112.153:443 ← pattn-verified
- 740ms vless/ws-tls OTHER aws4873-91dd.ir-learn.com:443 ← pattn-verified
- 774ms vless/ws-tls OTHER aws14-9484.ir-learn.com:443 ← pattn-verified
- 541ms trojan/ws-tls CR 190.93.246.83:443 ← ghafas-all-plain
- 875ms vless/ws-tls OTHER aws49-1d3e.ir-learn.com:443 ← pattn-verified
- 903ms vless/ws-tls OTHER aws29-7363.ir-learn.com:443 ← pattn-verified
- 917ms vless/ws-tls IE 40.180.36.153:443 ← pattn-verified
- 957ms vless/ws-tls IE 52.210.159.34:443 ← pattn-verified
- 994ms vless/ws-tls OTHER aws11-9f19.ir-learn.com:443 ← pattn-verified
- 244ms vless/ws-tls US 104.17.18.23:443 ← pawdroid
- 226ms vless/ws-tls US 104.20.28.233:443 ← morpheusadam-best
- 261ms vless/ws-tls CA 162.159.153.184:443 ← barabama
- 125ms vless/ws-tls CA 162.159.158.179:443 ← ghafas-all-plain
- 512ms vless/ws-tls US 66.154.108.187:443 ← pawdroid
- 524ms vless/ws-tls US aws52-f20e.ir-learn.com:443 ← morpheusadam-best
- 228ms vless/ws-tls US 104.26.3.138:443 ← morpheusadam-best
- 244ms vless/ws-tls CA 162.159.152.205:443 ← morpheusadam-best
- 282ms vless/ws-tls US 104.17.148.111:443 ← morpheusadam-best
- 367ms vless/ws-tls US www.getlucky.com:443 ← ghafas-all-plain
- 502ms vless/ws-tls CA 16.54.172.77:443 ← pattn-verified
- 427ms vless/ws-tls US aws17-c3e7.ir-learn.com:443 ← morpheusadam-best
- 578ms vless/ws-tls US 15.175.80.35:443 ← morpheusadam-best
- 447ms trojan/ws-tls US 104.21.13.111:443 ← morpheusadam-best
- 586ms trojan/ws-tls US 172.67.155.224:443 ← morpheusadam-best
- 795ms vmess/ws-tls US 172.67.190.164:443 ← mhdi-mix
- 629ms vless/ws-tls US 104.21.209.174:443 ← morpheusadam-best
- 690ms trojan/ws-tls US 188.114.99.0:443 ← ghafas-all-plain
- 1015ms vless/ws-tls US 104.26.0.1:443 ← barabama
- 1193ms vless/ws-tls US 172.67.226.201:443 ← morpheusadam-best
- 1030ms vless/ws-tls DE 188.114.99.137:2083 ← morpheusadam-lite
- 4696ms vless/ws-tls US 104.19.0.1:443 ← passionsu-sg
