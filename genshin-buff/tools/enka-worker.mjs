// Cloudflare Workers module. Set gaApi in index.html to https://<worker>/api/uid/ after deployment.
// 2026-12-20 独自ドメイン komaniya.com を追加（GitHub Pages の旧URLも残す）
const origins = ['https://hagasara0122.github.io','https://komaniya.com','https://www.komaniya.com'];
export default {
  async fetch(request, env, ctx) {
    if (new URL(request.url).pathname === '/') return new Response('Genshin Enka API OK');
    const match = /^\/api\/uid\/(\d{9,10})\/$/.exec(new URL(request.url).pathname);
    const origin = request.headers.get('Origin');
    if (request.method !== 'GET' || !origins.includes(origin) || !match)
      return new Response(null, {status:403});
    // キャッシュは共通、CORSヘッダーは返すときに相手のOriginで付け直す
    const withOrigin = res => { const r = new Response(res.body, res); r.headers.set('Access-Control-Allow-Origin', origin); r.headers.set('Vary', 'Origin'); return r; };
    const key = new Request(new URL(match[0], request.url));
    const cache = caches.default;
    const cached = await cache.match(key);
    if (cached) return withOrigin(cached);
    const headers = {'Access-Control-Allow-Origin':origin};
    let stage='fetch';
    try {
      const upstream = await fetch('https://enka.network'+match[0], {
        headers:{Accept:'application/json','User-Agent':'genshin-buff/1.0 (+https://github.com/hagasara0122/Test)'},
        redirect:'follow'
      });
      if (upstream.status===502) return Response.json({stage:'Enka 502'},{status:502,headers});
      if (!upstream.ok) return new Response(null,{status:upstream.status,headers});
      stage='JSON';
      const data = await upstream.json();
      stage='equipment';
      const ttl = Math.max(1, Math.ceil(Number(data.ttl)||60));
      const avatarInfoList = (data.avatarInfoList||[]).map(({avatarId,equipList})=>({
        avatarId,equipList:(equipList||[]).filter(e=>e.reliquary)
      }));
      headers['Cache-Control']='public, max-age='+ttl;
      // shown：プロフィールのラインナップの人数（詳細非表示とキャラ未設定の区別に使う。2026-12-21）
      const shown = (data.playerInfo?.showAvatarInfoList||[]).length;
      const res = Response.json({avatarInfoList,ttl,shown},{headers});
      const store = new Response(res.clone().body, res); store.headers.delete('Access-Control-Allow-Origin');
      ctx.waitUntil(cache.put(key,store));
      return res;
    } catch {
      return Response.json({stage},{status:502,headers});
    }
  }
};
