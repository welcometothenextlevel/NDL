/* Témoignages sur un globe: a vanilla port of the "testimonial globe" component.
   cobe draws the WebGL globe; the pins are HTML buttons projected with the
   same rotation cobe applies on the GPU, so they stay glued to the map.
   The globe spins, can be dragged (with inertia), and autoplay turns it to
   each review in turn while the card beside it swaps. Reduced motion: no
   spin, no autoplay, the globe simply faces the review you pick. */
import createGlobe from './vendor/cobe.esm.js';

const root = document.querySelector('[data-tg]');
if (root) init(root);

function init(root) {
  const items = JSON.parse(root.querySelector('[data-tg-data]').textContent);
  const box = root.querySelector('[data-tg-box]'), host = root.querySelector('[data-tg-canvas]');
  const pinsLayer = root.querySelector('[data-tg-pins]'), region = root.querySelector('[data-tg-region]');
  const stage = root.querySelector('[data-tg-stage]'), countEl = root.querySelector('[data-tg-count]');
  const leader = root.querySelector('[data-tg-leader]'), line = leader?.querySelector('line'), dot0 = leader?.querySelector('[data-a]'), dot1 = leader?.querySelector('[data-b]');
  const reducedQ = window.matchMedia('(prefers-reduced-motion: reduce)');

  const R = 0.8, THETA = 0.3, ALT = 0.05, FRICTION = 0.92, TURN_MS = 1200, HOLD_MS = 7000, INTERVAL = 5200, SWAP_MS = 240;
  const clamp01 = v => Math.min(1, Math.max(0, v)), smooth = t => t * t * (3 - 2 * t);
  const easeOutExpo = t => (t >= 1 ? 1 : (1 - Math.pow(2, -10 * t)) / (1 - Math.pow(2, -10)));
  const toCart = (lat, lng) => { const la = lat * Math.PI / 180, lo = lng * Math.PI / 180 - Math.PI, c = Math.cos(la); return [-c * Math.cos(lo), Math.sin(la), c * Math.sin(lo)]; };
  const project = ([x, y, z], phi, theta) => {
    const cp = Math.cos(phi), sp = Math.sin(phi), ct = Math.cos(theta), st = Math.sin(theta), r = R * (1 + ALT);
    const sx = (cp * x + sp * z) * r, sy = (sp * st * x + ct * y - cp * st * z) * r;
    return { x: (sx + 1) / 2, y: (1 - sy) / 2, depth: -sp * ct * x + st * y + cp * ct * z, rim: Math.hypot(sx, sy) - R };
  };
  const facing = lng => (3 * Math.PI) / 2 - (lng * Math.PI) / 180;
  const nearest = (from, a) => a + Math.PI * 2 * Math.round((from - a) / (Math.PI * 2));
  const pinOpacity = (d, rim) => d >= 0 ? 0.45 + 0.55 * smooth(clamp01(d / 0.3)) : 0.45 * Math.max(clamp01(rim / 0.04), clamp01(1 + d * 8)) * clamp01(1 + d * 3);
  const pinScale = d => 0.62 + 0.38 * smooth(clamp01((d + 0.2) / 0.7));
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const vectors = items.map(it => toCart(it.lat, it.lng));
  const s = { phi: facing(items[0].lng), velocity: 0, dragging: false, pressed: false, moved: false, x0: 0, y0: 0, lastX: 0, lastT: 0, gap: 0,
              turn: null, featured: 0, front: -1, depths: [], size: 0, pin: 40, wide: false, pinned: false, hover: false, onScreen: false, reduced: reducedQ.matches, growStart: 0, leaderShown: false };

  /* ---------- pins ---------- */
  const pins = items.map((it, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'tg__pin'; b.dataset.tone = String(i % 5 + 1);
    b.setAttribute('aria-label', `Voir l’avis de ${it.name}, ${it.city}`);
    b.tabIndex = i === 0 ? 0 : -1;
    b.innerHTML = `<span class="tg__ping" aria-hidden="true" style="animation-delay:${(i % 5) * 0.6}s"></span><span class="tg__face" aria-hidden="true">${esc(it.initials)}</span>`;
    b.addEventListener('pointerenter', e => { if (e.pointerType === 'touch' || s.dragging) return; s.hover = true; feature(i); });
    b.addEventListener('pointerleave', e => { if (e.pointerType === 'touch') return; s.hover = false; schedule(); });
    b.addEventListener('click', () => { if (s.moved) { s.moved = false; return; } feature(i); s.pinned = true; turnTo(i, false); clearTimeout(holdT); holdT = setTimeout(() => { s.pinned = false; schedule(); }, HOLD_MS); });
    b.addEventListener('keydown', e => {
      const n = items.length; let j = null;
      if (e.key === 'ArrowRight') j = (i + 1) % n; else if (e.key === 'ArrowLeft') j = (i - 1 + n) % n; else if (e.key === 'Home') j = 0; else if (e.key === 'End') j = n - 1;
      if (j === null) return; e.preventDefault(); go(j); pins[j].focus({ preventScroll: true });
    });
    pinsLayer.appendChild(b);
    return b;
  });
  let holdT = 0;

  /* ---------- quote card ---------- */
  const EN = document.documentElement.lang === 'en';
  const CITY_EN = { 'Suisse romande': 'Western Switzerland' };
  const STARS = '<span class="tg__rating" role="img" aria-label="' + (EN ? '5 stars out of 5' : '5 étoiles sur 5') + '">' + '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.8l2.5 5.3 5.8.7-4.3 4 1.1 5.7L10 14.7l-5.1 2.8 1.1-5.7-4.3-4 5.8-.7z"/></svg>'.repeat(5) + '</span>';
  const QUOTE = '<svg class="tg__q" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M9.6 5.5C6.4 6.5 4.4 9.3 4.4 12.9v5.6h6.2v-6.2H7.7c.2-2 1.4-3.6 3.2-4.3L9.6 5.5Zm9.4 0c-3.2 1-5.2 3.8-5.2 7.4v5.6H20v-6.2h-2.9c.2-2 1.4-3.6 3.2-4.3L19 5.5Z"/></svg>';
  function cardHTML(it, i) {
    return `<figure class="tg__card" data-tone="${i % 5 + 1}">
      <div class="tg__top">${QUOTE}${STARS}</div>
      <blockquote class="tg__quote">${it.text.map(p => `<p>${esc(p)}</p>`).join('')}</blockquote>
      <figcaption><span class="tg__av" aria-hidden="true">${esc(it.initials)}</span><span class="tg__who"><b>${esc(it.name)}</b>${it.company ? `<span>${esc(it.company)}</span>` : ''}</span><span class="tg__city">${esc(EN && CITY_EN[it.city] || it.city)}<small>${esc(it.country)}</small></span></figcaption>
    </figure>`;
  }
  let shown = -1;
  function renderCard(i) {
    if (i === shown) return;
    const old = region.querySelector('.tg__card:not(.is-leaving)');
    const tmp = document.createElement('div'); tmp.innerHTML = cardHTML(items[i], i);
    const card = tmp.firstElementChild;
    region.appendChild(card);
    if (old && !s.reduced) {
      old.classList.add('is-leaving');
      old.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(12px) scale(.98)' }], { duration: SWAP_MS, easing: 'cubic-bezier(.4,0,1,1)', fill: 'forwards' }).onfinish = () => old.remove();
      card.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: SWAP_MS, easing: 'cubic-bezier(.2,.8,.2,1)' });
    } else old?.remove();
    shown = i;
    if (countEl) countEl.textContent = `${i + 1} / ${items.length}`;
  }

  function feature(i) {
    if (i === s.featured && shown === i) return;
    s.featured = i; s.growStart = performance.now();
    pins.forEach((p, k) => { p.toggleAttribute('data-featured', k === i); p.tabIndex = k === i ? 0 : -1; p.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    renderCard(i); kick(); schedule();
  }
  function turnTo(i, commit) {
    const to = nearest(s.phi, facing(items[i].lng));
    s.velocity = 0;
    if (s.reduced) { s.phi = to; s.turn = null; if (commit) feature(i); }
    else s.turn = { from: s.phi, to, start: performance.now(), index: i, commit };
    kick();
  }
  const go = i => { feature(i); turnTo(i, false); };
  root.querySelector('[data-tg-prev]')?.addEventListener('click', () => go((s.featured - 1 + items.length) % items.length));
  root.querySelector('[data-tg-next]')?.addEventListener('click', () => go((s.featured + 1) % items.length));

  /* ---------- autoplay ---------- */
  let autoT = 0, cardHover = false;
  const cardWrap = root.querySelector('[data-tg-cardwrap]');
  cardWrap?.addEventListener('pointerenter', e => { if (e.pointerType !== 'touch') { cardHover = true; schedule(); } });
  cardWrap?.addEventListener('pointerleave', e => { if (e.pointerType !== 'touch') { cardHover = false; schedule(); } });
  // swipe the card on touch screens
  let sw = null;
  cardWrap?.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') sw = { x: e.clientX, y: e.clientY }; });
  cardWrap?.addEventListener('pointerup', e => { if (!sw) return; const dx = e.clientX - sw.x, dy = e.clientY - sw.y; sw = null; if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) go((s.featured + (dx < 0 ? 1 : -1) + items.length) % items.length); });
  function schedule() {
    clearTimeout(autoT);
    if (s.reduced || s.pinned || s.hover || cardHover || s.dragging || !s.onScreen || document.hidden) return;
    autoT = setTimeout(() => turnTo((s.featured + 1) % items.length, true), INTERVAL - TURN_MS);
  }

  /* ---------- placement (pins + leader line), shared by every frame ---------- */
  function place(now) {
    const d = s.size; let front = -1, frontDepth = -Infinity, fp = null;
    vectors.forEach((v, i) => {
      const p = project(v, s.phi, THETA); s.depths[i] = p.depth;
      if (p.depth > frontDepth) { frontDepth = p.depth; front = i; }
      const el = pins[i], feat = i === s.featured;
      const op = Math.round(pinOpacity(p.depth, p.rim) * 100) / 100, sc = pinScale(p.depth);
      el.style.opacity = op; el.style.zIndex = String((feat ? 100 : 0) + Math.round((p.depth + 1) * 40)); el.style.pointerEvents = op > 0.4 ? 'auto' : 'none';
      if (op > 0) el.style.transform = `translate3d(${(p.x * d).toFixed(2)}px, ${(p.y * d).toFixed(2)}px, 0) translate(-50%, -50%) scale(${sc.toFixed(3)})`;
      if (feat) fp = { x: p.x * d, y: p.y * d, depth: p.depth, scale: sc };
    });
    s.front = front;
    if (!leader || !line) return;
    const show = s.wide && !s.turn && fp && fp.depth > 0.15;
    if (show !== s.leaderShown) { s.leaderShown = show; leader.style.opacity = show ? '1' : '0'; if (show) s.growStart = now; }
    if (!show) return;
    const sr = stage.getBoundingClientRect(), br = box.getBoundingClientRect(), rr = cardWrap.getBoundingClientRect();
    const x0 = br.left - sr.left + fp.x, y0 = br.top - sr.top + fp.y, ax = rr.left - sr.left, ay = rr.top - sr.top + Math.min(44, rr.height / 2);
    const dx = ax - x0, dy = ay - y0, dist = Math.hypot(dx, dy) || 1, gap = (s.pin / 2) * 1.35 * fp.scale + 6;
    const grow = s.reduced ? 1 : smooth(clamp01((now - s.growStart) / 360));
    s.growing = grow < 1;
    const sx = x0 + (dx / dist) * gap, sy = y0 + (dy / dist) * gap;
    line.style.transform = `translate(${sx.toFixed(1)}px, ${sy.toFixed(1)}px) rotate(${Math.atan2(dy, dx).toFixed(4)}rad) scaleX(${Math.max(0.001, (dist - gap) * grow).toFixed(1)})`;
    dot0.style.transform = `translate(${sx.toFixed(1)}px, ${sy.toFixed(1)}px)`;
    dot1.style.transform = `translate(${ax.toFixed(1)}px, ${ay.toFixed(1)}px) scale(${grow >= 1 ? 1 : 0})`;
  }

  /* ---------- the globe ---------- */
  let globe = null, raf = 0, last = 0, rendered = 0;
  const busy = () => s.dragging || s.turn || s.growing || Math.abs(s.velocity) > 1e-4 || !s.reduced;
  function frame(now) {
    raf = 0;
    const dt = last ? Math.min((now - last) / 1000, 0.1) : 0; last = now;
    const t = s.turn;
    if (t) {
      const k = s.reduced ? 1 : clamp01((now - t.start) / TURN_MS);
      s.phi = t.from + (t.to - t.from) * easeOutExpo(k); s.velocity = 0;
      if (k >= 1) { s.turn = null; s.phi = t.to; if (t.commit) feature(t.index); }
    } else if (!s.dragging) {
      if (Math.abs(s.velocity) > 1e-4) { const st = dt * 60; s.phi += s.velocity * st; s.velocity *= Math.pow(FRICTION, st); }
      else { s.velocity = 0; if (!s.reduced && !s.pinned) s.phi += 0.12 * dt; }
    }
    if (globe) { if (s.size !== rendered) { rendered = s.size; globe.update({ phi: s.phi, theta: THETA, width: s.size, height: s.size }); } else globe.update({ phi: s.phi, theta: THETA }); }
    place(now);
    if (busy() && s.onScreen && !document.hidden) raf = requestAnimationFrame(frame); else last = 0;
  }
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }

  function measure() {
    const w = box.parentElement.clientWidth;
    s.wide = root.clientWidth >= 900;
    s.size = Math.round(Math.max(220, Math.min(460, s.wide ? w : w * 0.86)));
    s.pin = s.size >= 380 ? 44 : s.size >= 300 ? 38 : 34;
    box.style.width = box.style.height = s.size + 'px';
    root.style.setProperty('--pin', s.pin + 'px');
    kick();
  }
  new ResizeObserver(measure).observe(root);
  measure();

  function makeGlobe() {
    const canvas = document.createElement('canvas');
    canvas.style.cssText = 'width:100%;height:100%;display:block';
    host.appendChild(canvas);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    try {
      globe = createGlobe(canvas, {
        devicePixelRatio: dpr, width: s.size, height: s.size, phi: s.phi, theta: THETA,
        dark: 1, diffuse: 1.1, mapSamples: 16000, mapBrightness: 5.5,
        baseColor: [0.16, 0.26, 0.21], markerColor: [0.79, 0.64, 0.15], glowColor: [0.09, 0.2, 0.15], markers: [],
      });
      rendered = s.size;
      const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
      root.dataset.gl = gl ? 'ready' : 'none';
    } catch (e) { globe = null; root.dataset.gl = 'none'; }
    [150, 600, 1500].forEach(ms => setTimeout(kick, ms)); // cobe uploads the map texture late
    kick();
  }

  /* ---------- drag with inertia ---------- */
  function beginDrag(e) { s.dragging = true; s.turn = null; box.setPointerCapture(e.pointerId); clearTimeout(autoT); kick(); }
  box.addEventListener('pointerdown', e => {
    if (!e.isPrimary || (e.pointerType === 'mouse' && e.button !== 0)) return;
    s.pressed = true; s.moved = false; s.x0 = s.lastX = e.clientX; s.y0 = e.clientY; s.lastT = e.timeStamp; s.gap = 0; s.velocity = 0;
    if (!e.target.closest('.tg__pin')) beginDrag(e);
  });
  box.addEventListener('pointermove', e => {
    if (!s.pressed) return;
    if (!s.dragging) { if (Math.hypot(e.clientX - s.x0, e.clientY - s.y0) < 6) return; s.moved = true; beginDrag(e); }
    const delta = ((e.clientX - s.lastX) / Math.max(s.size, 1)) * Math.PI, el = Math.max(e.timeStamp - s.lastT, 1);
    s.gap = el; s.lastX = e.clientX; s.lastT = e.timeStamp; s.phi += delta; s.velocity = (delta / el) * (1000 / 60);
    if (Math.abs(e.clientX - s.x0) > 6) s.moved = true;
    kick();
  });
  const end = e => {
    if (s.dragging) { const grace = Math.min(250, Math.max(80, s.gap * 1.5)); if (s.reduced || e.timeStamp - s.lastT > grace) s.velocity = 0; }
    s.dragging = false; s.pressed = false; kick(); schedule();
  };
  box.addEventListener('pointerup', end);
  box.addEventListener('pointercancel', e => { s.velocity = 0; end(e); });

  /* ---------- visibility ---------- */
  new IntersectionObserver(en => {
    s.onScreen = en[en.length - 1].isIntersecting;
    if (s.onScreen && !globe) makeGlobe();
    kick(); schedule();
  }, { rootMargin: '200px 0px' }).observe(root);
  document.addEventListener('visibilitychange', () => { kick(); schedule(); });
  reducedQ.addEventListener?.('change', () => { s.reduced = reducedQ.matches; kick(); schedule(); });

  region.replaceChildren();
  feature(0);
  place(performance.now());
}
