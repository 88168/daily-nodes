# 节点收割报告

- 时间：2026-12-16 02:47 UTC
- 测速池：1703 个（去重后）
- TCP/TLS 存活：1274/1651；hysteria2 未测（UDP）52 个
- 选出：80 个
- 协议：{'ss': 8, 'vmess': 8, 'trojan': 44, 'vless': 12, 'hysteria2': 8}
- 地区：{'OTHER': 33, 'US': 19, 'SG': 3, 'RU': 1, 'FR': 20, 'GB': 3, 'JP': 1}
- 延迟 ms：min 2 / median 20 / max 58

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 400 | 100 |  |
| pattn-verified | 400 | 400 |  |
| barry-far | 400 | 301 |  |
| ghafas-all-plain | 400 | 358 |  |
| pawdroid | 20 | 20 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 147 | 114 |  |
| patterniha | 114 | 44 |  |
| tgparse-mixed | 400 | 47 |  |

## 说明

- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；
  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，
  最终靠手机 QX url-test 自动选最快。
- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 2ms ss OTHER 169.197.142.68:19999 ← pattn-verified
- 2ms ss OTHER 137.184.89.151:19999 ← pattn-verified
- 6ms ss US 172.66.44.55:443 ← barry-far
- 2ms ss US 172.66.46.225:8443 ← barry-far
- 13ms ss OTHER 23.150.152.38:19999 ← pattn-verified
- 32ms ss OTHER 188.208.51.18:19999 ← pattn-verified
- 21ms ss OTHER 38.143.66.146:19999 ← pattn-verified
- 21ms ss OTHER 95.215.201.18:19999 ← pattn-verified
- 2ms vmess US 169.197.142.68:1270 ← pattn-verified
- 3ms vmess US 169.197.142.68:1270 ← pattn-verified
- 5ms vmess US 172.67.190.164:443 ← pattn-verified
- 9ms vmess US 23.150.152.65:1270 ← pattn-verified
- 20ms vmess US 172.66.203.67:443 ← pattn-verified
- 11ms vmess US 23.150.152.65:1270 ← pattn-verified
- 17ms vmess US 172.67.190.164:443 ← pattn-verified
- 17ms vmess US 188.114.99.137:443 ← pattn-verified
- 42ms trojan SG mfa.gov.ua:443 ← morpheusadam-lite
- 54ms trojan SG www.wto.org:8443 ← morpheusadam-lite
- 41ms trojan SG ip.sb:8443 ← morpheusadam-lite
- 16ms trojan RU 45.67.215.153:443 ← morpheusadam-lite
- 17ms trojan FR 104.26.4.57:443 ← morpheusadam-lite
- 17ms trojan FR 104.19.229.21:443 ← morpheusadam-lite
- 16ms trojan FR 104.18.152.207:443 ← morpheusadam-lite
- 18ms trojan GB 217.163.76.254:443 ← morpheusadam-lite
- 5ms vless OTHER 104.16.148.244:8080 ← pattn-verified
- 55ms vless OTHER 188.114.98.0:443 ← pattn-verified
- 30ms vless OTHER 188.114.98.0:443 ← pattn-verified
- 15ms vless OTHER 173.249.207.201:443 ← pattn-verified
- 58ms vless OTHER 188.114.98.0:443 ← pattn-verified
- 16ms trojan FR 104.16.7.70:443 ← morpheusadam-lite
- 20ms trojan US 8.6.112.206:443 ← morpheusadam-lite
- 18ms trojan OTHER 81.28.12.12:443 ← morpheusadam-lite
- 21ms trojan FR 104.18.152.103:443 ← morpheusadam-lite
- 21ms trojan FR 104.16.174.12:443 ← morpheusadam-lite
- 17ms trojan FR 104.21.17.125:443 ← morpheusadam-lite
- 19ms trojan FR 104.18.152.152:443 ← morpheusadam-lite
- 15ms trojan OTHER 90.98.37.80:443 ← morpheusadam-lite
- 19ms trojan FR 104.17.147.22:443 ← morpheusadam-lite
- 19ms trojan FR 104.20.6.134:443 ← morpheusadam-lite
- 20ms trojan US 185.18.250.117:443 ← morpheusadam-lite
- 21ms trojan FR 104.16.174.34:443 ← morpheusadam-lite
- 19ms trojan FR 104.18.152.210:443 ← morpheusadam-lite
- 21ms trojan FR 199.181.197.99:443 ← morpheusadam-lite
- 22ms trojan FR 216.24.57.7:443 ← morpheusadam-lite
- 23ms trojan FR 104.16.174.36:443 ← morpheusadam-lite
- 20ms trojan FR 104.16.174.14:443 ← morpheusadam-lite
- 21ms trojan FR 104.16.174.22:443 ← morpheusadam-lite
- 26ms trojan FR 104.16.174.44:443 ← morpheusadam-lite
- 19ms trojan US 45.67.215.95:443 ← morpheusadam-lite
- 24ms trojan FR 104.16.174.46:443 ← morpheusadam-lite
- 24ms trojan US 104.17.228.60:443 ← morpheusadam-lite
- 26ms trojan OTHER www.box.com:443 ← morpheusadam-lite
- 23ms trojan FR 104.17.111.1:443 ← morpheusadam-lite
- 26ms trojan OTHER 212.183.88.172:443 ← morpheusadam-lite
- 28ms trojan OTHER 212.183.88.156:443 ← morpheusadam-lite
- 30ms trojan GB 217.163.76.227:443 ← morpheusadam-lite
- 28ms trojan GB 217.163.76.89:443 ← morpheusadam-lite
- 25ms trojan OTHER kfjdi.pages.dev:443 ← morpheusadam-lite
- 23ms trojan OTHER 194.76.18.122:443 ← morpheusadam-lite
- 28ms trojan OTHER 185.158.133.107:443 ← morpheusadam-lite
- 26ms trojan OTHER pardazeshvpn-tg7.pages.dev:443 ← morpheusadam-lite
- 29ms trojan OTHER 212.183.88.194:443 ← morpheusadam-lite
- 22ms trojan OTHER 172.67.118.45:2053 ← morpheusadam-lite
- 24ms trojan US 185.238.228.6:443 ← morpheusadam-lite
- 32ms trojan US news.microsoft.com:443 ← morpheusadam-lite
- 3ms vless US 104.26.13.31:8080 ← pawdroid
- 3ms vless OTHER 104.16.107.139:8880 ← pawdroid-en
- 15ms vless OTHER 104.16.0.1:443 ← pawdroid-en
- 13ms vless OTHER 104.16.133.220:443 ← pawdroid-en
- 41ms vless OTHER 38.145.220.193:443 ← pattn-verified
- 29ms vless OTHER 38.76.150.25:443 ← pattn-verified
- 8ms vless US 8.35.211.125:2087 ← pawdroid
- 未测 hysteria2 JP 8.209.253.145:16888 ← barry-far
- 未测 hysteria2 US 54.213.89.22:443 ← barry-far
- 未测 hysteria2 OTHER 171.22.183.158:42848 ← barry-far
- 未测 hysteria2 OTHER 201.24.112.77:500 ← barry-far
- 未测 hysteria2 OTHER 201.24.112.77:500 ← barry-far
- 未测 hysteria2 OTHER 31.76.80.69:443 ← barry-far
- 未测 hysteria2 OTHER 128.140.7.223:30000 ← barry-far
- 未测 hysteria2 OTHER 216.73.157.142:443 ← barry-far
