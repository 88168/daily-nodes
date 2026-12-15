# 节点收割报告

- 时间：2026-12-15 01:48 UTC
- 测速池：4767 个（去重后）
- TCP/TLS 存活：2694/4413；hysteria2 未测（UDP）354 个
- 选出：100 个
- 协议：{'ss': 8, 'vmess': 53, 'trojan': 11, 'vless': 18, 'hysteria2': 10}
- 地区：{'OTHER': 60, 'US': 25, 'CA': 9, 'SE': 1, 'SG': 1, 'DE': 1, 'PL': 2, 'NL': 1}
- 延迟 ms：min 3 / median 9 / max 10

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 1500 | 1195 |  |
| pattn-verified | 722 | 722 |  |
| barry-far | 1500 | 587 |  |
| ghafas-all-plain | 1490 | 1250 |  |
| pawdroid | 14 | 11 |  |
| pawdroid-en | 20 | 14 |  |
| openproxylist | 133 | 44 |  |
| patterniha | 1008 | 603 |  |
| tgparse-mixed | 1500 | 41 |  |

## 说明

- TCP 连通只过滤死节点，不保证协议握手成功、不保证国内可用；
  GitHub Actions 在海外测速，延迟排序与国内体感会有偏差，
  最终靠手机 QX url-test 自动选最快。
- hysteria2 为 UDP，TCP 测不了，最多保留 10 个未测节点。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 3ms ss OTHER 95.215.201.18:19999 ← pattn-verified
- 4ms ss US 95.215.201.18:19999 ← ghafas-all-plain
- 9ms ss OTHER 104.18.32.115:2083 ← barry-far
- 9ms ss OTHER 66.235.200.1:443 ← barry-far
- 9ms ss OTHER 216.105.168.18:443 ← barry-far
- 9ms ss US 108.181.9.202:443 ← ghafas-all-plain
- 10ms ss OTHER 173.244.56.9:443 ← barry-far
- 10ms ss OTHER 173.244.56.6:443 ← barry-far
- 3ms vmess US 129.146.77.248:39495 ← pattn-verified
- 3ms vmess US 129.146.143.80:48111 ← ghafas-all-plain
- 3ms vmess US 129.146.77.248:39495 ← ghafas-all-plain
- 3ms vmess US 129.146.77.248:39495 ← ghafas-all-plain
- 8ms vmess US 188.114.99.137:443 ← pattn-verified
- 8ms vmess US 104.17.147.222:80 ← ghafas-all-plain
- 9ms vmess US 104.18.42.163:443 ← pattn-verified
- 9ms vmess CA 162.159.140.245:8443 ← pattn-verified
- 5ms trojan US 90.98.22.143:443 ← ghafas-all-plain
- 6ms trojan OTHER 90.98.22.143:443 ← barry-far
- 6ms trojan US 90.98.22.173:443 ← ghafas-all-plain
- 6ms trojan US 90.98.22.163:443 ← ghafas-all-plain
- 6ms trojan US 199.232.78.159:443 ← ghafas-all-plain
- 6ms trojan US 199.232.78.160:443 ← ghafas-all-plain
- 6ms trojan US 167.82.64.7:443 ← ghafas-all-plain
- 7ms trojan OTHER 146.75.59.186:443 ← morpheusadam-lite
- 5ms vless OTHER 146.75.57.238:443 ← morpheusadam-best
- 8ms vless OTHER 146.75.57.111:443 ← morpheusadam-best
- 9ms vless OTHER 162.159.140.78:8880 ← pawdroid-en
- 9ms vless OTHER 104.17.83.58:8080 ← morpheusadam-best
- 9ms vless OTHER 104.18.92.243:80 ← morpheusadam-best
- 9ms vless CA 188.114.96.3:80 ← ghafas-all-plain
- 9ms vless SE 185.146.173.58:8080 ← ghafas-all-plain
- 9ms vless US 104.24.248.204:80 ← ghafas-all-plain
- 7ms trojan US 90.98.22.143:443 ← ghafas-all-plain
- 7ms trojan US ipfast.kingmna.com:443 ← ghafas-all-plain
- 8ms trojan US 66.163.112.76:443 ← ghafas-all-plain
- 9ms vmess US 188.114.99.137:443 ← pattn-verified
- 9ms vmess US 188.114.99.137:443 ← pattn-verified
- 9ms vmess US 172.67.190.164:443 ← pattn-verified
- 9ms vless US 104.16.184.194:80 ← ghafas-all-plain
- 9ms vless US 104.16.10.72:443 ← ghafas-all-plain
- 9ms vless US 104.16.148.244:8080 ← ghafas-all-plain
- 9ms vless OTHER 45.130.125.50:8880 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.244.200:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.191.18:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.253:80 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.246.2:443 ← ghafas-all-plain
- 9ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.191.10:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.28.8.207:2053 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.212:80 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.83:80 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.245.2:443 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.247.184:2095 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.244.4:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.8:443 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.246.195:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.191.192:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.24.108.9:443 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.246.195:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.190.190:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.82:80 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.51:80 ← ghafas-all-plain
- 9ms vmess CA 108.162.192.188:80 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.244.2:443 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.246.3:443 ← ghafas-all-plain
- 9ms vmess CA 188.114.96.58:443 ← ghafas-all-plain
- 9ms vmess CA 188.114.96.145:80 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.246.2:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.191:80 ← ghafas-all-plain
- 9ms vmess OTHER 203.24.108.8:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.186:80 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.190.191:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.24.108.8:443 ← ghafas-all-plain
- 9ms vmess OTHER 190.93.245.4:443 ← ghafas-all-plain
- 9ms vmess CA 198.41.208.172:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.191.9:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.81:443 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.191.20:443 ← ghafas-all-plain
- 9ms vmess CA 188.114.96.2:443 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.121:80 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.197:80 ← ghafas-all-plain
- 9ms vmess OTHER 154.92.9.96:80 ← ghafas-all-plain
- 9ms vmess CA 188.114.97.6:80 ← ghafas-all-plain
- 9ms vmess OTHER 203.30.189.191:443 ← ghafas-all-plain
- 9ms vless SG 104.26.13.31:8080 ← openproxylist
- 10ms vless OTHER 172.67.143.54:2086 ← pawdroid-en
- 10ms vless OTHER 45.12.30.207:8880 ← morpheusadam-best
- 10ms vless OTHER 45.85.118.16:2095 ← morpheusadam-best
- 10ms vless OTHER 45.85.119.160:8880 ← morpheusadam-best
- 10ms vless OTHER 45.85.118.0:8880 ← morpheusadam-best
- 未测 hysteria2 OTHER 82.38.60.15:8443 ← pattn-verified
- 未测 hysteria2 OTHER 62.210.124.146:22000 ← pattn-verified
- 未测 hysteria2 OTHER 72.56.92.120:443 ← pattn-verified
- 未测 hysteria2 OTHER fin14qr.wwwinternetvideo.click:443 ← pattn-verified
- 未测 hysteria2 OTHER 66.90.116.144:443 ← pattn-verified
- 未测 hysteria2 OTHER faq.wwwinternetvideo.click:443 ← pattn-verified
- 未测 hysteria2 DE 62.210.124.146:22000 ← pawdroid-en
- 未测 hysteria2 PL 91.211.27.231:42848 ← barry-far
- 未测 hysteria2 PL 91.211.27.231:42848 ← barry-far
- 未测 hysteria2 NL 93.119.195.207:443 ← barry-far
