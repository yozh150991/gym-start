const CACHE='start-u-zali-v61';
// v60: майстер відео — кадри видно цілком, прокрутка не скидається, ШІ отримує всі позначені (проходами по 8) (лише index.html).
// v57: кліпи з майстра відео — до кількох вправ і до своєї; «зворотні розведення» = задня дельта (лише index.html).
// v58: пошук англійською за будь-якої мови інтерфейсу; літери не губляться в «Додати вправу» → Пошук (лише index.html).
// v59: екран не скидається при поверненні в додаток і після холодного старту (стан екрана — localStorage 'trener_ui_v1'); лише index.html.
// v56: 3D-анімації вправ (anim/*.mp4, ≈1,1 МБ разом) — в ОКРЕМОМУ кеші ANIM, як і anatomy/: кешуються при першому перегляді
// і не скидаються з бампом CACHE. Перерендерив відео — підніми ANIM.
// anim-v2: перерендер усіх відео з анатомічним хватом (гриф 30 мм, пальці й великий палець навколо грифа).
// anim-v3: виправлені ваги коліна (25 відео), французький жим з EZ-грифом, пташиний пес, ручки тренажерів для ніг.
// v55: переклади вправ i18n/exercises.<мова>.json кешуються при першому завантаженні (звичайний кеш CACHE).
// v54: 3D-модель мʼязів (anatomy/*, ≈2,6 МБ) живе в ОКРЕМОМУ кеші, який не скидається з бампом CACHE —
// вантажиться один раз, коли користувач уперше вмикає 3D. Оновив файли в anatomy/ — підніми ANAT.
const ANAT='start-u-zali-anatomy-v1';
const ANIM='start-u-zali-anim-v148';
// Ядро: без цих файлів додаток не стартує — ставимо атомарно.
const ASSETS=['./','./index.html','./config.js','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
// Важке, але потрібне офлайн (бібліотека вправ): тягнемо окремо, щоб збій мережі
// не завалив установку SW цілком (addAll — усе або нічого).
// v47: схема мʼязів MuscleMap (скрипт поверхонь + 2 фото) — так само окремо й без падіння установки.
// v48: exercises.json змінено (допоміжні мʼязи, smAuto) — оновиться разом із бампом CACHE.
const EXTRA=['./exercises.json','./bodymap/bodymap.js','./bodymap/male-front.webp','./bodymap/male-back.webp'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>
  c.addAll(ASSETS).then(()=>Promise.all(EXTRA.map(u=>c.add(u).catch(()=>null))))
));self.skipWaiting();});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==ANAT&&k!==ANIM).map(k=>caches.delete(k)))));self.clients.claim();});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const url=new URL(e.request.url);
  if(url.origin!==location.origin){return;} // не чіпаємо запити до Supabase/CDN
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(resp=>{
    const cp=resp.clone();caches.open(url.pathname.indexOf('/anatomy/')>=0?ANAT:url.pathname.indexOf('/anim/')>=0?ANIM:CACHE).then(c=>{if(resp.ok)c.put(e.request,cp);});return resp;
  }).catch(()=>e.request.mode==='navigate'?caches.match('./index.html'):Response.error())));
  // офлайн-фолбек лише для навігації: інакше на запит exercises.json прилетів би HTML
});
