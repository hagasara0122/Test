// Cloudflare Workers module. Set gaApi in index.html to https://<worker>/api/uid/ after deployment.
const origin = 'https://hagasara0122.github.io';
export default {
  async fetch(request, env, ctx) {
    if (new URL(request.url).pathname === '/') return new Response('Genshin Enka API OK');
    const match = /^\/api\/uid\/(\d{9,10})\/$/.exec(new URL(request.url).pathname);
    if (request.method !== 'GET' || request.headers.get('Origin') !== origin || !match)
      return new Response(null, {status:403});
    const key = new Request(new URL(match[0], request.url));
    const cache = caches.default;
    const cached = await cache.match(key);
    if (cached) return cached;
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
      const res = Response.json({avatarInfoList,ttl},{headers});
      ctx.waitUntil(cache.put(key,res.clone()));
      return res;
    } catch {
      return Response.json({stage},{status:502,headers});
    }
  }
};
