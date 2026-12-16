const CACHE='davronov-ai-v3';
const files=['./','./index.html','./192.png','./512.png','./manifest.webmanifest','./Davronov-AI-1.0.apk','./Davronov-AI-1.0.apk.sha256'];
const urls=files.map(f=>new URL(f,self.registration.scope).href);
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(CACHE);
 await cache.addAll(urls.map(url=>new Request(url,{cache:'reload'})));
 await self.skipWaiting();
})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 await caches.delete('davronov-ai-v2');
 await self.clients.claim();
})()));
self.addEventListener('fetch',e=>{
 const r=e.request;
 if(r.method!=='GET')return;
 const url=new URL(r.url);
 url.search=''; url.hash='';
 if(!urls.includes(url.href))return;
 e.respondWith((async()=>{
  const cache=await caches.open(CACHE);
  try{
   const response=await fetch(r);
   if(response.ok)return response;
   return await cache.match(url.href)||response;
  }catch(err){
   return await cache.match(url.href)||Response.error();
  }
 })());
});
