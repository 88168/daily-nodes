# 节点收割报告

- 时间：2026-12-22 07:05 UTC
- TCP 预筛存活：5868 个进池；sing-box 真测通过：806/1200（generate_204 三目标任二 204，协议鉴权+转发全链路）
- 测速池分层：{0: 80, 1: 94, 2: 1989, 3: 3820}；TCP 存活分层：{0: 66, 1: 83, 2: 1581, 3: 3145}
- 未知地区 Reality：geo 前 1708 -> geo 后 56
- 真测候选分层：{0: 60, 1: 62, 2: 1078}；通过分层：{0: 39, 1: 56, 2: 711}（0=JP/HK Reality，1=SG/KR/TW/MO Reality，2=其它 Reality，3=非 Reality）；候选分组 {0: 60, 2: 62, 3: 22, 4: 1056}（0=JP/HK，1=未知，2=SG/KR/TW/MO，3=亚洲其它，4=远地区，5=非 Reality，均为 Reality 除 5）
- 选出：通用 80 个（过滤 reality+ws，Loon/QX 通用），分层 {0: 19, 1: 27, 2: 34}；QX 专用 80 个（含 reality+ws 2 个），分层 {0: 21, 1: 27, 2: 32}
- 协议：{'vless': 80}
- 传输：{'reality': 80}（v6 只选 reality；出现其它传输说明 Reality 通过数低于 min-alive、触发了补位）
- 地区：{'JP': 13, 'HK': 6, 'KR': 10, 'SG': 16, 'TW': 1, 'IN': 4, 'ID': 1, 'KH': 1, 'PH': 2, 'AT': 1, 'AL': 2, 'LV': 2, 'RO': 2, 'NE': 2, 'EE': 2, 'BG': 2, 'BA': 1, 'SK': 2, 'IL': 1, 'IE': 3, 'MX': 1, 'LU': 1, 'BE': 3, 'CZ': 1}（近大陆 HK/TW/JP/SG/KR/MO=46，亚洲其它=8，未知 OTHER=0，远地区=0）
- 协议×地区：{('vless', 'JP'): 13, ('vless', 'HK'): 6, ('vless', 'KR'): 10, ('vless', 'SG'): 16, ('vless', 'TW'): 1, ('vless', 'IN'): 4, ('vless', 'ID'): 1, ('vless', 'KH'): 1, ('vless', 'PH'): 2, ('vless', 'AT'): 1, ('vless', 'AL'): 2, ('vless', 'LV'): 2, ('vless', 'RO'): 2, ('vless', 'NE'): 2, ('vless', 'EE'): 2, ('vless', 'BG'): 2, ('vless', 'BA'): 1, ('vless', 'SK'): 2, ('vless', 'IL'): 1, ('vless', 'IE'): 3, ('vless', 'MX'): 1, ('vless', 'LU'): 1, ('vless', 'BE'): 3, ('vless', 'CZ'): 1}
- 延迟 ms：min 76 / median 732 / max 7098

## 各源抓取

| 源 | 抓到 | 去重新增 | 备注 |
|---|---|---|---|
| morpheusadam-lite | 300 | 299 |  |
| morpheusadam-best | 2000 | 800 |  |
| pattn-verified | 882 | 800 |  |
| barry-far | 8994 | 800 |  |
| ghafas-all-plain | 1494 | 800 |  |
| pawdroid | 16 | 15 |  |
| pawdroid-en | 20 | 20 |  |
| openproxylist | 150 | 128 |  |
| patterniha | 183 | 111 |  |
| tgparse-mixed | 8427 | 800 |  |
| lemonnova-nodes | 12 | 10 |  |
| free18 | 4 | 3 |  |
| barabama | 7615 | 800 |  |
| ermaozi | 455 | 328 |  |
| peasoft | 388 | 92 |  |
| node-sub-zixf | 1423 | 800 |  |
| free-nodes | 61 | 33 |  |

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

- 451ms vless/reality JP 38.207.136.179:443 ← barabama
- 469ms vless/reality JP 158.101.151.157:443 ← barabama
- 450ms vless/reality JP 88.216.193.204:443 ← node-sub-zixf
- 541ms vless/reality JP 103.137.215.121:443 ← barabama
- 699ms vless/reality HK 8.217.1.203:8443 ← ermaozi
- 871ms vless/reality JP 23.175.24.78:443 ← barry-far
- 968ms vless/reality JP 23.175.24.80:443 ← ghafas-all-plain
- 1914ms vless/reality JP 104.192.82.52:443 ← node-sub-zixf
- 451ms vless/reality JP 82.47.148.25:52014 ← barabama
- 436ms vless/reality JP 82.47.148.16:52014 ← node-sub-zixf
- 648ms vless/reality HK 151.247.44.7:52014 ← barabama
- 446ms vless/reality JP 82.47.148.34:52014 ← node-sub-zixf
- 630ms vless/reality HK 151.247.44.16:52014 ← ghafas-all-plain
- 656ms vless/reality KR 8.220.198.29:443 ← barabama
- 732ms vless/reality SG 66.90.116.135:443 ← pattn-verified
- 701ms vless/reality SG 66.90.116.78:443 ← barabama
- 670ms vless/reality KR 203.227.191.97:443 ← barry-far
- 853ms vless/reality SG 163.128.98.104:443 ← barry-far
- 894ms vless/reality SG 163.128.99.186:443 ← barry-far
- 902ms vless/reality SG 163.128.98.245:443 ← barry-far
- 1391ms vless/reality SG 140.245.113.33:443 ← barabama
- 1162ms vless/reality KR 141.164.34.105:8443 ← barabama
- 1205ms vless/reality SG 149.88.106.81:8443 ← node-sub-zixf
- 550ms vless/reality TW 136.176.200.7:52014 ← node-sub-zixf
- 620ms vless/reality KR 158.247.218.240:52014 ← node-sub-zixf
- 622ms vless/reality KR 141.164.37.134:52014 ← node-sub-zixf
- 622ms vless/reality KR 141.164.34.105:52014 ← node-sub-zixf
- 631ms vless/reality KR 158.247.233.85:52014 ← node-sub-zixf
- 632ms vless/reality KR 141.164.54.56:52014 ← node-sub-zixf
- 694ms vless/reality SG 178.83.114.34:52014 ← barabama
- 697ms vless/reality SG 178.83.114.52:52014 ← barabama
- 701ms vless/reality SG 178.83.114.88:52014 ← barabama
- 641ms vless/reality KR 158.247.239.153:52014 ← node-sub-zixf
- 687ms vless/reality KR 158.247.197.93:52014 ← node-sub-zixf
- 764ms vless/reality SG 149.88.106.72:52014 ← barabama
- 794ms vless/reality SG 149.88.107.54:52014 ← node-sub-zixf
- 805ms vless/reality SG 149.88.106.76:52014 ← node-sub-zixf
- 766ms vless/reality SG 149.88.107.38:52014 ← tgparse-mixed
- 1809ms vless/reality SG 146.235.18.14:47776 ← barabama
- 5573ms vless/reality HK 82.24.145.31:443 ← barabama
- 5977ms vless/reality HK 82.24.145.119:443 ← barabama
- 2698ms vless/reality SG 5.34.177.164:443 ← barry-far
- 4375ms vless/reality JP 140.238.55.215:46935 ← barabama
- 4380ms vless/reality JP jp.075661.xyz:46935 ← barabama
- 4464ms vless/reality JP 177.3.88.104:46977 ← node-sub-zixf
- 926ms vless/reality IN 178.212.35.198:443 ← barabama
- 960ms vless/reality IN in.smrtai.top:443 ← barabama
- 7098ms vless/reality HK 156.226.168.221:35193 ← tgparse-mixed
- 705ms vless/reality IN 155.117.141.16:52014 ← barabama
- 705ms vless/reality ID 87.229.48.7:52014 ← barabama
- 709ms vless/reality KH 164.37.216.7:52014 ← barabama
- 733ms vless/reality IN 155.117.141.7:52014 ← barabama
- 702ms vless/reality PH 217.119.143.9:52014 ← node-sub-zixf
- 709ms vless/reality PH 217.119.143.18:52014 ← node-sub-zixf
- 676ms vless/reality AT 62.60.239.64:443 ← barry-far
- 712ms vless/reality AL 144.31.129.48:443 ← barry-far
- 791ms vless/reality LV 72.56.53.26:443 ← barry-far
- 804ms vless/reality RO 46.28.67.55:443 ← barabama
- 818ms vless/reality NE 196.196.148.85:443 ← barabama
- 820ms vless/reality EE 79.182.72.77:443 ← barabama
- 827ms vless/reality RO 79.108.166.145:443 ← barabama
- 760ms vless/reality AL leviko-al2406.shopingggg.ir:443 ← barry-far
- 814ms vless/reality EE 79.182.72.98:443 ← barry-far
- 1022ms vless/reality BG 195.123.226.21:443 ← barry-far
- 1211ms vless/reality NE 196.196.148.227:443 ← node-sub-zixf
- 1311ms vless/reality BA 45.8.147.155:443 ← barry-far
- 995ms vless/reality SK 196.245.153.104:443 ← barabama
- 1882ms vless/reality LV 94.183.234.245:443 ← pattn-verified
- 1669ms vless/reality SK 196.245.153.111:443 ← barabama
- 2038ms vless/reality IL 5d0319t.nl7.h1clayd.click:443 ← barabama
- 80ms vless/reality IE 185.204.92.7:52014 ← node-sub-zixf
- 76ms vless/reality IE 185.204.92.16:52014 ← node-sub-zixf
- 634ms vless/reality IE 212.80.221.206:3939 ← barry-far
- 264ms vless/reality MX 151.242.20.34:52014 ← node-sub-zixf
- 762ms vless/reality BG 195.123.227.30:4443 ← tgparse-mixed
- 604ms vless/reality LU leviko-lu9294.shopingggg.ir:52014 ← ghafas-all-plain
- 659ms vless/reality BE 82.152.192.176:52014 ← barabama
- 666ms vless/reality BE 82.152.192.160:52014 ← barabama
- 669ms vless/reality BE 82.152.192.7:52014 ← barabama
- 693ms vless/reality CZ 91.146.124.16:52014 ← barabama
