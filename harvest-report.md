# 节点收割报告

- 时间：2026-12-16 05:10 UTC
- 测速池：434 个（去重后）
- TCP 预筛存活：1546 个进池；sing-box 真测通过：434/800（generate_204 两次成功，协议鉴权+转发全链路）
- 选出：80 个
- 协议：{'ss': 38, 'vmess': 8, 'trojan': 2, 'vless': 18, 'hysteria2': 14}
- 地区：{'OTHER': 66, 'US': 11, 'SG': 1, 'TR': 1, 'DE': 1}
- 延迟 ms：min 65 / median 192 / max 6785

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 300 |  |
| morpheusadam-best | 400 | 100 |  |
| pattn-verified | 400 | 400 |  |
| barry-far | 400 | 301 |  |
| ghafas-all-plain | 400 | 364 |  |
| pawdroid | 11 | 11 |  |
| pawdroid-en | 20 | 19 |  |
| openproxylist | 150 | 111 |  |
| patterniha | 114 | 44 |  |
| tgparse-mixed | 400 | 47 |  |

## 说明

- 入选节点全部经 sing-box 真连通测试（两次 generate_204 成功），
  不是 TCP/TLS 假存活；但 Actions 在海外测，不保证国内不被墙，
  延迟为海外真测延迟，最终靠手机 QX url-test 自动选最快。
- 免费节点不可信，勿走银行/重要账号流量。

## 入选节点（延迟/协议/地区/来源）

- 98ms ss OTHER 137.184.89.151:19999 ← pattn-verified
- 101ms ss OTHER 23.150.152.38:19999 ← pattn-verified
- 116ms ss OTHER 169.197.142.68:19999 ← pattn-verified
- 105ms ss OTHER 67.220.70.102:19999 ← pattn-verified
- 141ms ss OTHER 95.215.201.18:19999 ← pattn-verified
- 113ms ss OTHER 108.181.88.2:443 ← tgparse-mixed
- 74ms ss US 67.220.70.102:19999 ← openproxylist
- 160ms ss OTHER 38.143.66.146:19999 ← pattn-verified
- 65ms vmess US 154.9.249.77:20244 ← ghafas-all-plain
- 90ms vmess US 169.197.142.22:18000 ← barry-far
- 136ms vmess US 84.17.41.2:18000 ← pattn-verified
- 153ms vmess US 23.150.152.65:1270 ← pattn-verified
- 124ms vmess OTHER 169.197.142.22:18000 ← barry-far
- 155ms vmess US 108.165.57.94:59601 ← pawdroid
- 182ms vmess US guanwang.awsno.com:443 ← pattn-verified
- 202ms vmess US 23.150.152.65:1270 ← pattn-verified
- 195ms trojan SG www.wto.org:8443 ← morpheusadam-lite
- 1735ms trojan OTHER 188.114.98.0:443 ← pattn-verified
- 82ms vless OTHER 38.76.150.25:443 ← pattn-verified
- 91ms vless OTHER 38.145.220.193:443 ← pattn-verified
- 93ms vless OTHER 38.145.220.193:443 ← pattn-verified
- 103ms vless OTHER 38.76.150.25:443 ← pattn-verified
- 80ms vless OTHER 38.80.191.149:8443 ← pattn-verified
- 95ms vless OTHER 23.238.110.6:443 ← pattn-verified
- 99ms vless OTHER 172.235.32.253:443 ← pattn-verified
- 106ms vless OTHER 172.236.241.130:443 ← pattn-verified
- 173ms vless OTHER 173.249.207.201:443 ← pattn-verified
- 145ms ss OTHER 92.113.194.9:19999 ← pattn-verified
- 83ms ss TR 169.150.221.193:19999 ← openproxylist
- 88ms ss US 176.116.34.18:19999 ← openproxylist
- 166ms vless OTHER 15.204.97.219:23576 ← pattn-verified
- 167ms ss OTHER 45.86.51.18:19999 ← pattn-verified
- 192ms ss OTHER 38.107.226.140:19999 ← pattn-verified
- 174ms ss OTHER 38.128.66.32:19999 ← pattn-verified
- 174ms ss OTHER 185.230.230.18:19999 ← pattn-verified
- 185ms vless OTHER 15.204.97.219:23576 ← pattn-verified
- 181ms ss OTHER 216.106.178.169:19999 ← pattn-verified
- 182ms ss OTHER 38.64.138.135:19999 ← pattn-verified
- 179ms ss OTHER 173.244.56.6:443 ← pawdroid-en
- 125ms ss US 92.113.194.9:19999 ← openproxylist
- 190ms ss OTHER 185.215.132.9:19999 ← pattn-verified
- 191ms ss OTHER 172.111.38.72:19999 ← pattn-verified
- 192ms ss OTHER 167.88.63.99:19999 ← pattn-verified
- 194ms ss OTHER 38.121.43.225:19999 ← pattn-verified
- 197ms ss OTHER 185.215.132.18:19999 ← pattn-verified
- 197ms ss OTHER 193.151.160.9:19999 ← pattn-verified
- 198ms ss OTHER 167.88.63.39:19999 ← pattn-verified
- 168ms vless US 15.204.97.216:23576 ← ghafas-all-plain
- 203ms ss OTHER 38.91.107.188:19999 ← pattn-verified
- 203ms ss OTHER 138.197.89.234:28960 ← pattn-verified
- 242ms vless OTHER 207.244.243.12:443 ← pattn-verified
- 242ms vless OTHER 47.253.226.114:443 ← pattn-verified
- 205ms ss OTHER 38.22.17.139:19999 ← pattn-verified
- 205ms ss OTHER 169.197.140.247:19999 ← pattn-verified
- 206ms ss OTHER 38.22.17.129:19999 ← pattn-verified
- 224ms vless OTHER 5.161.16.83:443 ← pattn-verified
- 207ms ss OTHER 38.22.17.214:19999 ← pattn-verified
- 208ms ss OTHER 149.40.57.135:19999 ← pattn-verified
- 228ms vless OTHER 5.161.29.23:443 ← pattn-verified
- 214ms ss OTHER 67.220.73.178:19999 ← pattn-verified
- 214ms ss OTHER 149.40.57.133:19999 ← pattn-verified
- 258ms vless OTHER 185.95.231.156:443 ← pattn-verified
- 241ms ss OTHER 149.40.57.134:19999 ← pattn-verified
- 239ms vless OTHER 179.254.94.184:443 ← pattn-verified
- 221ms ss OTHER 38.121.43.231:19999 ← pattn-verified
- 223ms ss OTHER 149.40.57.138:19999 ← pattn-verified
- 105ms hysteria2 OTHER 179.254.94.184:8443 ← tgparse-mixed
- 497ms hysteria2 OTHER 38.207.136.9:443 ← barry-far
- 631ms hysteria2 OTHER 31.58.118.183:443 ← tgparse-mixed
- 625ms hysteria2 OTHER 128.254.186.163:13337 ← tgparse-mixed
- 657ms hysteria2 OTHER 217.60.94.247:443 ← tgparse-mixed
- 733ms hysteria2 OTHER 66.90.116.144:443 ← tgparse-mixed
- 760ms hysteria2 OTHER 66.90.116.144:443 ← tgparse-mixed
- 790ms hysteria2 OTHER promo.betust.net:443 ← tgparse-mixed
- 848ms hysteria2 OTHER 171.22.183.158:42848 ← barry-far
- 809ms hysteria2 OTHER dc1.evilnet.lat:443 ← tgparse-mixed
- 851ms hysteria2 OTHER 202.146.222.29:443 ← pawdroid-en
- 1265ms hysteria2 OTHER 47.89.232.46:8443 ← tgparse-mixed
- 1430ms hysteria2 OTHER 188.225.39.176:443 ← tgparse-mixed
- 6785ms hysteria2 DE hhhhh.apruxdomain.lol:443 ← barry-far
