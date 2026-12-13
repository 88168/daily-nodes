# 节点收割报告

- 时间：2026-12-13 12:24 UTC
- 测速池：4771 个（去重后）
- TCP/TLS 存活：2855/4418；hysteria2 未测（UDP）353 个
- 选出：100 个
- 协议：{'ss': 13, 'vmess': 12, 'trojan': 32, 'vless': 33, 'hysteria2': 10}
- 地区：{'US': 26, 'OTHER': 50, 'NL': 4, 'CA': 13, 'DE': 2, 'FR': 2, 'GB': 1, 'RU': 1, 'KR': 1}
- 延迟 ms：min 6 / median 15 / max 18

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 1500 | 1199 |  |
| pattn-verified | 863 | 863 |  |
| barry-far | 1500 | 565 |  |
| ghafas-all-plain | 1491 | 1291 |  |
| pawdroid | 12 | 8 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 138 | 39 |  |
| patterniha | 702 | 457 |  |
| tgparse-mixed | 1500 | 31 |  |

## 说明

- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；
  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，
  最终靠手机 QX url-test 自动选最快。
- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 6ms ss US 104.24.186.186:443 ← morpheusadam-lite
- 6ms ss US 108.162.195.39:443 ← morpheusadam-lite
- 6ms ss US 172.64.33.115:443 ← morpheusadam-lite
- 6ms ss US 172.64.84.146:443 ← morpheusadam-lite
- 6ms ss US 160.123.255.211:443 ← morpheusadam-lite
- 6ms ss US 162.159.153.110:443 ← morpheusadam-lite
- 6ms ss US 172.64.35.169:443 ← morpheusadam-lite
- 6ms ss US 172.64.35.192:443 ← morpheusadam-lite
- 6ms vmess US 188.114.99.137:80 ← pattn-verified
- 6ms vmess US 104.18.42.163:443 ← pattn-verified
- 6ms vmess US 141.193.213.21:8443 ← pattn-verified
- 6ms vmess US 141.193.213.20:8443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 172.67.190.164:443 ← pattn-verified
- 6ms vmess US 104.16.6.70:443 ← pattn-verified
- 6ms vmess US 141.193.213.20:8443 ← pattn-verified
- 14ms trojan US 8.47.69.0:443 ← ghafas-all-plain
- 14ms trojan US 170.114.46.6:443 ← ghafas-all-plain
- 15ms trojan US 172.64.152.23:443 ← ghafas-all-plain
- 15ms trojan US 6m1rgyieclmrx9hef1.z6-0hlnubjibwzpa85.workers.dev:443 ← ghafas-all-plain
- 15ms trojan US 104.16.174.121:443 ← ghafas-all-plain
- 15ms trojan US 104.18.152.97:443 ← ghafas-all-plain
- 16ms trojan OTHER 195.137.226.81:2087 ← morpheusadam-best
- 16ms trojan OTHER 198.202.211.2:443 ← morpheusadam-best
- 6ms vless OTHER 104.16.148.244:8080 ← pattn-verified
- 6ms vless OTHER 104.18.32.47:8080 ← pattn-verified
- 6ms vless NL 45.131.4.115:80 ← pawdroid-en
- 6ms vless OTHER 162.159.0.53:2095 ← morpheusadam-best
- 6ms vless OTHER 104.18.26.90:443 ← morpheusadam-best
- 9ms vless OTHER 104.21.39.47:8080 ← pawdroid-en
- 14ms vless CA 188.114.98.0:443 ← ghafas-all-plain
- 14ms vless US 104.24.9.103:2083 ← ghafas-all-plain
- 6ms vmess US 172.64.147.239:8443 ← pattn-verified
- 6ms ss US 172.67.69.129:443 ← morpheusadam-lite
- 7ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 8ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 8ms vmess CA 188.114.96.1:443 ← ghafas-all-plain
- 10ms ss OTHER 216.106.178.169:19999 ← pattn-verified
- 10ms ss OTHER 162.159.135.42:8443 ← morpheusadam-lite
- 11ms ss OTHER 67.220.73.178:19999 ← pattn-verified
- 13ms ss OTHER 88.216.254.18:1080 ← barry-far
- 14ms vless CA 162.159.152.118:2083 ← ghafas-all-plain
- 14ms vless NL 188.114.98.0:443 ← patterniha
- 15ms vless OTHER 104.16.7.70:2083 ← pattn-verified
- 15ms vless OTHER 104.16.79.73:443 ← pattn-verified
- 15ms vless OTHER 104.17.145.145:2083 ← pattn-verified
- 15ms vless OTHER 104.16.117.43:2083 ← pattn-verified
- 15ms vless OTHER 172.64.150.205:2083 ← pattn-verified
- 15ms vless OTHER 104.17.129.240:443 ← morpheusadam-best
- 15ms vless CA 188.114.98.0:443 ← ghafas-all-plain
- 15ms vless CA 162.159.152.118:2083 ← ghafas-all-plain
- 16ms vless NL 188.114.96.7:443 ← pawdroid-en
- 16ms trojan OTHER 172.67.217.240:443 ← morpheusadam-best
- 16ms trojan OTHER 104.18.43.204:443 ← morpheusadam-best
- 16ms trojan OTHER 104.21.24.145:443 ← morpheusadam-best
- 16ms trojan OTHER 104.18.8.83:443 ← morpheusadam-best
- 16ms trojan OTHER 104.21.28.88:443 ← morpheusadam-best
- 16ms vless CA 162.159.152.118:2083 ← ghafas-all-plain
- 16ms trojan OTHER 190.93.246.83:443 ← ghafas-all-plain
- 16ms trojan CA 188.114.97.7:443 ← ghafas-all-plain
- 16ms trojan DE 45.80.111.7:443 ← ghafas-all-plain
- 16ms trojan CA 188.114.97.6:443 ← ghafas-all-plain
- 17ms vless OTHER 104.17.145.145:2083 ← pattn-verified
- 17ms vless OTHER 104.16.10.9:443 ← pattn-verified
- 17ms vless OTHER 104.17.145.43:2083 ← pattn-verified
- 17ms vless OTHER 104.21.219.160:443 ← pattn-verified
- 17ms trojan FR 104.18.152.140:443 ← morpheusadam-best
- 17ms trojan FR 104.18.152.229:443 ← morpheusadam-best
- 17ms trojan GB 217.163.76.51:443 ← morpheusadam-best
- 17ms trojan OTHER 172.67.200.1:2083 ← morpheusadam-best
- 17ms trojan OTHER 104.21.12.87:443 ← morpheusadam-best
- 17ms trojan OTHER 104.21.29.250:443 ← morpheusadam-best
- 17ms trojan OTHER 172.66.171.139:443 ← morpheusadam-best
- 17ms vless OTHER 104.26.12.247:443 ← morpheusadam-best
- 17ms vless OTHER 162.159.39.73:8443 ← morpheusadam-best
- 17ms vless OTHER 108.162.195.192:443 ← morpheusadam-best
- 17ms trojan CA 188.114.96.3:443 ← ghafas-all-plain
- 17ms trojan CA 188.114.97.3:443 ← ghafas-all-plain
- 17ms trojan CA 188.114.97.6:443 ← ghafas-all-plain
- 17ms trojan OTHER 45.130.125.112:443 ← ghafas-all-plain
- 18ms vless OTHER 104.17.145.145:2083 ← pattn-verified
- 18ms vless OTHER 104.19.13.194:443 ← pattn-verified
- 18ms vless OTHER 195.137.226.32:443 ← pattn-verified
- 18ms vless OTHER 104.21.28.121:443 ← pattn-verified
- 18ms vless OTHER 104.17.3.81:2083 ← pattn-verified
- 18ms vless OTHER 104.17.158.218:2087 ← pawdroid-en
- 18ms trojan OTHER 104.18.41.190:8443 ← morpheusadam-best
- 18ms trojan OTHER 104.21.66.137:443 ← morpheusadam-best
- 18ms trojan OTHER 172.67.214.106:443 ← morpheusadam-best
- 18ms trojan OTHER 170.114.46.6:443 ← morpheusadam-best
- 未测 hysteria2 OTHER 62.210.124.146:22000 ← pattn-verified
- 未测 hysteria2 OTHER 72.56.92.120:443 ← pattn-verified
- 未测 hysteria2 OTHER 82.24.142.18:443 ← pattn-verified
- 未测 hysteria2 OTHER fin14qr.wwwinternetvideo.click:443 ← pattn-verified
- 未测 hysteria2 OTHER 66.90.116.144:443 ← pattn-verified
- 未测 hysteria2 US 84.32.54.215:443 ← morpheusadam-lite
- 未测 hysteria2 RU 188.225.83.219:443 ← pawdroid
- 未测 hysteria2 KR vpn-kr-003.fastervpn.world:443 ← pawdroid-en
- 未测 hysteria2 NL 46.229.243.139:8443 ← pawdroid-en
- 未测 hysteria2 DE srv-5e3ad1.21freedom.net:11592 ← pawdroid-en
