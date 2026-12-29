// يحفظ الصفحة وبياناتها للعمل دون اتصال. تُحدَّث V بالأداة tools/version.py
const V='9b9a1e6f32';
const SHELL='nahr-'+V,TEXT='nahr-text-1',FONT='nahr-font-1';
const FILES=['./','manifest.webmanifest','icon.svg','icons/192.png','names.json','chains.json','refs.json','grades.json'];
self.addEventListener('install',e=>e.waitUntil(caches.open(SHELL).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('nahr-')&&![SHELL,TEXT,FONT].includes(x)).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='update')self.skipWaiting()});
const keep=async(name,req)=>{const c=await caches.open(name),h=await c.match(req);if(h)return h;const r=await fetch(req);if(r.ok)c.put(req,r.clone()).catch(()=>{});return r};
self.addEventListener('fetch',e=>{
 const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
 if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){e.respondWith(keep(FONT,q));return}
 if(u.origin!==location.origin)return;
 if(/\/t\/\d+-\d+\.json$/.test(u.pathname)){e.respondWith(keep(TEXT,q));return}
 const root=new URL('./',location).pathname;
 if(q.mode==='navigate'&&(u.pathname===root||u.pathname===root+'index.html')){e.respondWith(caches.open(SHELL).then(c=>c.match('./')).then(r=>r||fetch(q)));return}
 e.respondWith(caches.open(SHELL).then(c=>c.match(q,{ignoreSearch:true})).then(r=>r||fetch(q)));
});
