# 节点收割报告

- 时间：2026-12-16 02:22 UTC
- 测速池：4309 个（去重后）
- TCP/TLS 存活：2856/3963；hysteria2 未测（UDP）346 个
- 选出：100 个
- 协议：{'ss': 17, 'vmess': 29, 'trojan': 8, 'vless': 36, 'hysteria2': 10}
- 地区：{'IR': 2, 'OTHER': 58, 'US': 26, 'CA': 8, 'SE': 1, 'FR': 1, 'SG': 1, 'TR': 1, 'DE': 1, 'JP': 1}
- 延迟 ms：min 6 / median 6 / max 17

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 1500 | 1200 |  |
| pattn-verified | 808 | 805 |  |
| barry-far | 1500 | 621 |  |
| ghafas-all-plain | 1491 | 1227 |  |
| pawdroid | 20 | 19 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 147 | 57 |  |
| patterniha | 114 | 44 |  |
| tgparse-mixed | 1500 | 18 |  |

## 说明

- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；
  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，
  最终靠手机 QX url-test 自动选最快。
- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 6ms ss IR 185.146.173.52:8880 ← morpheusadam-best
- 6ms ss OTHER 104.21.96.1:443 ← morpheusadam-best
- 6ms ss OTHER 188.114.98.220:8080 ← morpheusadam-best
- 6ms ss OTHER 69.84.182.32:443 ← morpheusadam-best
- 6ms ss OTHER 104.16.194.245:443 ← morpheusadam-best
- 6ms ss US 172.66.44.55:443 ← barry-far
- 6ms ss US 104.18.32.115:2083 ← barry-far
- 7ms ss IR 104.19.209.229:2052 ← morpheusadam-best
- 6ms vmess US 172.66.203.67:443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 172.67.190.164:443 ← pattn-verified
- 6ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 6ms vmess OTHER 203.30.188.188:443 ← ghafas-all-plain
- 15ms trojan US 104.16.174.121:443 ← ghafas-all-plain
- 16ms trojan OTHER 104.18.8.83:443 ← morpheusadam-best
- 16ms trojan CA 188.114.96.3:443 ← ghafas-all-plain
- 16ms trojan US 172.67.149.60:443 ← ghafas-all-plain
- 17ms trojan OTHER 23.227.38.11:443 ← morpheusadam-best
- 17ms trojan OTHER 172.64.157.230:443 ← morpheusadam-best
- 17ms trojan OTHER 45.130.125.75:443 ← morpheusadam-best
- 17ms trojan CA 188.114.97.6:443 ← ghafas-all-plain
- 6ms vless US 104.26.13.31:8080 ← pawdroid
- 6ms vless US 135.84.75.75:8880 ← morpheusadam-best
- 6ms vless OTHER 104.18.27.50:8080 ← morpheusadam-best
- 6ms vless OTHER 172.67.73.253:8880 ← morpheusadam-best
- 6ms vless OTHER 172.64.35.129:80 ← morpheusadam-best
- 6ms vless OTHER 104.18.20.69:2095 ← morpheusadam-best
- 6ms vless OTHER 104.18.200.200:2086 ← morpheusadam-best
- 6ms vless OTHER 45.149.12.217:8880 ← morpheusadam-best
- 6ms vless US 104.24.87.230:80 ← ghafas-all-plain
- 6ms vless SE 185.146.173.58:8080 ← ghafas-all-plain
- 6ms vless US 104.24.247.189:80 ← ghafas-all-plain
- 6ms vless FR 185.16.110.62:443 ← ghafas-all-plain
- 6ms vless CA 188.114.97.6:8080 ← ghafas-all-plain
- 6ms vmess CA 188.114.96.19:80 ← ghafas-all-plain
- 6ms vmess CA 188.114.96.145:80 ← ghafas-all-plain
- 6ms vmess OTHER 195.85.23.225:443 ← ghafas-all-plain
- 6ms vmess US 104.21.3.99:443 ← ghafas-all-plain
- 6ms vmess OTHER 203.23.106.26:2053 ← ghafas-all-plain
- 6ms vmess US 172.67.190.164:443 ← ghafas-all-plain
- 6ms vmess US 172.67.156.121:443 ← ghafas-all-plain
- 6ms vmess US 172.66.0.1:443 ← ghafas-all-plain
- 6ms vmess US 104.19.47.27:2086 ← ghafas-all-plain
- 6ms vmess OTHER 154.92.9.6:80 ← ghafas-all-plain
- 6ms vmess US 104.24.0.1:8443 ← ghafas-all-plain
- 6ms vmess US 172.67.156.121:443 ← ghafas-all-plain
- 6ms vmess US www.windowssearchtools.com:443 ← ghafas-all-plain
- 6ms vmess OTHER 203.23.104.45:443 ← ghafas-all-plain
- 6ms vmess OTHER 190.93.246.195:443 ← ghafas-all-plain
- 6ms vmess US 172.64.145.93:443 ← ghafas-all-plain
- 6ms vmess US 172.67.187.145:80 ← ghafas-all-plain
- 6ms vmess CA 162.159.140.19:2086 ← ghafas-all-plain
- 6ms vmess OTHER 203.23.104.242:2053 ← ghafas-all-plain
- 6ms vmess US 104.17.147.222:80 ← ghafas-all-plain
- 6ms vmess US 104.18.0.1:80 ← ghafas-all-plain
- 6ms vmess CA 188.114.97.6:80 ← ghafas-all-plain
- 6ms vless SG 104.18.109.147:2052 ← openproxylist
- 6ms vless TR 104.26.13.31:8080 ← openproxylist
- 6ms vless DE 172.64.150.43:2052 ← openproxylist
- 7ms vless OTHER 104.16.148.244:8080 ← pattn-verified
- 7ms vless OTHER 104.16.107.139:8880 ← pawdroid-en
- 7ms ss OTHER 172.67.190.12:443 ← morpheusadam-best
- 7ms ss OTHER 104.21.41.184:2053 ← morpheusadam-best
- 7ms ss OTHER 172.67.190.12:8080 ← morpheusadam-best
- 7ms ss OTHER 104.21.79.82:8080 ← morpheusadam-best
- 7ms ss OTHER 104.21.41.184:443 ← morpheusadam-best
- 7ms ss OTHER 104.21.13.210:443 ← morpheusadam-best
- 7ms ss OTHER 104.17.74.206:443 ← morpheusadam-best
- 7ms ss OTHER 104.18.13.149:443 ← morpheusadam-best
- 7ms ss OTHER 104.18.16.56:2096 ← morpheusadam-best
- 7ms vless OTHER 104.20.5.134:8080 ← morpheusadam-best
- 7ms vless OTHER 173.245.58.100:2095 ← morpheusadam-best
- 7ms vless OTHER 104.16.127.23:8080 ← morpheusadam-best
- 7ms vless OTHER 104.20.19.168:8080 ← morpheusadam-best
- 7ms vless OTHER 45.131.4.188:80 ← morpheusadam-best
- 7ms vless OTHER 104.21.7.50:2052 ← morpheusadam-best
- 7ms vless OTHER 45.131.5.37:80 ← morpheusadam-best
- 7ms vless OTHER 212.183.88.193:443 ← morpheusadam-best
- 7ms vless OTHER 104.21.16.1:80 ← morpheusadam-best
- 7ms vless OTHER 104.21.44.185:8880 ← morpheusadam-best
- 7ms vless OTHER 104.18.56.155:8080 ← morpheusadam-best
- 7ms vless OTHER 104.17.147.210:2052 ← morpheusadam-best
- 7ms vless OTHER 141.193.213.21:80 ← morpheusadam-best
- 7ms vless OTHER 172.67.178.144:8880 ← morpheusadam-best
- 7ms vless OTHER 104.26.13.101:8880 ← morpheusadam-best
- 7ms vless OTHER 104.21.28.188:2052 ← morpheusadam-best
- 7ms vless OTHER 104.16.172.173:80 ← morpheusadam-best
- 7ms vless OTHER 190.93.247.155:8880 ← ghafas-all-plain
- 未测 hysteria2 OTHER 161.33.40.150:8443 ← pattn-verified
- 未测 hysteria2 OTHER dc1.evilnet.lat:443 ← pattn-verified
- 未测 hysteria2 OTHER 66.90.116.144:443 ← pattn-verified
- 未测 hysteria2 JP 8.209.253.145:16888 ← barry-far
- 未测 hysteria2 US 54.213.89.22:443 ← barry-far
- 未测 hysteria2 OTHER 171.22.183.158:42848 ← barry-far
- 未测 hysteria2 OTHER 201.24.112.77:500 ← barry-far
- 未测 hysteria2 OTHER 201.24.112.77:500 ← barry-far
- 未测 hysteria2 OTHER 31.76.80.69:443 ← barry-far
- 未测 hysteria2 OTHER 128.140.7.223:30000 ← barry-far
