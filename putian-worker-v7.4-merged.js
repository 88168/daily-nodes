/**
 * 莆田台 + 华视界 + 凤凰台 三源合并播放（Cloudflare Worker）v7.3：v7.1 + 分片改 302 直连上游
 * v7.3 改动（2026-12-05）：分片不再经 Worker 中转字节，改成 302 跳到上游直连地址。
 * 原因：分片走 Cloudflare 中转时，国内到 Cloudflare 的速度不稳，
 * PotPlayer 实测卡在“缓冲 33%”不动（播放列表能拉到、AAC 都识别出来了，
 * 就是分片下得太慢）；上游是国内 CDN（fast.hidns.vip / cdn6.cc.cd 等），
 * 播放器直连更快。播放列表里的分片地址仍以 .ts 结尾（hktw.ts?ts=...），
 * ffmpeg / IJKPlayer 按后缀认分片类型能通过；跳转后的上游地址没有 .ts
 * 后缀也不影响（本地 ffmpeg 实测：302 跳转后能正常解出画面）。
 * 注意：上游分片地址本身没有 .ts 后缀，直接把上游地址写进播放列表的话，
 * ffmpeg 会拒掉，所以必须经过 Worker 的 .ts 地址再 302，不能省掉这层。
 * 分片请求只返回一个很小的 302，Worker 不再等上游、也不再缓存整段。
 *
 * 一个 Worker，电视只填一个地址，解决三个问题：
 * 1. 莆田台官方流地址是签名地址，约 2 小时 45 分过期，地址总变；
 *    老人不会手动刷新订阅，旧地址过期后频道就播不了。
 * 2. 央视+卫视走华视界（huashijie.tv 中国组，51 台）：
 *    地址是 live_resolve.php 解析地址，每次播放自动解析出
 *    全新的 CDN 签名流（约 4 小时有效），解析地址本身
 *    稳定、不过期。2026-12-01 用户实测：51 台在电视上全部能播。
 *    华视界是第三方中继（后端 194.147.100.152），不是官网源；
 *    若某台突然播不了，可能是华视界换了地址，重跑 huashijie.py
 *    --dump 重新生成频道表，再更新本文件即可。
 * 3. 央视-咪咕（CCTV1–CCTV17，17 台，2026-12-02 新加，v5 改走 GitHub 中转）：
 *    GitHub Actions 每 30 分钟跑 fetch_cctv_migu.py，跟 aptv 中继
 *    live.php?id=CCTVx（必须带 UA='AptvPlayer-UA'，错了就 404）
 *    拿新鲜咪咕签名地址，写进 daily-nodes 仓库的 cctv-migu.txt；
 *    Worker 每次请求从 GitHub 拉这个文件（地址最多 30 分钟旧，
 *    签名几小时才过期，够用）。
 *    为什么不让 Worker 直连中继：2026-12-02 v4 部署后实测，
 *    Worker 直连中继 17 台全失败（分组没出现），Cloudflare 连不上
 *    这个中继；GitHub Actions 的机器能连上，所以改走 GitHub 中转。
 *    咪咕 CDN 不限 UA、不锁地区，央视走这条线又快又稳
 *    （用户 2026-12-02 在香色闺阁里实测：央视能播、还快）。
 *    cctv-migu.txt 拉不到就跳过央视分组，不影响其他分组。
 *    注意：华视界分组里本来就有 CCTV1–17（走第三方中继解析），
 *    这里是第二路央视（咪咕直连），两路并存，播不了就换另一路。
 * 4. 凤凰台（资讯/中文/香港，3 台）走凤凰官方 API：
 *    m.fengshows.com/api/v3/hub/live/auth-url，实时取签名地址
 *    （几小时过期，每次请求都取新的）。海外生成的地址国内能播
 *    （用户 2026-12-01 在 IPTV 上实测直链能播），不认 IP，和莆田一样。
 *    取不到时跳过凤凰分组，不影响莆田+华视界+静态列表。
 *
 * 路由：
 * - /港澳台/hktw.php?id=xxx → 港澳台 HLS 中继代理（2026-12-05 从 hktw.php 并入，
 *     原 InfinityFree 站被 JS 验证挡住，18 台播不了；频道表见 HKTW_CHANNELS）
 *   分片走 /港澳台/hktw.ts?ts=xxx（v7.1：路径必须以 .ts 结尾，见 handleHktw 注释；
 *     v7.3：该地址只返回 302 跳到上游直连，不再中转分片字节）
 * - /live.txt  或  /  → 合并播放列表（TXT 格式）：
 *     💝🇨🇳 iptv莆田台（莆田 3 台实时签名 + 福建 PHP 能播的台，
 *       每次请求实时检测分片）+ 💝🇨🇳 iptv央视-咪咕（CCTV1–17，
 *       每次请求跟 aptv 中继拿新鲜咪咕签名）+ 央视卫视-华视界
 *     （51 台，解析地址直链）+ 凤凰台（实时签名，3 台）
 *     + 静态 live.txt（余下部分：网络频道 + 福建移动频道余下 +
 *       历年春晚）+ 💝🇨🇳 iptv福建移动备用（OTT 9 台，放最后面）
 * - /merged.txt → GitHub Actions 合并好的 merged.txt 原样中转（v7.4 新增）：
 *     手机直连 raw.githubusercontent.com 超时、jsDelivr 也拉不出，
 *     改走本 Worker：手机只连 putian.750319.xyz，Worker 在 Cloudflare
 *     侧取 GitHub（主 raw，备 jsDelivr），每次请求实时取，不缓存。
 *     香色里的 IPTV 源改指 https://putian.750319.xyz/merged.txt。
 *
 * 电视订阅地址（部署后）：
 *   https://putian.750319.xyz/live.txt
 *
 * 关键：
 * - 莆田接口必须用 UA='node'（浏览器 UA 会被网宿人机验证 403/302 拦截）。
 * - 华视界 51 台地址是 2026-12-01 从 huashijie.tv API 拉的，
 *   嵌在代码里（HSJ_CHANNELS）。地址稳定（10 分钟两次抓取全没变），
 *   但长期可能变；变了就重跑 huashijie.py --dump 更新。
 * - 凤凰签名地址几小时过期，Worker 每次请求都实时取新的，
 *   所以播放列表里的凤凰地址永远是新鲜的，不用手动刷新。
 *
 * 注意：咪咕已从本 Worker 彻底移除（2026-12-01 之前）。
 *   咪咕 4 路电影台（CHC×3 + 经典香港电影）请在电视上装咪视界
 *   （咪咕官方大屏应用，应用商店搜 MSJ 或 U 盘装 APK），或手机 App 投屏。
 */

// ===== 可改的配置 =====
// 静态列表：daily-nodes 里的精简版 live.txt（莆田台 + 福建移动频道 + 历年春晚）
const LIVE_TXT_URL = 'https://raw.githubusercontent.com/88168/daily-nodes/main/live.txt';
// 静态列表的备用地址：IPTV 仓库的完整版 live.txt（500 行），上面那个取不到时用
const LIVE_TXT_FALLBACK = 'https://raw.githubusercontent.com/88168/IPTV/main/live.txt';
// 合并后的静态列表 merged.txt（GitHub Actions 每 30 分钟刷新）：
// 香色直接拉 raw.githubusercontent.com 在国内打不开（2026-12-05 实测 30 秒超时），
// jsDelivr 也拉不出来（同日用户实测），改走本 Worker 中转：
// 手机只连 putian.750319.xyz（一直能通），Worker 在 Cloudflare 侧取 GitHub。
const MERGED_TXT_URL = 'https://raw.githubusercontent.com/88168/daily-nodes/main/merged.txt';
// merged.txt 的备用地址：jsDelivr（上面那个取不到时用）
const MERGED_TXT_FALLBACK = 'https://cdn.jsdelivr.net/gh/88168/daily-nodes@main/merged.txt';
// 莆田官方频道表接口
const CHANNEL_API = 'https://mapi.ptbtv.com/api/v1/channel.php';

const PUTIAN_CHANNELS = [
  { id: 4, stream: 'pttv1', name: '莆田一套' },
  { id: 5, stream: 'pttv2', name: '莆田二套' },
  { id: 6, stream: 'xytv', name: '仙游电视台' },
];
const URL_RE = /^https:\/\/live\d\.ptbtv\.com\/([a-z0-9]+)\/playlist\.m3u8\?_upt=([0-9a-f]{8})(\d{10})$/i;
const PUTIAN_GROUP = '💝🇨🇳 iptv莆田台';
// 旧莆田条目：名字含这些词，或 URL 含这些特征（第三方中转 / 网页链接，均去掉）
const OLD_NAME_KWS = ['莆田', '仙游电视'];
const OLD_URL_KWS = ['fujianputian', 'ptbtv.com/live/'];
// 旧凤凰条目：静态列表里的旧凤凰地址（过期签名 / fhx.php），去掉后由新鲜凤凰组替代
const OLD_PHOENIX_NAME_KWS = ['凤凰'];
const OLD_PHOENIX_URL_KWS = ['fengshows', 'fhx.php'];

// ===== 央视-咪咕（17 台，2026-12-02 新加；v5 改走 GitHub 中转）=====
// GitHub Actions 每 30 分钟跑 fetch_cctv_migu.py，跟 aptv 中继
// live.php?id=CCTVx（必须带 UA='AptvPlayer-UA'）拿新鲜咪咕签名地址，
// 写进 daily-nodes 仓库的 cctv-migu.txt；Worker 从 GitHub 拉这个文件。
// 中继 id 与台名：CCTV1/2/3/4/5/5p/6/7/8/9/10/11/12/13/14/15/17
// （CCTV5+ 的中继 id 是 CCTV5p；没有 CCTV16，中继里没有这台）。
const CCTV_GROUP = '💝🇨🇳 iptv央视-咪咕';
const CCTV_TXT_URL = 'https://raw.githubusercontent.com/88168/daily-nodes/main/cctv-migu.txt';

// ===== 凤凰卫视（3 台，2026-12-01 验证 API 可用）=====
// 凤凰官方 API：m.fengshows.com/api/v3/hub/live/auth-url
// 返回 JSON data.live_url（dispatch 地址，302 跳转到最终 ilive 地址）。
// 签名地址几小时过期，Worker 每次请求都实时取新的。
const PHOENIX_API = 'https://m.fengshows.com/api/v3/hub/live/auth-url?stream_type=hls&live_qa=HD&live_id=';
const PHOENIX_GROUP = '💝🇨🇳 iptv凤凰台';
const PHOENIX_CHANNELS = [
  { id: '7c96b084-60e1-40a9-89c5-682b994fb680', name: '凤凰资讯' },
  { id: 'f7f48462-9b13-485b-8101-7b54716411ec', name: '凤凰中文' },
  { id: '15e02d92-1698-416c-af2f-3e9a872b4d78', name: '凤凰香港' },
];

// ===== 福建台（fjxl.php 能播的并到莆田台下面；OTT 9 台移到最后面备用）=====
// fjxl.php 的逻辑：live.fjtv.net/m2o/channel/channel_info.php?channel_id=<id>
// 返回 [0]['m3u8']（签名地址，_upt 格式和莆田一样，约几小时过期）。
// fjxl.php 10 个台里：4 个没地址（福建公共/电视剧/经济/文体），
// 另外 6 个有地址，但分片是不是 /forbid/ 版权垫片要看当前节目
// （2026-12-01 白天实测：海峡/旅游/新闻能播；20:25 再测：只有
// 福建新闻能播，海峡/旅游/东南/综合/少儿当时播的节目都没网播权）。
// 所以每次请求都把 10 台全取一遍，逐台看分片：有地址且分片不是
// 全 /forbid/ 的才进莆田台分组（放在莆田 3 台下面，不另设分组）；
// 垫片/没地址的这次不进，节目换了下次请求会自动再进，不用手动改代码。
// 其余 9 台静态福建移动 OTT 地址（ott.fj.chinamobile.com，2024 年
// 签名，绑账号+IP）是内网源，在外面/别的网络用不了，不再放前面，
// 统一移到列表最后面“💝🇨🇳 iptv福建移动备用”分组当备用。
// 注意：InfinityFree 的 PHP 地址本身不能放进电视播放列表，
// APTV 过不了 InfinityFree 的 JS 验证，所以 Worker 直接调官方 API。
// ptxl.php 的莆田台已在“莆田台”分组；CCTV1/13 已在华视界。
// qztv.php（泉州 2 台）的 m3u8 是 UA 黑名单 403，要走 .ts 中转代理，
// 这次没做（见 README）；ndxl.php（宁德）的 mapi.nddst.com 已死，
// 加不了；kxm.php（厦门）走第三方 nettvpro.xyz，厦门卫视已在移动备用组。
const FUJIAN_OTT_BACKUP_GROUP = '💝🇨🇳 iptv福建移动备用';
const FJTV_API = 'https://live.fjtv.net/m2o/channel/channel_info.php?channel_id=';
const FJTV_CHANNELS = [
  { id: '665248966136664064', name: '东南卫视' },
  { id: '665248523855695872', name: '海峡卫视' },
  { id: '665248990102917120', name: '福建综合' },
  { id: '665248940467523584', name: '福建公共' },
  { id: '665248914378952704', name: '福建新闻' },
  { id: '665248891478052864', name: '福建电视剧' },
  { id: '665248752898248704', name: '福建旅游' },
  { id: '665248614498799616', name: '福建经济' },
  { id: '665248584991870976', name: '福建文体' },
  { id: '665248553475870720', name: '福建少儿' },
];
const FUJIAN_NAME_KWS = ['福建', '东南卫视', '海峡卫视', '厦门卫视'];


// ===== 华视界 中国组（51 台，2026-12-01 从 huashijie.tv API 拉取）=====
// 地址是 live_resolve.php 解析地址（不是最终流）：每次播放自动解析出
// 全新的 CDN 签名流。解析地址本身稳定；若某台播不了，可能是
// 华视界换了地址，重跑 huashijie.py --dump 重新生成本表。
const HSJ_GROUP = '💝🇨🇳 iptv央视卫视-华视界';
const HSJ_CHANNELS = [
  ["CCTV1", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVgtaU10Yy13VjJWT1pud0Q3X3RWNEEmdWM9MQ'],
  ["CCTV2", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXNrTkhobmpETTB6djZhb0xHTUUyY0EmdWM9MQ'],
  ["CCTV3", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVVXTWw2X19SVG93YzVqZmFHQjFKSUEmdWM9MQ'],
  ["CCTV4", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPURIQ0RjdG1QRnhOTGMwREE1NUNLMmcmdWM9MQ'],
  ["CCTV5", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXVjNkZTS1pDZGxHTkRNY3pTdmV0NmcmdWM9MQ'],
  ["CCTV5+", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVRsbnhLSU9iRWlESVRYQzBxdGNqdlEmdWM9MQ'],
  ["CCTV6", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPW9JX2xoa2ZraW5WUS1OTGpzOVQxcncmdWM9MQ'],
  ["CCTV7", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWhuUlRfQUFhNWlLcldqQW1qWEI0MUEmdWM9MQ'],
  ["CCTV8", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXg3OXdQNkd4YTFQUHVnLUdZaGxmaEEmdWM9MQ'],
  ["CCTV9", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWc1VjBzMTB0b0d1RjFXQ1l4eDJzOXcmdWM9MQ'],
  ["CCTV10", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUxkNWs1dGV1TDVUQ1E5WVp4OF8yU2cmdWM9MQ'],
  ["CCTV11", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWhkVFd0Z1NObUZDMXNZeS0xX2JuN0EmdWM9MQ'],
  ["CCTV12", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVRGZ1BScVM3Q2Y5czh1VjVfbmVWeXcmdWM9MQ'],
  ["CCTV13", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUlrdks3M2d4RW5XNEM3ZmdSd3lmYUEmdWM9MQ'],
  ["CCTV14", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUFRbGQyVUNtWl9wM2RNNHkzNXpYNkEmdWM9MQ'],
  ["CCTV15", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUdENHZoWmpqQTZZcFRLeHJ2Q3h5ZUEmdWM9MQ'],
  ["CCTV16", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXVyZkpKQVhhX2k2RXRxSWZuNEZRTWcmdWM9MQ'],
  ["CCTV17", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTZGUDd6M2hQX3BFSnFnNmpfd3I2ZXcmdWM9MQ'],
  ["北京卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWhhMEdLQlNJT2pBSlRnZkppYkdkbmcmdWM9MQ'],
  ["东方卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXNyN1dXRHc0SEtLOWM5ZVhJcjBYamcmdWM9MQ'],
  ["江苏卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXJjQ1laVnVaZ1N0ZkRFQnpuSUNxYmcmdWM9MQ'],
  ["浙江卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVlEN0x4eG43MXZobnpfdHFlTHE4R2cmdWM9MQ'],
  ["广东卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTVJcDF5a2dOLUVCanA4dVdTNm5YMFEmdWM9MQ'],
  ["湖南卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPW5DNDZkdzdfWGd1UW1GcnBvRTVrbXcmdWM9MQ'],
  ["天津卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWVIZnNIdFgtNjdnamlETWVUb28tUFEmdWM9MQ'],
  ["重庆卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTNvdkxyRDZxbTJKX01KemFWMlctaHcmdWM9MQ'],
  ["黑龙江卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWhRWlRHeHRwbWdzVGFYeW9XbWFzVEEmdWM9MQ'],
  ["吉林卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXVYcnB1cHZJbEdiQ0tuNlh6eXZBWmcmdWM9MQ'],
  ["辽宁卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVozbTh4TzhSZk5HUzRZb1pzR01qblEmdWM9MQ'],
  ["内蒙古卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVFTWWZVcmJDekJxTUxDXzhmenJDVlEmdWM9MQ'],
  ["宁夏卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUZ6MWhxMjAwOWFSQUVuR3VWalluNmcmdWM9MQ'],
  ["甘肃卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUlzbG9lMEcwMi1YMFo0eHQ0OW5KbUEmdWM9MQ'],
  ["青海卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWR4cUc4Q1lyOExzS3Z2Yl9mNE42eWcmdWM9MQ'],
  ["陕西卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPW51ODRPbHZGREZtblJyenBRcUNEeHcmdWM9MQ'],
  ["河北卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWFVY184amYxeXNvSUxPb0xHekhLYkEmdWM9MQ'],
  ["山西卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXhORExvckQ1dnZ1SnFfVWZHRmI5bWcmdWM9MQ'],
  ["山东卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPW94QVVhT0tXQk16RHdwWmpJLVVkMGcmdWM9MQ'],
  ["安徽卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVdjT3lrbTkzcl9UV0RYclJYWmNKb0EmdWM9MQ'],
  ["河南卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPU1VS2dNeE0wSmhFVkIxRTBORWtQRFEmdWM9MQ'],
  ["湖北卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXdrcW1kc3ZmaTNCVEVldEJNMHVqZHcmdWM9MQ'],
  ["江西卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVV6R3JieDZoUnQ3OVRlTTNlcDZJM0EmdWM9MQ'],
  ["东南卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUpvV3NURjV1UDV2ZGNwZzRYRkJOeVEmdWM9MQ'],
  ["深圳卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVhuWnl6elZSaEktdlp3VWU5YzRHdWcmdWM9MQ'],
  ["广西卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTdGTU5Lb3Z6QTcwMi1QN3dyVVJVNVEmdWM9MQ'],
  ["云南卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTlXU0tlWkdLR1Z0UHhDdW5KMGxHdlEmdWM9MQ'],
  ["贵州卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPWJ2TDZFeWlOWkR2X2VmUW1SRTA3b3cmdWM9MQ'],
  ["四川卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPXRLNmNNWkNkUzlvd0YzNEtyVG11WHcmdWM9MQ'],
  ["新疆卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTNsVXlSaXVqNnBWc085Z0cyZ3poNUEmdWM9MQ'],
  ["兵团卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPVlyYXNYd2xqZ1F2emxHYmZoYVhObEEmdWM9MQ'],
  ["西藏卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPTVERHRCRmxoUTZzYUduZHBpWVFFV0EmdWM9MQ'],
  ["海南卫视", 'https://huashijie.tv/live_resolve.php?src=aHR0cDovLzE5NC4xNDcuMTAwLjE1Mi9qc3kvcDIucGhwP2lkPUV5Q3hJUEF0TjZxZVFyeG5lRHJKY0EmdWM9MQ'],
];

function pickUrl(row, stream) {
  const candidates = [];
  if (typeof row.m3u8 === 'string') candidates.push(row.m3u8);
  if (Array.isArray(row.channel_stream)) {
    for (const s of row.channel_stream) {
      if (s && typeof s.m3u8 === 'string') candidates.push(s.m3u8);
      if (s && typeof s.url === 'string') candidates.push(s.url);
    }
  }
  for (const raw of candidates) {
    const m = URL_RE.exec((raw || '').trim());
    if (m && m[1] === stream) return raw.trim();
  }
  return null;
}

function isOldPutian(line) {
  const s = line.trim();
  if (!s || s.startsWith('#')) return false;
  if (!s.includes(',')) return false;
  const idx = s.indexOf(',');
  const name = s.slice(0, idx).trim();
  const url = s.slice(idx + 1).trim();
  if (OLD_NAME_KWS.some(kw => name.includes(kw))) return true;
  if (OLD_URL_KWS.some(kw => url.includes(kw))) return true;
  return false;
}

function isOldPhoenix(line) {
  const s = line.trim();
  if (!s || s.startsWith('#')) return false;
  if (!s.includes(',')) return false;
  const idx = s.indexOf(',');
  const name = s.slice(0, idx).trim();
  const url = s.slice(idx + 1).trim();
  if (OLD_PHOENIX_NAME_KWS.some(kw => name.includes(kw))) return true;
  if (OLD_PHOENIX_URL_KWS.some(kw => url.includes(kw))) return true;
  return false;
}

function isFujianChannel(line) {
  const s = line.trim();
  if (!s || s.startsWith('#')) return false;
  if (!s.includes(',')) return false;
  if (s.includes(',#genre#')) return false; // 分组头不是频道
  const idx = s.indexOf(',');
  const name = s.slice(0, idx).trim();
  return FUJIAN_NAME_KWS.some(kw => name.includes(kw));
}

async function fetchCCTV() {
  // 从 GitHub 拉 cctv-migu.txt（每行：频道名,签名地址），拉不到就跳过央视分组。
  try {
    const resp = await fetch(CCTV_TXT_URL, {
      headers: { 'User-Agent': 'Mozilla/5.0' },
      signal: AbortSignal.timeout(10000),
    });
    if (!resp.ok) throw new Error('HTTP ' + resp.status);
    const text = await resp.text();
    const out = [];
    for (const line of text.split('\n')) {
      const s = line.trim();
      if (!s || s.startsWith('#')) continue;
      const idx = s.indexOf(',');
      if (idx <= 0) continue;
      const name = s.slice(0, idx).trim();
      const url = s.slice(idx + 1).trim();
      if (name && url.startsWith('http')) out.push([name, url]);
    }
    return out;
  } catch (e) {
    console.log('CCTV fetch failed: ' + (e && e.message ? e.message : e));
    return [];
  }
}

async function fetchPhoenix() {
  // 3 台并行取，单台失败不影响其他台
  const results = await Promise.all(PHOENIX_CHANNELS.map(async (ch) => {
    try {
      const resp = await fetch(PHOENIX_API + ch.id, {
        headers: { 'User-Agent': 'Mozilla/5.0' },
        signal: AbortSignal.timeout(10000),
      });
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      const j = await resp.json();
      const live = j && j.data && j.data.live_url;
      if (!live) throw new Error('no live_url');
      // 跟一次 302，拿最终 ilive 地址；失败就用 dispatch 地址
      let final = live;
      try {
        const r2 = await fetch(live, {
          redirect: 'manual',
          signal: AbortSignal.timeout(10000),
        });
        const loc = r2.headers.get('Location');
        if (loc) final = loc;
      } catch (e) { /* 用 dispatch 地址 */ }
      return [ch.name, final];
    } catch (e) {
      console.log('Phoenix ' + ch.name + ' failed: ' + (e && e.message ? e.message : e));
      return null;
    }
  }));
  return results.filter(Boolean);
}

async function fetchFujianLive() {
  // fjxl.php 的 10 台并行取：有地址 + 分片不是全 /forbid/ 的才算能播。
  // fjtv.net 的主清单本身就是分片清单（.ts 直列），没有多码率变体；
  // 万一某天变成变体清单（.m3u8 行），就跟进去再看一层分片。
  const results = await Promise.all(FJTV_CHANNELS.map(async (ch) => {
    try {
      const resp = await fetch(FJTV_API + ch.id, {
        headers: { 'User-Agent': 'Mozilla/5.0' },
        signal: AbortSignal.timeout(10000),
      });
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      const j = await resp.json();
      const m3u8 = Array.isArray(j) && j[0] && j[0].m3u8;
      if (!m3u8) {
        console.log('Fujian ' + ch.name + ': no m3u8');
        return null;
      }
      const playable = await isFujianPlayable(m3u8);
      if (!playable) {
        console.log('Fujian ' + ch.name + ': forbid/empty, skip');
        return null;
      }
      return [ch.name, m3u8];
    } catch (e) {
      console.log('Fujian ' + ch.name + ' failed: ' + (e && e.message ? e.message : e));
      return null;
    }
  }));
  return results.filter(Boolean);
}

async function isFujianPlayable(m3u8) {
  // 取主清单，看 .ts 分片：一条都没有算不可播；全是 /forbid/ 算垫片；
  // 只要有一条真实分片就算能播。
  const resp = await fetch(m3u8, {
    headers: { 'User-Agent': 'Mozilla/5.0' },
    signal: AbortSignal.timeout(10000),
  });
  if (!resp.ok) return false;
  const text = await resp.text();
  const lines = text.split('\n').map(s => s.trim()).filter(Boolean);
  const tsLines = lines.filter(l => l.includes('.ts'));
  if (tsLines.length > 0) {
    return tsLines.some(l => !l.includes('/forbid/'));
  }
  // 变体清单：跟第一条 .m3u8 再看一层
  const variant = lines.find(l => l.includes('.m3u8') && !l.startsWith('#'));
  if (!variant) return false;
  const vUrl = variant.startsWith('http') ? variant : new URL(variant, m3u8).href;
  const r2 = await fetch(vUrl, {
    headers: { 'User-Agent': 'Mozilla/5.0' },
    signal: AbortSignal.timeout(10000),
  });
  if (!r2.ok) return false;
  const t2 = await r2.text();
  const segs = t2.split('\n').map(s => s.trim()).filter(s => s.includes('.ts'));
  return segs.length > 0 && segs.some(l => !l.includes('/forbid/'));
}

async function fetchText(url, headers, timeoutMs) {
  const resp = await fetch(url, {
    headers: headers || {},
    signal: AbortSignal.timeout(timeoutMs || 15000),
  });
  if (!resp.ok) throw new Error('HTTP ' + resp.status + ' ' + url);
  return await resp.text();
}

// 数字字符串 +1（mediaID = channelID + 1，避免大数精度问题）

// ===== /live.txt（电视订阅地址）：莆田 + 华视界 + 凤凰 + 静态列表 =====
async function buildMerged(request) {
  const origin = new URL(request.url).origin;

  // 1. 莆田最新签名地址
  let payload;
  try {
    const resp = await fetch(CHANNEL_API, {
      headers: { 'User-Agent': 'node', 'Accept': 'application/json, text/plain, */*' },
      signal: AbortSignal.timeout(15000),
    });
    if (!resp.ok) throw new Error('上游 HTTP ' + resp.status);
    payload = await resp.json();
  } catch (e) {
    return new Response('取莆田台频道表失败: ' + (e && e.message ? e.message : e) + '\n', { status: 502 });
  }
  if (!Array.isArray(payload)) {
    return new Response('频道表结构不符合预期\n', { status: 502 });
  }
  const putian = [];
  for (const ch of PUTIAN_CHANNELS) {
    const row = payload.find(item => item && item.id === ch.id);
    if (!row) continue;
    const u = pickUrl(row, ch.stream);
    if (!u) continue;
    putian.push([ch.name, u]);
  }
  if (putian.length === 0) {
    return new Response('频道表里没有可用的莆田电视直播地址\n', { status: 502 });
  }

  // 2. 央视-咪咕新鲜签名（失败就跳过那台）、凤凰最新签名地址
  // （失败就跳过）与福建实时台、静态列表并行取
  const cctvPromise = fetchCCTV();
  const phoenixPromise = fetchPhoenix();
  const fujianLivePromise = fetchFujianLive();
  let staticText;
  try {
    staticText = await fetchText(LIVE_TXT_URL, { 'User-Agent': 'Mozilla/5.0' }, 15000);
  } catch (e) {
    try {
      staticText = await fetchText(LIVE_TXT_FALLBACK, { 'User-Agent': 'Mozilla/5.0' }, 15000);
    } catch (e2) {
      return new Response('取静态列表失败: ' + (e2 && e2.message ? e2.message : e2) + '\n', { status: 502 });
    }
  }
  const cctv = await cctvPromise;
  const phoenix = await phoenixPromise;
  const fujianLive = await fujianLivePromise;
  const kept = [];
  for (const line of staticText.split('\n')) {
    if (isOldPutian(line) || isOldPhoenix(line)) continue;
    kept.push(line.replace(/\r$/, ''));
  }
  while (kept.length && !kept[kept.length - 1].trim()) kept.pop();
  // 福建本地台：静态列表里的福建台全抽出来（OTT 内网源 + 第三方 IP 的
  // 东南卫视）；其中 PHP 能播的（已在 fujianLive 里）不重复进备用组；
  // 同名去重只留最后一条（福建移动频道在后，是官方源；网络频道里
  // 第三方 IP 的东南卫视会被去掉）。
  const playableNames = new Set(fujianLive.map(([n]) => n));
  const fujianRaw = [];
  const rest = [];
  for (const line of kept) {
    if (isFujianChannel(line)) {
      const nm = line.split(',')[0].trim();
      if (!playableNames.has(nm)) fujianRaw.push(line);
    } else {
      rest.push(line);
    }
  }
  const seenFj = new Set();
  const fujianOttBackup = [];
  for (let i = fujianRaw.length - 1; i >= 0; i--) {
    const nm = fujianRaw[i].split(',')[0].trim();
    if (!seenFj.has(nm)) {
      seenFj.add(nm);
      fujianOttBackup.unshift(fujianRaw[i]);
    }
  }
  // 福建能播的（fjxl.php 实时检测）放在莆田台下面，不另设分组；
  // OTT 9 台（内网源）移到列表最后面当备用。
  const fujian = fujianLive.map(([n, u]) => n + ',' + u);

  // 3. 拼接：莆田台（含福建能播台） → 央视-咪咕 → 华视界 → 凤凰台 → 静态列表（余下部分）→ 移动 OTT 备用（最后面）
  const lines = [PUTIAN_GROUP + ',#genre#', ''];
  for (const [name, u] of putian) lines.push(name + ',' + u);
  // 福建能播的（fjxl.php 每次请求实时检测）放在莆田台下面，不另设分组
  for (const l of fujian) lines.push(l);
  lines.push('');
  if (cctv.length > 0) {
    lines.push(CCTV_GROUP + ',#genre#', '');
    for (const [name, u] of cctv) lines.push(name + ',' + u);
    lines.push('');
  }
  lines.push(HSJ_GROUP + ',#genre#', '');
  for (const [name, u] of HSJ_CHANNELS) {
    lines.push(name + ',' + u);
  }
  lines.push('');
  if (phoenix.length > 0) {
    lines.push(PHOENIX_GROUP + ',#genre#', '');
    for (const [name, u] of phoenix) lines.push(name + ',' + u);
    lines.push('');
  }
  lines.push(...rest);
  if (fujianOttBackup.length > 0) {
    lines.push('', FUJIAN_OTT_BACKUP_GROUP + ',#genre#', '');
    for (const l of fujianOttBackup) lines.push(l);
    lines.push('');
  }
  const out = lines.join('\n') + '\n';

  return new Response(out, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
      'Access-Control-Allow-Origin': '*',
    },
  });
}



// ===== /merged.txt：把 GitHub 上 Actions 合并好的 merged.txt 原样转出来 =====
// 2026-12-05 新增（v7.4）：香色里的 IPTV 源改指这里。
// 为什么：手机直连 raw.githubusercontent.com 超时、jsDelivr 也拉不出，
// 但手机连 putian.750319.xyz 一直正常；Worker 在 Cloudflare 侧取 GitHub 很快。
// 每次请求都实时取，不缓存，拿到的永远是最新一次合并的结果。
// 主地址取不到（或 10 秒超时）自动换 jsDelivr，两个都失败才报 502。
async function handleMergedTxt() {
  const urls = [MERGED_TXT_URL, MERGED_TXT_FALLBACK];
  let lastErr = null;
  for (const u of urls) {
    try {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), 10000);
      let resp;
      try {
        resp = await fetch(u, { headers: { 'User-Agent': 'Mozilla/5.0' }, signal: ctrl.signal });
      } finally {
        clearTimeout(t);
      }
      if (!resp.ok) { lastErr = new Error(u + ' HTTP ' + resp.status); continue; }
      const text = await resp.text();
      if (!text.includes(',#genre#')) { lastErr = new Error(u + ' 内容不是频道列表'); continue; }
      return new Response(text, {
        headers: {
          'Content-Type': 'text/plain; charset=utf-8',
          'Cache-Control': 'no-cache, no-store, must-revalidate',
          'Access-Control-Allow-Origin': '*',
        },
      });
    } catch (e) {
      lastErr = e;
    }
  }
  return new Response('取 merged.txt 失败: ' + (lastErr && lastErr.message ? lastErr.message : lastErr) + '\n', { status: 502 });
}



// ===== 港澳台 hktw 代理（2026-12-05 从 hktw.php 移植并入；v7 新增）=====
// 原来跑在 InfinityFree（chen168.free.nf/港澳台/hktw.php），
// InfinityFree 现在给每个请求先返回 AES JS 验证页，播放器不会跑 JS，
// 18 台港澳台全播不了。并进本 Worker 后验证消失，地址改成
// https://putian.750319.xyz/港澳台/hktw.php?id=xxx。
// 频道表 65 个 id + 凤凰 3 个 id 与 hktw.php 一字不改，逻辑一致：
// ?id= 取播放列表（master 跟第一条变体，分片重写为 ?ts=）、
// ?ts= 转发分片、凤凰走官方 API 后 302、.ts 直播流 302 直连。
// 用法：
//   播放列表: /港澳台/hktw.php?id=rthk31
//   分片代理: /港澳台/hktw.php?ts=<urlencoded ts地址>（内部用，播放器自动调）
const HKTW_UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0';
// PHP 原版超时 20 秒；qd.je / 4gtv 中继海外回源有时要 20 秒以上，放宽到 30 秒。
const HKTW_TIMEOUT_MS = 30000;

const HKTW_CHANNELS = {
  // --- 香港 ---
  rthk31: 'https://cdn.qd.je/163189/rthk31',        // 港台电视31
  rthk32: 'https://cdn.qd.je/163189/rthk32',        // 港台电视32
  hoy:    'https://cdn.qd.je/163189/hoy',           // HOY TV
  hoy78:  'https://cdn.qd.je/163189/hoy78',         // HOY资讯台
  now:    'https://cdn.qd.je/163189/now',           // NOW新闻台
  wxxw:   'https://cdn6.cc.cd/163189/wxxw',         // TVB无线新闻
  ylxw:   'https://cdn6.cc.cd/163189/ylxw',         // TVB娱乐新闻
  tvb1:   'https://cdn6.cc.cd/163189/tvb1',         // TVB1
  wxxwt:  'https://cdn6.cc.cd/163189/wxxwt',        // 无线新闻台
  tvbp:   'https://cdn3.indevs.in/stream/tvb/tvbp/',// TVBPlus
  tvbxh:  'https://cdn6.cc.cd/163189/tvbxh',        // TVB星河
  yzwx:   'https://cdn6.cc.cd/163189/yzwx',         // TVB亚洲武侠
  // --- 台湾 (直连 .ts, 302 跳转, 不走 m3u8 逻辑) ---
  pts:    'http://211.72.174.95:8116/0.ts',         // 公视
  ftv:    'http://211.72.174.95:8115/0.ts',         // 民视
  ttv:    'http://211.72.174.95:8112/0.ts',         // 台视
  // --- 台湾 (直接 m3u8) ---
  ttvnews: 'https://live.wcetv.com/hls/master-ttvnews.m3u8',              // 台视新闻
  hakka:  'https://h5cul1yar48um3t.wcetv.com/hls/hakkatv.m3u8',           // 客家电视
  bltv:   'https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/playlist.m3u8', // 美好生活电视
  goodtv:  'https://live.streamingfast.net/osmflivech1.m3u8',             // 好消息1台
  goodtv2: 'https://live.streamingfast.net/osmflivech2.m3u8',             // 好消息2台
  // --- 台湾 四季线上 4GTV 中继 (4gtv.cnlive.club) ---
  // 新闻 12
  gtv_zsnews:   'http://4gtv.cnlive.club/channel/7e6461d6/index.m3u8', // 中視新聞
  gtv_ztnews:   'http://4gtv.cnlive.club/channel/3824d067/index.m3u8', // 中天新聞
  gtv_mnews:    'http://4gtv.cnlive.club/channel/351c8485/index.m3u8', // 鏡新聞
  gtv_ebc:      'http://4gtv.cnlive.club/channel/n5ca63a3a/index.m3u8', // 東森新聞
  gtv_ctsnews:  'http://4gtv.cnlive.club/channel/n692bc32c/index.m3u8', // 華視新聞
  gtv_ftvnews:  'http://4gtv.cnlive.club/channel/nca14742/index.m3u8', // 民視新聞台
  gtv_setnews:  'http://4gtv.cnlive.club/channel/4fa717ad/index.m3u8', // 三立新聞iNEWS
  gtv_tvbsnews: 'http://4gtv.cnlive.club/channel/n1ea96b20/index.m3u8', // TVBS新聞
  gtv_ebcfin:   'http://4gtv.cnlive.club/channel/57ce2e74/index.m3u8', // 東森財經新聞台
  gtv_global:   'http://4gtv.cnlive.club/channel/n4da4274/index.m3u8', // 寰宇新聞台
  gtv_globaltw: 'http://4gtv.cnlive.club/channel/n37458587/index.m3u8', // 寰宇新聞台灣台
  gtv_tvbsmain: 'http://4gtv.cnlive.club/channel/58f128b2/index.m3u8', // TVBS
  // 综合/娱乐 13
  gtv_ftv1:     'http://4gtv.cnlive.club/channel/nc56ba28/index.m3u8', // 民視第一台
  gtv_ftvtw:    'http://4gtv.cnlive.club/channel/nce5d867/index.m3u8', // 民視台灣台
  gtv_ftv:      'http://4gtv.cnlive.club/channel/n7222a63c/index.m3u8', // 民視
  gtv_cts:      'http://4gtv.cnlive.club/channel/n721fc25a/index.m3u8', // 華視
  gtv_set:      'http://4gtv.cnlive.club/channel/45c7d3e3/index.m3u8', // 三立綜合台
  gtv_tvbs:     'http://4gtv.cnlive.club/channel/49d50255/index.m3u8', // TVBS精采台
  gtv_jt:       'http://4gtv.cnlive.club/channel/3f6ecb92/index.m3u8', // 靖天綜合台
  gtv_jtjp:     'http://4gtv.cnlive.club/channel/3f1816f7/index.m3u8', // 靖天日本台
  gtv_ftvshow:  'http://4gtv.cnlive.club/channel/nc46cff5/index.m3u8', // 民視綜藝台
  gtv_jtyl:     'http://4gtv.cnlive.club/channel/3f7d0a6e/index.m3u8', // 靖天育樂台
  gtv_jtintl:   'http://4gtv.cnlive.club/channel/n481b36ac/index.m3u8', // 靖天國際台
  gtv_jthappy:  'http://4gtv.cnlive.club/channel/n122ce57e/index.m3u8', // 靖天歡樂台
  gtv_jtinfo:   'http://4gtv.cnlive.club/channel/3fae463b/index.m3u8', // 靖天資訊台
  // 戏剧/电影 7
  gtv_ptsdrama: 'http://4gtv.cnlive.club/channel/7fdd881e/index.m3u8', // 公視戲劇
  gtv_jtdrama:  'http://4gtv.cnlive.club/channel/3f07b409/index.m3u8', // 靖天戲劇台
  gtv_jydrama:  'http://4gtv.cnlive.club/channel/48117ce7/index.m3u8', // 靖洋戲劇台
  gtv_jtmovie:  'http://4gtv.cnlive.club/channel/n610faa83/index.m3u8', // 靖天映畫
  gtv_jtfilm:   'http://4gtv.cnlive.club/channel/3fcf6ae8/index.m3u8', // 靖天電影台
  gtv_amc:      'http://4gtv.cnlive.club/channel/n4f2af9e/index.m3u8', // amc電影台
  gtv_classic:  'http://4gtv.cnlive.club/channel/n2eb7240a/index.m3u8', // 經典電影台
  // 少儿/其他 4
  gtv_abc:      'http://4gtv.cnlive.club/channel/2a571abf/index.m3u8', // ABC互動英語
  gtv_nick:     'http://4gtv.cnlive.club/channel/51bbda39/index.m3u8', // Nickelodeon
  gtv_jtkid:    'http://4gtv.cnlive.club/channel/3ed78a45/index.m3u8', // 靖天卡通台
  gtv_bingo:    'http://4gtv.cnlive.club/channel/n15c65427/index.m3u8', // Nice Bingo
  // TVBS欢乐台
  gtv_tvbshappy: 'http://4gtv.cnlive.club/channel/498f035d/index.m3u8', // TVBS歡樂台
  // --- 电影/戏剧 龙华+天映 (cdn.qd.je 中继) ---
  lhdy: 'https://cdn.qd.je/163189/lhdy', // 龙华电影
  lhjd: 'https://cdn.qd.je/163189/lhjd', // 龙华经典
  lhyp: 'https://cdn.qd.je/163189/lhyp', // 龙华洋片
  lhxj: 'https://cdn.qd.je/163189/lhxj', // 龙华戏剧
  lhrh: 'https://cdn.qd.je/163189/lhrh', // 龙华日韩
  lhox: 'https://cdn.qd.je/163189/lhox', // 龙华偶像
  lhkt: 'https://cdn.qd.je/163189/lhkt', // 龙华卡通
  typd: 'https://cdn.qd.je/163189/typd', // 天映频道
};

const HKTW_PHOENIX = {
  fhzx: '7c96b084-60e1-40a9-89c5-682b994fb680', // 凤凰资讯
  fhzw: 'f7f48462-9b13-485b-8101-7b54716411ec', // 凤凰中文
  fhhk: '15e02d92-1698-416c-af2f-3e9a872b4d78', // 凤凰香港
};

async function hktwFetch(url) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), HKTW_TIMEOUT_MS);
  try {
    return await fetch(url, {
      headers: { 'User-Agent': HKTW_UA },
      signal: ctrl.signal,
      redirect: 'follow',
    });
  } finally {
    clearTimeout(timer);
  }
}

function hktwAbsUrl(base, rel) {
  try {
    return new URL(rel, base).href;
  } catch {
    return rel;
  }
}

async function handleHktw(request) {
  const url = new URL(request.url);
  // 播放列表里分片地址的前缀：与请求路径保持一致
  // （例如 https://putian.750319.xyz/港澳台/hktw.php?id=rthk31）。
  // pathname 里的中文会被百分号编码，解码回中文再拼，和原来 PHP 的
  // $_SERVER['PHP_SELF'] 行为一致，播放器也认。
  let reqPath = url.pathname;
  try { reqPath = decodeURIComponent(reqPath); } catch {}
  const selfBase = url.origin + reqPath;
  // 分片地址的路径必须以 .ts 结尾：ffmpeg / IJKPlayer 等播放器按 URL
  // 后缀判断分片类型，hktw.php?ts=... 会被直接拒掉
  // （"not in allowed_segment_extensions"，2026-12-05 ffmpeg 实测）。
  // 播放列表请求仍走 hktw.php?id=，分片走 hktw.ts?ts=，都进 handleHktw。
  // v7.3：hktw.ts?ts= 只返回 302 跳到上游直连地址，不再中转分片字节
  // （中转时国内到 Cloudflare 太慢，PotPlayer 卡在缓冲 33%）。
  const segBase = selfBase.replace(/\.php$/, '.ts');

  // ---------- .ts 分片：302 跳到上游直连地址 ----------
  // （?u= 是 ?ts= 的别名，同一个意思）
  // 不再取回分片再转发：302 响应只有几百字节，播放器跟跳转后直连上游
  // CDN 下分片，快得多；Worker 也不用等上游、不用缓存整段。
  const ts = url.searchParams.get('ts') || url.searchParams.get('u');
  if (ts !== null) {
    if (!/^https?:\/\//i.test(ts)) return new Response('bad ts', { status: 400 });
    return Response.redirect(ts, 302);
  }

  // ---------- 播放列表：?id=xxx ----------
  const id = url.searchParams.get('id') || 'rthk31';

  // 凤凰卫视：先走 API，取 live_url，跟一次 302，再 302 给播放器
  if (Object.prototype.hasOwnProperty.call(HKTW_PHOENIX, id)) {
    const api = 'https://m.fengshows.com/api/v3/hub/live/auth-url?stream_type=hls&live_qa=HD&live_id=' + HKTW_PHOENIX[id];
    let j;
    try {
      const r = await hktwFetch(api);
      if (!r.ok) return new Response('phoenix api error', { status: 502 });
      j = await r.json();
    } catch {
      return new Response('phoenix api error', { status: 502 });
    }
    const live = j && j.data && j.data.live_url;
    if (!live) return new Response('no live_url', { status: 502 });
    let final = live;
    try {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), HKTW_TIMEOUT_MS);
      try {
        const r2 = await fetch(live, { headers: { 'User-Agent': HKTW_UA }, redirect: 'manual', signal: ctrl.signal });
        const loc = r2.headers.get('location');
        if (loc) final = hktwAbsUrl(live, loc);
      } finally {
        clearTimeout(timer);
      }
    } catch {
      // 跟跳转失败就用 dispatch 地址，播放器自己会跟
    }
    return Response.redirect(final, 302);
  }

  if (!Object.prototype.hasOwnProperty.call(HKTW_CHANNELS, id)) {
    return new Response('no such channel', { status: 404 });
  }
  let src = HKTW_CHANNELS[id];

  // 台湾三个原始 .ts 流：直接 302 到原始地址，让播放器直连台湾 IP
  if (src.endsWith('.ts')) {
    return Response.redirect(src, 302);
  }

  // 其余是 m3u8：取回，跟 master 选流，重写分片地址
  let m3u8;
  try {
    const r = await hktwFetch(src);
    if (!r.ok) return new Response('upstream error', { status: 502 });
    m3u8 = await r.text();
  } catch {
    return new Response('upstream error', { status: 502 });
  }
  if (!m3u8.includes('#EXTM3U')) return new Response('bad playlist', { status: 502 });

  // master 播放列表：跟第一条变体（通常是最高码率）
  if (m3u8.includes('#EXT-X-STREAM-INF')) {
    const lines = m3u8.split('\n');
    for (let i = 0; i < lines.length; i++) {
      if (lines[i].includes('#EXT-X-STREAM-INF') && lines[i + 1]) {
        const v = hktwAbsUrl(src, lines[i + 1].trim());
        try {
          const r = await hktwFetch(v);
          if (r.ok) {
            const t = await r.text();
            if (t.includes('#EXTM3U')) {
              m3u8 = t;
              src = v;
            }
          }
        } catch {
          // 跟变体失败就用 master 原文继续
        }
        break;
      }
    }
    if (!m3u8.includes('#EXTM3U')) return new Response('bad playlist', { status: 502 });
  }

  // 重写分片地址为本 Worker 代理
  const out = [];
  for (const raw of m3u8.split('\n')) {
    const ln = raw.trim();
    if (ln === '') continue;
    if (ln.startsWith('#')) {
      out.push(ln);
      continue;
    }
    const u = hktwAbsUrl(src, ln);
    out.push(segBase + '?ts=' + encodeURIComponent(u));
  }
  return new Response(out.join('\n') + '\n', {
    headers: {
      'Content-Type': 'application/vnd.apple.mpegurl',
      'Cache-Control': 'no-cache',
      'Access-Control-Allow-Origin': '*',
    },
  });
}

// ===== /clean：91猫咪去广告 m3u8 代理（2026-12-03 新增，2026-12-04 修 KEY 丢失）=====
// 站方 m3u8 流里混了 1920x1080 广告段，正片 1280x700，AVPlayer 扛不住
// 开头分辨率突变而黑屏；IPTV 能播。只保留 variant 自己目录下的正片段，
// 广告在别的目录，一律丢掉，分片补成绝对地址。
// 2026-12-04 修正：正片是 AES-128 加密的（#EXT-X-KEY:METHOD=AES-128），
// 旧版把 KEY 行全丢了还硬写 METHOD=NONE，播放器按明文解密文直接黑屏。
// 现保留遇到的 KEY 行（URI 补成绝对地址），在它生效的第一个正片段前写出。
// 用法：https://putian.750319.xyz/clean?u=<master m3u8 地址 URL 编码后>
async function cleanM3u8(request) {
  const url = new URL(request.url);
  const src = url.searchParams.get('u');
  if (!src || !/^https?:\/\//.test(src)) {
    return new Response('missing ?u=', { status: 400 });
  }
  try {
    const master = await (await fetch(src, { headers: { 'User-Agent': 'Mozilla/5.0' } })).text();
    const m = master.match(/^(?!#)(.+?\.m3u8.*)$/m);
    let variantUrl = src;
    if (m) variantUrl = new URL(m[1].trim(), src).toString();
    const variant = await (await fetch(variantUrl, { headers: { 'User-Agent': 'Mozilla/5.0' } })).text();
    const base = variantUrl.slice(0, variantUrl.lastIndexOf('/') + 1);
    const lines = variant.split(/\r?\n/);
    const out = ['#EXTM3U', '#EXT-X-VERSION:3', '#EXT-X-TARGETDURATION:6',
      '#EXT-X-PLAYLIST-TYPE:VOD', '#EXT-X-MEDIA-SEQUENCE:0'];
    let pendingInf = null;
    let pendingKey = null;
    let lastKey = null;
    for (const raw of lines) {
      const t = raw.trim();
      if (!t) continue;
      if (t.startsWith('#')) {
        if (t.startsWith('#EXTINF')) { pendingInf = raw; continue; }
        if (t.startsWith('#EXT-X-KEY')) {
          // KEY 行保留，URI 补成绝对地址（原 URI 常是相对路径）
          pendingKey = t.replace(/URI="([^"]+)"/, (mm, u) => {
            const absU = u.startsWith('http') ? u : new URL(u, base).toString();
            return 'URI="' + absU + '"';
          });
          continue;
        }
        continue;
      }
      const abs = t.startsWith('http') ? t : new URL(t, base).toString();
      if (abs.startsWith(base)) {
        if (pendingKey && pendingKey !== lastKey) { out.push(pendingKey); lastKey = pendingKey; }
        if (pendingInf) out.push(pendingInf);
        out.push(abs);
      }
      pendingInf = null;
    }
    out.push('#EXT-X-ENDLIST');
    return new Response(out.join('\n'), {
      headers: {
        'Content-Type': 'application/vnd.apple.mpegurl',
        'Access-Control-Allow-Origin': '*',
        'Cache-Control': 'no-store',
      },
    });
  } catch (e) {
    return new Response('proxy error: ' + e.message, { status: 502 });
  }
}

export default {
  async fetch(request) {
    const url = new URL(request.url);
    // 注意：URL pathname 里的中文会被百分号编码（/%E6%B8%AF...），
    // 直接拿 '/港澳台/hktw.php' 比对永远比不上，先解码再比。
    let path = url.pathname;
    try { path = decodeURIComponent(path); } catch {}
    if (url.pathname === '/clean') return cleanM3u8(request);
    if (path === '/港澳台/hktw.php' || path === '/hktw.php' || path === '/港澳台/hktw.ts' || path === '/hktw.ts') return handleHktw(request);
    if (url.pathname === '/merged.txt') return handleMergedTxt();
    if (url.pathname === '/live.txt' || url.pathname === '/') return buildMerged(request);
    return new Response('Not Found\n', { status: 404 });
  },
};

/**
 * ===== 自定义域名（putian.750319.xyz）=====
 * Workers 默认地址是 https://putian.chen168.workers.dev/*，国内访问常被
 * 墙/很慢，改用自己的域名 putian.750319.xyz：
 * 1. Cloudflare 控制台 → Workers & Pages → 找到 Worker（putian）
 *    → Settings → Domains → Add Custom Domain。
 * 2. 输入 putian.750319.xyz，点 Add Domain。
 *    750319.xyz 的 DNS 本来就在 Cloudflare 上，记录会自动加上，不用
 *    手动改 DNS。等几十秒生效。
 * 3. 之后电视订阅地址改为 https://putian.750319.xyz/live.txt。
 *    播放列表里的地址都是固定地址（莆田实时签名、华视界解析地址、
 *    凤凰实时签名、静态列表），不用跟域名走，不用改代码。
 * 注意：workers.dev 那个地址部署后仍可用，但电视请用自定义域名。
 */

/**
 * ===== 部署方法（Cloudflare Workers，免费版就够）=====
 * 如果你已经部署过旧版 Worker，直接替换代码即可：
 * 1. 打开 https://dash.cloudflare.com → Workers & Pages → 找到已部署的
 *    Worker（比如 putian-merged）→ 点进去 → Edit code。
 * 2. 把上面整段代码粘贴进去，覆盖旧代码，点 Deploy。
 * 3. 电视订阅地址（自定义域名）：
 *    https://putian.750319.xyz/live.txt
 *    电视订阅地址不用改，刷新一次就自动带上华视界 51 台和凤凰 3 台。
 *    （根路径 / 也是同一个列表，备用。）
 * 4. 先测华视界和凤凰（重点，决定这两路能不能用）：
 *    https://putian.750319.xyz/live.txt
 *    看央视卫视-华视界分组里是不是 51 台，CCTV1 综合能不能播；
 *    看凤凰台分组里是不是 3 台，凤凰资讯能不能播；
 *    看 💝🇨🇳 iptv莆田台分组里莆田 3 台下面是不是有福建能播的台
 *    （节目换了会自动变，不用手动改），福建新闻一般都在；
 *    看列表最后面有没有 💝🇨🇳 iptv福建移动备用分组（OTT 9 台）。
 *    - 若某台播不了：可能是华视界换了该台地址，重跑
 *      huashijie.py --dump 重新生成频道表，再更新本文件。
 *    - 若全部播不了：可能是华视界服务挂了，先看
 *      https://huashijie.tv 能不能打开。
 *    - 若凤凰 3 台播不了：可能是凤凰 API 换了，先看
 *      https://m.fengshows.com 能不能打开，或等下次请求自动恢复
 *      （凤凰取不到时不影响其他分组，列表照常返回）。
 * 5. 注意事项：
 *    - 莆田台连续看超过约 2 小时 45 分仍需退出重进一次播放器
 *      （莆田签名过期）；华视界的流每次打开重新解析，不受此限。
 *    - 原来的 GitHub Actions 每 30 分钟刷新 merged.txt 可以停掉
 *      （也可以留着当备用）。
 */
