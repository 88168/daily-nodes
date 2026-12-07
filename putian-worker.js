/**
 * 莆田台 IPTV 直播源（Cloudflare Worker）
 * 部署后访问 https://<你的 Worker>.workers.dev/putian.m3u 即返回实时签名的播放列表
 * 每次请求都重新向官方接口取新地址，永不过期；IPTV 里填这一个固定地址就行
 *
 * 关键：请求官方接口时必须用 UA='node'（或不带 UA）；
 * 浏览器 UA 和 curl 默认 UA 会被网宿人机验证 403/302 拦截。
 */
const CHANNEL_API = 'https://mapi.ptbtv.com/api/v1/channel.php';
const CHANNELS = [
  { id: 4, stream: 'pttv1', name: '莆田一套' },
  { id: 5, stream: 'pttv2', name: '莆田二套' },
  { id: 6, stream: 'xytv', name: '仙游电视台' },
];
const URL_RE = /^https:\/\/live\d\.ptbtv\.com\/([a-z0-9]+)\/playlist\.m3u8\?_upt=([0-9a-f]{8})(\d{10})$/i;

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

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.pathname !== '/putian.m3u' && url.pathname !== '/') {
      return new Response('Not Found\n', { status: 404 });
    }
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
    const lines = ['#EXTM3U'];
    for (const ch of CHANNELS) {
      const row = payload.find(item => item && item.id === ch.id);
      if (!row) continue;
      const u = pickUrl(row, ch.stream);
      if (!u) continue;
      lines.push(`#EXTINF:-1 tvg-name="${ch.name}" group-title="莆田台",${ch.name}`);
      lines.push(u);
    }
    if (lines.length === 1) {
      return new Response('频道表里没有可用的电视直播地址\n', { status: 502 });
    }
    return new Response(lines.join('\n') + '\n', {
      headers: {
        'Content-Type': 'application/x-mpegURL; charset=utf-8',
        'Cache-Control': 'no-cache',
        'Access-Control-Allow-Origin': '*',
      },
    });
  },
};
