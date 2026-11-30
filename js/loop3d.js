/* Next Digital Level · « Comment ça marche » in 3D.
   A pinned stage: scrolling walks through four steps, each with its own object
   (laptop, phone, map pin, coin). Grab an object to spin it (with inertia),
   click it to open the matching link. three.js r170, built from primitives, no
   model files. Without WebGL the section stays a plain list. */
import * as THREE from './vendor/three.module.min.js';

const root = document.querySelector('[data-loop]');
if (root) init();

function init() {
  const steps = Array.from(root.querySelectorAll('[data-loop-step]'));
  const dots = Array.from(root.querySelectorAll('.loop__dots i'));
  const hint = root.querySelector('[data-loop-hint]');
  const stage = root.querySelector('[data-loop-stage]');
  const canvas = root.querySelector('[data-loop-canvas]');
  const data = JSON.parse(root.querySelector('[data-loop-data]').textContent);
  const EN = document.documentElement.lang === 'en';
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const N = steps.length;
  root.style.setProperty('--n', N);
  root.classList.add('is-ready');

  /* ---------- scroll → step ---------- */
  let active = -1, raf = 0, last = 0, visible = false;
  function setStep(k) {
    if (k === active) return;
    active = k;
    steps.forEach((s, i) => { s.classList.toggle('is-on', i === k); s.setAttribute('aria-current', i === k ? 'step' : 'false'); });
    dots.forEach((d, i) => d.classList.toggle('is-on', i === k));
    if (hint) hint.textContent = EN ? data[k].hint_en : data[k].hint_fr;
    if (objects[k]) objects[k].userData.kick = 1;
    wake();
  }
  function onScroll() {
    const r = root.getBoundingClientRect(), travel = r.height - innerHeight;
    const p = travel > 0 ? Math.min(1, Math.max(0, -r.top / travel)) : 0;
    root.style.setProperty('--lp', p.toFixed(4));
    setStep(Math.min(N - 1, Math.floor(p * N * 0.9999)));
  }
  dots.forEach((d, i) => d.addEventListener('click', () => {
    const top = root.getBoundingClientRect().top + scrollY, travel = root.offsetHeight - innerHeight;
    scrollTo({ top: top + travel * (i + 0.5) / N, behavior: still ? 'auto' : 'smooth' });
  }));

  /* ---------- three.js ---------- */
  const objects = [];
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (e) { renderer = null; }
  if (!renderer || !renderer.getContext()) { root.classList.add('no-webgl'); addEventListener('scroll', onScroll, { passive: true }); onScroll(); return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
  camera.position.set(0, 0.3, 10);

  // a small studio for reflections: grey room, three soft boxes (one gold, one green)
  const pmrem = new THREE.PMREMGenerator(renderer);
  const room = new THREE.Scene();
  room.add(new THREE.Mesh(new THREE.BoxGeometry(20, 20, 20), new THREE.MeshBasicMaterial({ color: 0x1a2420, side: THREE.BackSide })));
  const panel = (c, i, x, y, z, w, h) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i) })); m.position.set(x, y, z); m.lookAt(0, 0, 0); room.add(m); };
  panel(0xffffff, 3.2, -6, 6, 6, 8, 5); panel(0xf3d58a, 1.6, 8, 2, -2, 4, 8); panel(0x2fbf8c, 1.2, -8, -3, -4, 5, 5); panel(0xffffff, 1.4, 0, 9.5, 0, 10, 4);
  scene.environment = pmrem.fromScene(room, 0.04).texture;
  scene.add(new THREE.HemisphereLight(0xf7f3ea, 0x0b1f17, 0.6));
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-4, 6, 8); scene.add(key);
  const rim = new THREE.DirectionalLight(0xc9a227, 1.2); rim.position.set(6, 2, -6); scene.add(rim);

  const loader = new THREE.TextureLoader();
  const tex = (src, onload) => { const t = loader.load(src, () => { onload && onload(t); wake(); }); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const GREEN = 0x0b6e4f, GOLD = 0xc9a227;
  const metal = (color, rough = 0.32, m = 0.85) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: m });
  const rounded = (w, h, r) => { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; };
  const slab = (w, h, r, depth, mat, bevel = 0.03) => { const g = new THREE.ExtrudeGeometry(rounded(w, h, r), { depth, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 4, curveSegments: 12 }); g.center(); return new THREE.Mesh(g, mat); };
  const canvasTex = (size, draw) => { const c = document.createElement('canvas'); c.width = c.height = size; draw(c.getContext('2d'), size); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

  // 1 · laptop with the Bluetech site on screen
  {
    const g = new THREE.Group();
    const body = metal(0xb9bec0, 0.38, 0.9);
    const base = slab(3.4, 2.25, 0.14, 0.06, body, 0.025); base.rotation.x = -Math.PI / 2; base.position.y = -0.04; g.add(base);
    const deck = new THREE.Mesh(new THREE.PlaneGeometry(2.9, 1.15), new THREE.MeshStandardMaterial({ color: 0x24292b, roughness: 0.7 })); deck.rotation.x = -Math.PI / 2; deck.position.set(0, 0.022, -0.32); g.add(deck);
    const pad = new THREE.Mesh(new THREE.PlaneGeometry(1.05, 0.62), new THREE.MeshStandardMaterial({ color: 0x9aa0a2, roughness: 0.25, metalness: 0.6 })); pad.rotation.x = -Math.PI / 2; pad.position.set(0, 0.022, 0.6); g.add(pad);
    const hinge = new THREE.Group(); hinge.position.set(0, 0, -1.1); hinge.rotation.x = -0.22; g.add(hinge);
    const lid = slab(3.4, 2.2, 0.14, 0.05, body, 0.02); lid.position.set(0, 1.1, -0.02); hinge.add(lid);
    const bezel = new THREE.Mesh(new THREE.ShapeGeometry(rounded(3.3, 2.1, 0.1)), new THREE.MeshStandardMaterial({ color: 0x0c0e0e, roughness: 0.3 })); bezel.position.set(0, 1.1, 0.034); hinge.add(bezel);
    const screen = new THREE.Mesh(new THREE.PlaneGeometry(3.12, 1.95), new THREE.MeshBasicMaterial({ map: tex('images/loop/laptop.webp'), toneMapped: false })); screen.position.set(0, 1.12, 0.036); hinge.add(screen);
    g.position.y = -0.85; g.rotation.x = 0.18;
    const w = new THREE.Group(); w.add(g); objects.push(w);
  }
  // 2 · phone with Mama Africa on screen
  {
    const g = new THREE.Group();
    g.add(slab(1.36, 2.82, 0.2, 0.1, metal(0x1d2a24, 0.3, 0.8), 0.03));
    const glass = new THREE.Mesh(new THREE.ShapeGeometry(rounded(1.3, 2.76, 0.18)), new THREE.MeshStandardMaterial({ color: 0x050706, roughness: 0.15 })); glass.position.z = 0.081; g.add(glass);
    const shot = canvasTex(1024, () => {});
    const img = new Image(); img.decoding = 'async';
    img.onload = () => { const c = shot.image, x = c.getContext('2d'), W = 472, H = 1024, ox = (1024 - W) / 2; c.width = 1024; x.clearRect(0, 0, 1024, 1024); x.save(); x.beginPath(); x.roundRect(ox, 0, W, H, 54); x.clip(); x.drawImage(img, ox, 0, W, H); x.restore(); x.fillStyle = '#050706'; x.beginPath(); x.roundRect(ox + W / 2 - 60, 18, 120, 34, 17); x.fill(); shot.needsUpdate = true; wake(); };
    img.src = 'images/loop/phone.webp';
    const screen = new THREE.Mesh(new THREE.PlaneGeometry(2.62, 2.62), new THREE.MeshBasicMaterial({ map: shot, transparent: true, toneMapped: false }));
    screen.position.z = 0.083; g.add(screen); // 1024 wide canvas: the 472 px screen sits in the middle
    const cam = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.04, 32), metal(0x0d1310, 0.2, 0.9)); cam.rotation.x = Math.PI / 2; cam.position.set(-0.38, 1.05, -0.085); g.add(cam);
    const w = new THREE.Group(); w.add(g); objects.push(w);
  }
  // 3 · map pin with the Google colours on the dot
  {
    const s = new THREE.Shape(); const R = 0.95;
    s.moveTo(0, -1.75); s.bezierCurveTo(0.35, -1.0, R, -0.35, R, 0.25); s.absarc(0, 0.25, R, 0, Math.PI, false); s.bezierCurveTo(-R, -0.35, -0.35, -1.0, 0, -1.75);
    const hole = new THREE.Path(); hole.absarc(0, 0.25, 0.42, 0, Math.PI * 2, true); s.holes.push(hole);
    const geo = new THREE.ExtrudeGeometry(s, { depth: 0.36, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.08, bevelSegments: 6, curveSegments: 48 }); geo.center();
    const g = new THREE.Group();
    const pin = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color: GREEN, roughness: 0.22, metalness: 0.15, clearcoat: 1, clearcoatRoughness: 0.15 })); g.add(pin);
    const gTex = canvasTex(256, (x, n) => {
      x.fillStyle = '#fff'; x.beginPath(); x.arc(n / 2, n / 2, n / 2, 0, Math.PI * 2); x.fill();
      x.font = `700 ${n * 0.62}px Geist, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
      const gr = x.createLinearGradient(n * 0.25, 0, n * 0.75, 0); gr.addColorStop(0, '#EA4335'); gr.addColorStop(0.35, '#FBBC05'); gr.addColorStop(0.65, '#34A853'); gr.addColorStop(1, '#4285F4');
      x.fillStyle = gr; x.fillText('G', n / 2, n * 0.54);
    });
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.48, 48), [new THREE.MeshStandardMaterial({ color: 0xf7f3ea, roughness: 0.4 }), new THREE.MeshStandardMaterial({ map: gTex, roughness: 0.4 }), new THREE.MeshStandardMaterial({ map: gTex, roughness: 0.4 })]);
    disc.rotation.x = Math.PI / 2; disc.rotation.y = Math.PI; disc.position.y = 0.525; g.add(disc);
    // the disc caps face ±y before rotation; rotation.x makes the top face +z
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1.05, 0.025, 16, 96), new THREE.MeshBasicMaterial({ color: GOLD, transparent: true, opacity: 0.55 })); ring.rotation.x = Math.PI / 2; ring.position.y = -1.85; g.add(ring);
    g.userData.ring = ring;
    const w = new THREE.Group(); w.add(g); objects.push(w);
  }
  // 4 · one gold coin, a check mark on each face
  {
    const face = canvasTex(512, (x, n) => {
      const c = n / 2, gr = x.createRadialGradient(c * 0.8, c * 0.7, 10, c, c, c); gr.addColorStop(0, '#f6dc86'); gr.addColorStop(0.6, '#d5ad35'); gr.addColorStop(1, '#a37c14');
      x.fillStyle = gr; x.fillRect(0, 0, n, n);
      x.strokeStyle = 'rgba(110,80,8,.55)'; x.lineWidth = 10; x.beginPath(); x.arc(c, c, c * 0.84, 0, Math.PI * 2); x.stroke();
      x.lineWidth = 3; x.beginPath(); x.arc(c, c, c * 0.76, 0, Math.PI * 2); x.stroke();
      x.strokeStyle = '#6e5008'; x.lineWidth = 38; x.lineCap = 'round'; x.lineJoin = 'round';
      x.beginPath(); x.moveTo(c - 92, c + 6); x.lineTo(c - 22, c + 76); x.lineTo(c + 108, c - 70); x.stroke();
      x.strokeStyle = 'rgba(255,240,190,.55)'; x.lineWidth = 8; x.beginPath(); x.moveTo(c - 92, c - 2); x.lineTo(c - 22, c + 68); x.lineTo(c + 108, c - 78); x.stroke();
    });
    face.center.set(0.5, 0.5); face.rotation = Math.PI / 2; // cylinder caps map the canvas a quarter turn off
    const edge = metal(GOLD, 0.28, 1);
    const mFace = new THREE.MeshStandardMaterial({ map: face, roughness: 0.3, metalness: 0.85 });
    const coin = new THREE.Mesh(new THREE.CylinderGeometry(1.35, 1.35, 0.22, 96), [edge, mFace, mFace]);
    coin.rotation.x = Math.PI / 2;
    const g = new THREE.Group(); g.add(coin);
    const rim2 = new THREE.Mesh(new THREE.TorusGeometry(1.35, 0.06, 16, 96), edge); g.add(rim2);
    const w = new THREE.Group(); w.add(g); objects.push(w);
  }
  objects.forEach((o, i) => { o.userData = { s: 0, spin: 0, kick: 0, base: [0.18, 0, 0, 0][i] || 0 }; o.scale.setScalar(0.001); o.visible = false; scene.add(o); });

  /* ---------- size ---------- */
  function size() {
    const w = stage.clientWidth, h = stage.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // keep about 4.4 units of width and 4 of height in view
    const fit = Math.max(4.0, 4.4 / camera.aspect) / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
    camera.position.z = fit + 1.6;
    camera.updateProjectionMatrix();
    wake();
  }
  new ResizeObserver(size).observe(stage);

  /* ---------- grab to spin, click to open ---------- */
  let rotY = -0.5, rotX = 0, velY = 0, velX = 0, down = null, idleAt = 0;
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  const hit = e => { const r = canvas.getBoundingClientRect(); ndc.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); ray.setFromCamera(ndc, camera); return active >= 0 && ray.intersectObject(objects[active], true).length > 0; };
  canvas.addEventListener('pointerdown', e => { down = { x: e.clientX, y: e.clientY, t: performance.now(), lx: e.clientX, ly: e.clientY, moved: 0, id: e.pointerId }; velY = velX = 0; stage.classList.add('is-grabbing'); wake(); });
  addEventListener('pointermove', e => {
    if (down && e.pointerId === down.id) {
      const dx = e.clientX - down.lx, dy = e.clientY - down.ly; down.lx = e.clientX; down.ly = e.clientY; down.moved += Math.abs(dx) + Math.abs(dy);
      velY = dx * 0.012; velX = dy * 0.006; rotY += velY; rotX = Math.max(-0.6, Math.min(0.6, rotX + velX)); idleAt = performance.now(); wake();
    } else if (e.target === canvas && e.pointerType === 'mouse') stage.classList.toggle('is-over', hit(e));
  }, { passive: true });
  const up = e => {
    if (!down || e.pointerId !== down.id) return;
    const click = down.moved < 6 && performance.now() - down.t < 450;
    down = null; stage.classList.remove('is-grabbing'); idleAt = performance.now();
    if (click && e.type === 'pointerup' && hit(e)) window.open(data[active].url, '_blank', 'noopener');
  };
  addEventListener('pointerup', up); addEventListener('pointercancel', up);
  canvas.addEventListener('pointerleave', () => stage.classList.remove('is-over'));

  /* ---------- loop: draws only while the section is on screen and something moves ---------- */
  function wake() { if (!raf && visible) { last = 0; raf = requestAnimationFrame(frame); } }
  function frame(now) {
    raf = 0;
    const dt = last ? Math.min((now - last) / 1000, 0.05) : 1 / 60; last = now;
    let moving = !!down;
    if (!down) {
      rotY += velY; rotX += velX; velY *= Math.pow(0.04, dt); velX *= Math.pow(0.02, dt);
      if (Math.abs(velY) > 0.0005 || Math.abs(velX) > 0.0005) moving = true;
      if (now - idleAt > 1800) { rotX += (0 - rotX) * Math.min(1, dt * 1.5); if (!still) { rotY += dt * 0.35; moving = true; } if (Math.abs(rotX) > 0.002) moving = true; }
    }
    objects.forEach((o, i) => {
      const u = o.userData, target = i === active ? 1 : 0;
      u.s += (target - u.s) * Math.min(1, dt * (still ? 30 : 6.5));
      if (Math.abs(target - u.s) > 0.002) moving = true; else u.s = target;
      if (u.kick > 0) { u.spin = still ? 0 : -Math.PI * 1.2; u.kick = 0; }
      u.spin *= Math.pow(0.08, dt); if (Math.abs(u.spin) > 0.002) moving = true;
      o.visible = u.s > 0.01;
      const e = u.s * u.s * (3 - 2 * u.s);
      o.scale.setScalar(Math.max(0.001, e));
      o.position.y = (1 - e) * (i === active ? -1.2 : 1.2);
      o.rotation.set(rotX + u.base, rotY + u.spin, 0);
      const ring = o.children[0].userData.ring; if (ring) { ring.material.opacity = 0.3 + 0.25 * Math.sin(now / 500); }
    });
    if (!still && active >= 0) { objects[active].position.y += Math.sin(now / 900) * 0.06; moving = true; }
    renderer.render(scene, camera);
    if (moving && visible && !document.hidden) raf = requestAnimationFrame(frame);
  }
  new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) { size(); wake(); } }, { rootMargin: '100px 0px' }).observe(stage);
  document.addEventListener('visibilitychange', wake);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  size();
}
