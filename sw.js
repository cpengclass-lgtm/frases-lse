// Frases en LSE: offline support
const SHELL='lse-app-v5', PH='lse-fotos-v1', IA='lse-ia-v1';
const FILES=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','data/index.json','vendor/gifenc.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(SHELL).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==SHELL&&k!==PH&&k!==IA&&k!=='transformers-cache'&&!k.startsWith('litertlm')).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET')return;
  if(u.href.startsWith('https://cdn.jsdelivr.net/npm/@litert-lm/')){ // on-phone AI library (pinned version): keep it for offline use
    e.respondWith(caches.open(IA).then(async c=>{const hit=await c.match(e.request);if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}));return}
  if(u.origin!==location.origin)return;
  if(u.pathname.includes('/data/ia/'))return; // small AI model parts: the page keeps them in its own cache
  if(u.pathname.includes('/data/p/')){ // sign photos: cache first, keep what was fetched
    e.respondWith(caches.open(PH).then(async c=>{const hit=await c.match(e.request);if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}));return}
  // app files: network first so updates arrive («no-cache»: ask the server, never the browser's old copy), cache when offline
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const cl=r.clone();caches.open(SHELL).then(c=>c.put(e.request,cl))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))));
});
