/* (v54) 3D-переглядач мʼязів для «Старт у залі». ES-модуль, вантажиться ледаче через import() з index.html.
   Дані: anatomy.json — мʼязи та скелет Z-Anatomy (CC BY-SA 4.0, на основі BodyParts3D), спрощені: див. LICENSE-Z-Anatomy.txt.
   Одиниці — сантиметри, Y угору, модель дивиться в +Z. Малює лише на вимогу (без постійного циклу), щоб не садити батарею. */
import * as THREE from './three.module.min.js';

const bytes = s => { const bin = atob(s), u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); return u.buffer; };

export async function create(base) {
  const res = await fetch(base + 'anatomy.json');
  if (!res.ok) throw new Error('anatomy.json ' + res.status);
  const d = await res.json();

  const el = document.createElement('div'); el.className = 'za3d';
  const canvas = document.createElement('canvas');
  canvas.setAttribute('role', 'img'); canvas.setAttribute('aria-label', '3D-модель мʼязів: підсвічено навантажені групи');
  canvas.style.cssText = 'display:block;width:100%;height:100%;touch-action:pan-y;cursor:grab;outline:none';
  el.appendChild(canvas);

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(26, 1, 10, 4000);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x39414f, 1.25));
  const key = new THREE.DirectionalLight(0xffffff, 2.0); scene.add(key, key.target);

  const BASE = new THREE.Color('#9b918f'), TENDON = new THREE.Color('#d8d3cc'), BONE = new THREE.Color('#c4c8ce');
  const muscleMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, side: THREE.DoubleSide });
  const boneMat = new THREE.MeshStandardMaterial({ color: BONE, roughness: 0.75, side: THREE.DoubleSide });
  const model = new THREE.Group(); scene.add(model);
  const chunks = [];
  const build = m => {
    const g = new THREE.BufferGeometry(), q = new Int16Array(bytes(m.pos)), p = new Float32Array(q.length);
    for (let i = 0; i < q.length; i++) p[i] = q[i] / 32767 * d.scale;
    g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(bytes(m.nrm)), 3, true));
    g.setIndex(new THREE.BufferAttribute(new Uint16Array(bytes(m.idx)), 1));
    return g;
  };
  for (const group of Object.keys(d.groups)) for (const m of d.groups[group]) {
    const g = build(m); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(m.count * 3), 3));
    const mesh = new THREE.Mesh(g, muscleMat); model.add(mesh);
    chunks.push({ mesh, group, shade: new Uint8Array(bytes(m.shade)), mid: new Uint8Array(bytes(m.mid)) });
  }
  for (const m of d.skeleton) model.add(new THREE.Mesh(build(m), boneMat));

  // ---- камера: обертання лише навколо вертикалі, наближення, вертикальний зсув у наближенні ----
  const H = 171, st = { az: 0.45, zoom: 1, y: H / 2, w: 1, h: 1 };
  let frame = 0, tween = null, host = null;
  const dist0 = () => { const t = Math.tan(camera.fov * Math.PI / 360); return Math.max(90 / t, 40 / (t * camera.aspect)) * 1.04; };
  function draw() {
    frame = 0;
    if (!canvas.isConnected) return;
    if (tween) {
      const k = Math.min(1, (performance.now() - tween.t0) / 420), e = k * k * (3 - 2 * k);
      st.az = tween.from + tween.d * e; if (k >= 1) tween = null; else requestRender();
    }
    const dist = dist0() / st.zoom, ca = Math.cos(st.az), sa = Math.sin(st.az);
    camera.position.set(dist * sa, st.y + dist * 0.06, dist * ca); camera.lookAt(0, st.y, 0);
    key.position.set(400 * (-0.5 * ca + 0.66 * sa), st.y + 230, 400 * (0.5 * sa + 0.66 * ca)); key.target.position.set(0, st.y, 0);
    renderer.render(scene, camera);
  }
  function requestRender() { if (!frame) frame = requestAnimationFrame(draw); }
  function resize() {
    const w = el.clientWidth, h = el.clientHeight; if (!w || !h) return;
    st.w = w; st.h = h; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); requestRender();
  }
  const ro = new ResizeObserver(resize); ro.observe(el);
  function clampY() { const span = H / 2 * (1 - 1 / st.zoom) + 6; st.y = Math.min(H / 2 + span, Math.max(H / 2 - span, st.y)); }
  function setZoom(z) { st.zoom = Math.min(4, Math.max(1, z)); clampY(); canvas.style.touchAction = st.zoom > 1.05 ? 'none' : 'pan-y'; requestRender(); }

  // ---- вказівник: один палець — обертання (і зсув угору-вниз у наближенні), два — наближення, дотик — вибір мʼяза ----
  const ptrs = new Map(); let tap = null, pinch = 0;
  const api = { el, onPick: null };
  canvas.addEventListener('pointerdown', e => {
    ptrs.set(e.pointerId, { x: e.clientX, y: e.clientY }); try { canvas.setPointerCapture(e.pointerId); } catch (_) {}
    tap = ptrs.size === 1 ? { x: e.clientX, y: e.clientY, t: performance.now() } : null; pinch = 0; tween = null;
  });
  canvas.addEventListener('pointermove', e => {
    const p = ptrs.get(e.pointerId); if (!p) return;
    const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
    if (ptrs.size === 1) {
      st.az -= dx * 0.011;
      if (st.zoom > 1.05) { st.y += dy * (2 * dist0() / st.zoom * Math.tan(camera.fov * Math.PI / 360)) / st.h; clampY(); }
      requestRender();
    } else if (ptrs.size === 2) {
      const a = [...ptrs.values()], dd = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y);
      if (pinch) setZoom(st.zoom * dd / pinch); pinch = dd;
    }
  });
  const up = e => {
    const had = ptrs.delete(e.pointerId); pinch = 0;
    if (had && e.type === 'pointerup' && tap && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 7 && performance.now() - tap.t < 500) pick(e.clientX, e.clientY);
    tap = null;
  };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  canvas.addEventListener('wheel', e => { if (!e.ctrlKey && st.zoom <= 1.05) return; e.preventDefault(); setZoom(st.zoom * (e.deltaY < 0 ? 1.12 : 0.89)); }, { passive: false });
  const ray = new THREE.Raycaster(), v2 = new THREE.Vector2();
  function pick(cx, cy) {
    const r = canvas.getBoundingClientRect(); v2.set((cx - r.left) / r.width * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(v2, camera); const hit = ray.intersectObjects(model.children, false)[0]; if (!hit || !api.onPick) return;
    const ch = chunks.find(c => c.mesh === hit.object);
    api.onPick(ch ? { group: ch.group, name: d.names[ch.mid[hit.face.a]] || '' } : { group: null, name: '' });
  }

  /** colors: { група: '#rrggbb' } для навантажених груп; решта — нейтральні. */
  api.paint = colors => {
    const c = new THREE.Color(), hi = new THREE.Color();
    for (const ch of chunks) {
      const hex = colors && colors[ch.group], col = ch.mesh.geometry.attributes.color, a = col.array;
      if (hex) hi.set(hex);
      for (let i = 0; i < ch.shade.length; i++) {
        if (ch.shade[i] === 255) { c.copy(TENDON); if (hex) c.lerp(hi, 0.4); }
        else if (hex) c.copy(hi).multiplyScalar(0.78 + ch.shade[i] / 255 * 0.26);
        else c.copy(BASE).multiplyScalar(ch.shade[i] / 255 + 0.1);
        a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b;
      }
      col.needsUpdate = true;
    }
    requestRender();
  };
  api.view = deg => {
    const a = deg * Math.PI / 180; let dlt = a - st.az; dlt = Math.atan2(Math.sin(dlt), Math.cos(dlt));
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) { st.az += dlt; tween = null; } else tween = { t0: performance.now(), from: st.az, d: dlt };
    requestRender();
  };
  api.zoomBy = f => setZoom(st.zoom * f);
  api.attach = h => { host = h; if (el.parentNode !== h) h.appendChild(el); resize(); requestRender(); };
  api.groups = Object.keys(d.groups);
  api.paint(null);
  return api;
}
