// Cache only public application assets. Do not cache authentication or private user data.
const CACHE='wwenglish01-v57';
const FILES=['./index.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png'];
const URLS=FILES.map(f=>new URL(f,self.registration.scope).href);
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(new URL(f,self.registration.scope),{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('wwenglish01-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',event=>{const req=event.request,u=new URL(req.url);if(req.method!=='GET'||u.origin!==self.location.origin)return;
 const base=new URL(self.registration.scope);if(req.mode==='navigate'&&(u.pathname===base.pathname||u.pathname===new URL('./index.html',base).pathname)){event.respondWith((async()=>{const c=await caches.open(CACHE);try{const res=await fetch(req,{cache:'no-store'});if(res.ok){await c.put(URLS[0],res.clone());return res;}return (await c.match(URLS[0]))||res;}catch{return (await c.match(URLS[0]))||Response.error();}})());return;}
 if(URLS.includes(u.href))event.respondWith(caches.open(CACHE).then(async c=>(await c.match(req))||fetch(req)));
});
self.addEventListener('message',event=>{if(event.data?.type!=='WWM_CACHE_OFFLINE')return;event.waitUntil((async()=>{try{const c=await caches.open(CACHE);for(let i=0;i<FILES.length;i++){if(!await c.match(URLS[i]))await c.add(new Request(URLS[i],{cache:'reload'}));event.source?.postMessage({type:'WWM_CACHE_PROGRESS',done:i+1,total:FILES.length});}event.source?.postMessage({type:'WWM_CACHE_RESULT',ok:true});}catch{event.source?.postMessage({type:'WWM_CACHE_RESULT',ok:false});}})());});
