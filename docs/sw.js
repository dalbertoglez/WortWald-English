// Cache only public application assets. Do not cache authentication or private user data.
const CACHE='wwenglish01-v71';
const FILES=['./index.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png'];
const URLS=FILES.map(f=>new URL(f,self.registration.scope).href);
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(new URL(f,self.registration.scope),{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil((async()=>{try{const keys=await caches.keys();await Promise.allSettled(keys.filter(k=>k.startsWith('wwenglish01-')&&k!==CACHE).map(k=>caches.delete(k)));}catch{}await self.clients.claim();})()));
// Cache failures (storage quota, unavailable CacheStorage) must not prevent an otherwise valid online response.
async function ww66Cache(){try{return await caches.open(CACHE);}catch{return null;}}
async function ww66Cached(c,key){try{return c?await c.match(key):undefined;}catch{return undefined;}}
// Network-first remains unchanged. Do not make a valid navigation wait for CacheStorage writes.
async function ww66Navigation(req,hold){const cache=ww66Cache();let res;try{res=await fetch(req,{cache:'no-store'});}catch{return (await ww66Cached(await cache,URLS[0]))||Response.error();}
 if(res.ok){if(!res.redirected&&res.headers.get('content-type')?.toLowerCase().includes('text/html')){try{const copy=res.clone();hold(cache.then(async c=>{if(c)await c.put(URLS[0],copy);else if(copy.body)void copy.body.cancel().catch(()=>{});}).catch(()=>{/* The current response is usable even if it cannot be saved. */}));}catch{}}return res;}
 return (await ww66Cached(await cache,URLS[0]))||res;
}
self.addEventListener('fetch',event=>{const req=event.request,u=new URL(req.url);if(req.method!=='GET'||u.origin!==self.location.origin)return;
 const base=new URL(self.registration.scope);if(req.mode==='navigate'&&(u.pathname===base.pathname||u.pathname===new URL('./index.html',base).pathname)){let finish;const lifetime=new Promise(resolve=>{finish=resolve;});event.respondWith(ww66Navigation(req,finish).finally(()=>finish()));event.waitUntil(lifetime);return;}
 if(URLS.includes(u.href))event.respondWith((async()=>{const c=await ww66Cache();return (await ww66Cached(c,req))||fetch(req);})());
});
self.addEventListener('message',event=>{if(event.data?.type!=='WWM_CACHE_OFFLINE')return;event.waitUntil((async()=>{try{const c=await caches.open(CACHE);for(let i=0;i<FILES.length;i++){if(!await c.match(URLS[i]))await c.add(new Request(URLS[i],{cache:'reload'}));event.source?.postMessage({type:'WWM_CACHE_PROGRESS',done:i+1,total:FILES.length});}event.source?.postMessage({type:'WWM_CACHE_RESULT',ok:true});}catch{event.source?.postMessage({type:'WWM_CACHE_RESULT',ok:false});}})());});
