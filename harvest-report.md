# 节点收割报告

- 时间：2026-12-14 03:52 UTC
- 测速池：4934 个（去重后）
- TCP/TLS 存活：2914/4576；hysteria2 未测（UDP）358 个
- 选出：100 个
- 协议：{'ss': 13, 'vmess': 50, 'trojan': 8, 'vless': 19, 'hysteria2': 10}
- 地区：{'OTHER': 48, 'US': 25, 'CA': 18, 'NL': 1, 'AU': 1, 'TR': 1, 'SG': 3, 'SE': 2, 'GB': 1}
- 延迟 ms：min 4 / median 6 / max 14

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 1500 | 1199 |  |
| pattn-verified | 772 | 770 |  |
| barry-far | 1500 | 579 |  |
| ghafas-all-plain | 1490 | 1257 |  |
| pawdroid | 18 | 14 |  |
| pawdroid-en | 20 | 18 |  |
| openproxylist | 136 | 39 |  |
| patterniha | 1008 | 660 |  |
| tgparse-mixed | 1500 | 98 |  |

## 说明

- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；
  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，
  最终靠手机 QX url-test 自动选最快。
- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 6ms ss OTHER 38.143.66.146:19999 ← pattn-verified
- 6ms ss US 188.114.97.2:2095 ← morpheusadam-lite
- 6ms ss US 104.16.127.23:2086 ← morpheusadam-lite
- 6ms ss US 104.24.186.186:443 ← morpheusadam-lite
- 6ms ss US 104.17.214.22:443 ← morpheusadam-lite
- 6ms ss US 162.159.136.234:2053 ← morpheusadam-lite
- 6ms ss US 172.64.33.115:443 ← morpheusadam-lite
- 6ms ss US 172.67.68.101:443 ← morpheusadam-lite
- 5ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 172.64.145.93:443 ← pattn-verified
- 6ms vmess US 172.67.190.164:443 ← pattn-verified
- 6ms vmess US 104.18.42.163:443 ← pattn-verified
- 6ms vmess US 172.66.0.1:443 ← pattn-verified
- 6ms vmess US 188.114.99.137:443 ← pattn-verified
- 6ms vmess US 172.64.145.93:443 ← pattn-verified
- 4ms trojan OTHER 35.160.67.11:20230 ← morpheusadam-best
- 5ms trojan OTHER 35.87.145.231:20230 ← morpheusadam-best
- 13ms trojan CA 188.114.96.3:443 ← ghafas-all-plain
- 14ms trojan OTHER 104.21.28.88:443 ← morpheusadam-best
- 14ms trojan CA 188.114.96.7:443 ← ghafas-all-plain
- 14ms trojan CA 188.114.97.3:443 ← ghafas-all-plain
- 14ms trojan US www.calmlunch.com:443 ← ghafas-all-plain
- 14ms trojan OTHER 188.114.98.0:443 ← patterniha
- 6ms vless NL 188.114.97.6:80 ← pawdroid-en
- 6ms vless OTHER 172.67.179.98:8880 ← pawdroid-en
- 6ms vless OTHER 162.159.0.53:2095 ← morpheusadam-best
- 6ms vless OTHER 104.18.26.90:443 ← morpheusadam-best
- 6ms vless CA 151.101.2.219:80 ← ghafas-all-plain
- 6ms vless CA 188.114.97.2:8443 ← ghafas-all-plain
- 6ms vless US 104.16.184.194:80 ← ghafas-all-plain
- 6ms vless US 104.24.248.204:80 ← ghafas-all-plain
- 6ms vmess US 172.67.190.164:443 ← pattn-verified
- 6ms vmess US 172.64.145.93:443 ← pattn-verified
- 6ms vmess US 104.18.42.163:443 ← pattn-verified
- 6ms vmess US guanwang.awsno.com:443 ← pattn-verified
- 6ms vmess US 38.143.66.142:1270 ← pattn-verified
- 6ms ss US 104.18.26.94:443 ← morpheusadam-lite
- 6ms ss US 104.24.147.64:80 ← morpheusadam-lite
- 6ms ss OTHER 162.159.135.42:8443 ← morpheusadam-lite
- 6ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 6ms vmess CA 188.114.96.1:443 ← ghafas-all-plain
- 6ms vmess CA 162.159.135.234:2083 ← ghafas-all-plain
- 6ms vmess OTHER 154.92.9.115:443 ← ghafas-all-plain
- 6ms vmess CA 162.159.130.208:8080 ← ghafas-all-plain
- 6ms vmess CA 173.245.59.8:443 ← ghafas-all-plain
- 6ms vmess CA 188.114.96.19:80 ← ghafas-all-plain
- 6ms vmess CA 162.159.152.4:443 ← ghafas-all-plain
- 6ms vmess OTHER 203.23.104.242:2053 ← ghafas-all-plain
- 6ms vmess AU 1.1.1.1:443 ← ghafas-all-plain
- 6ms vmess CA 162.159.129.17:80 ← ghafas-all-plain
- 6ms vmess OTHER 154.92.9.29:443 ← ghafas-all-plain
- 6ms vmess CA 173.245.49.10:8443 ← ghafas-all-plain
- 6ms ss OTHER 104.18.32.115:2083 ← tgparse-mixed
- 6ms vless TR 104.16.148.244:8080 ← openproxylist
- 6ms vless SG 104.26.13.31:8080 ← openproxylist
- 6ms vless SG 104.18.109.147:2052 ← openproxylist
- 7ms vless SE 185.146.173.58:8080 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.115:80 ← ghafas-all-plain
- 7ms vmess OTHER 203.23.106.26:2053 ← ghafas-all-plain
- 7ms vmess SE 185.146.173.59:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.24.108.8:443 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.99:80 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.186:80 ← ghafas-all-plain
- 7ms vmess CA 198.41.193.181:80 ← ghafas-all-plain
- 7ms vmess OTHER 203.30.191.10:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.23.106.26:443 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.65:80 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.69:80 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.197:80 ← ghafas-all-plain
- 7ms vmess OTHER 203.30.191.18:443 ← ghafas-all-plain
- 7ms vmess OTHER 195.85.23.225:443 ← ghafas-all-plain
- 7ms vmess GB 185.162.228.110:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.30.188.188:443 ← ghafas-all-plain
- 7ms vmess CA 198.41.203.1:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.24.108.9:443 ← ghafas-all-plain
- 7ms vmess OTHER 154.92.9.174:80 ← ghafas-all-plain
- 7ms vmess OTHER 203.30.191.3:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.34.80.107:443 ← ghafas-all-plain
- 7ms vmess OTHER 203.24.108.8:443 ← ghafas-all-plain
- 7ms ss OTHER 66.235.200.1:443 ← tgparse-mixed
- 7ms vless SG www.gov.se:8080 ← openproxylist
- 8ms vmess OTHER 203.23.106.157:443 ← ghafas-all-plain
- 10ms vmess CA 158.51.123.34:443 ← ghafas-all-plain
- 12ms vless OTHER 15.204.97.219:23576 ← pattn-verified
- 12ms vless OTHER 15.204.97.216:23576 ← pattn-verified
- 14ms vless OTHER 188.114.97.6:2053 ← pattn-verified
- 14ms vless OTHER 15.204.97.219:23576 ← pattn-verified
- 14ms vless OTHER 15.204.97.216:23576 ← pattn-verified
- 14ms vless CA 188.114.98.0:443 ← ghafas-all-plain
- 未测 hysteria2 OTHER 82.38.60.15:8443 ← pattn-verified
- 未测 hysteria2 OTHER 172.87.24.53:8443 ← pattn-verified
- 未测 hysteria2 OTHER 51.15.19.206:8443 ← pattn-verified
- 未测 hysteria2 OTHER 62.210.124.146:22000 ← pattn-verified
- 未测 hysteria2 OTHER 173.249.207.119:443 ← pattn-verified
- 未测 hysteria2 OTHER 72.56.92.120:443 ← pattn-verified
- 未测 hysteria2 OTHER 146.103.102.187:443 ← pattn-verified
- 未测 hysteria2 OTHER 82.24.142.18:443 ← pattn-verified
- 未测 hysteria2 OTHER fin14qr.wwwinternetvideo.click:443 ← pattn-verified
- 未测 hysteria2 OTHER faq.wwwinternetvideo.click:443 ← pattn-verified
