/* Next Digital Level · site romand.
   Menu, header state, reveals, word-by-word headings, hero entrance and tilt,
   scroll-expansion showcase (with one live site), drifting project carousel,
   client logo band, magnetic buttons, cursor, photo fallback. No library.
   Every animation stands down for prefers-reduced-motion. */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const fine = window.matchMedia('(hover: hover) and (pointer: fine)');
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));


  /* ---------- language: French in the HTML, English from js/i18n-en.js ----------
     Applied before anything splits or clones the text. The choice is kept in
     localStorage; switching reloads the page and skips the entrance gate. */
  const gate = $('[data-gate]');
  let lang = 'fr';
  try { if (localStorage.getItem('ndl-lang') === 'en') lang = 'en'; } catch (e) {}
  const EN = window.NDL_EN;
  if (lang === 'en' && EN) {
    document.documentElement.lang = 'en';
    $$('[data-i18n]').forEach(el => { const v = EN[el.dataset.i18n]; if (v != null) el.innerHTML = v; });
    [['data-i18n-aria', 'aria-label'], ['data-i18n-alt', 'alt']].forEach(([d, a]) => $$('[' + d + ']').forEach(el => { const v = EN['@' + el.getAttribute(d)]; if (v != null) el.setAttribute(a, v); }));
    if (EN['@title'] && $('[data-hero]')) document.title = EN['@title'];
  } else lang = 'fr';
  document.documentElement.classList.add('i18n-done');
  $$('[data-lang-set]').forEach(b => {
    b.setAttribute('aria-pressed', String(b.dataset.langSet === lang));
    b.addEventListener('click', () => {
      const to = b.dataset.langSet;
      if (to === lang) return;
      const onGate = gate && gate.isConnected && gate.contains(b);
      try { localStorage.setItem('ndl-lang', to); sessionStorage.setItem(onGate ? 'ndl-gate-again' : 'ndl-entered', '1'); } catch (e) {}
      location.reload();
    });
  });

  /* ---------- entrance gate: a counter tied to real loading, then a curtain ---------- */
  let entered = false, again = false;
  try { entered = sessionStorage.getItem('ndl-entered') === '1'; again = sessionStorage.getItem('ndl-gate-again') === '1'; sessionStorage.setItem('ndl-gate-again', ''); } catch (e) {}
  if (gate) {
    if (entered && !again) { gate.hidden = true; gate.classList.add('is-gone'); document.documentElement.classList.add('is-entered'); }
    else {
      document.documentElement.classList.add('is-gated');
      const countEl = $('[data-gate-count]', gate), bar = $('[data-gate-bar]', gate), enter = $('[data-gate-enter]', gate);
      const assets = $$('.hero img, .clients img');
      let done = 0, shownN = 0, target = 0, ready = false;
      const total = assets.length + 1; // + fonts
      const bump = () => { done++; target = Math.round(done / total * 100); };
      assets.forEach(i => { if (i.complete) bump(); else { i.addEventListener('load', bump, { once: true }); i.addEventListener('error', bump, { once: true }); } });
      (document.fonts ? document.fonts.ready : Promise.resolve()).then(bump);
      setTimeout(() => { target = 100; }, 4500); // never hold anyone at the door
      const t0 = performance.now();
      const run = now => {
        const cap = Math.min(target, Math.round((now - t0) / 14)); // about 1.4 s of counting at least
        if (shownN < cap) shownN = Math.min(cap, shownN + Math.max(1, Math.round((cap - shownN) * 0.12)));
        countEl.textContent = shownN; bar.style.transform = 'scaleX(' + shownN / 100 + ')';
        if (shownN >= 100) { ready = true; gate.classList.add('is-ready'); enter.disabled = false; enter.focus({ preventScroll: true }); return; }
        requestAnimationFrame(run);
      };
      if (still.matches) target = 100;
      requestAnimationFrame(run);
      const go = () => {
        if (!ready) return;
        try { sessionStorage.setItem('ndl-entered', '1'); } catch (e) {}
        gate.classList.add('is-leaving');
        document.documentElement.classList.remove('is-gated'); document.documentElement.classList.add('is-entered');
        window.dispatchEvent(new Event('ndl:enter'));
        setTimeout(() => { gate.hidden = true; gate.classList.add('is-gone'); $$('video', gate).forEach(v => v.pause()); }, still.matches ? 0 : 1300);
      };
      enter.addEventListener('click', go);
      gate.addEventListener('keydown', e => {
        if (e.key !== 'Tab') return;
        const f = $$('button:not([disabled])', gate); if (!f.length) return;
        const i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      });
    }
  }

  /* ---------- mobile menu ---------- */
  const burger = $('[data-burger]'), menu = $('[data-menu]');
  function setMenu(open) {
    if (!burger || !menu) return;
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', lang === 'en' ? (open ? 'Close menu' : 'Open menu') : (open ? 'Fermer le menu' : 'Ouvrir le menu'));
    menu.hidden = !open;
    document.body.classList.toggle('is-locked', open);
  }
  burger?.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  if (menu) $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && burger?.getAttribute('aria-expanded') === 'true') { setMenu(false); burger.focus(); } });
  window.matchMedia('(min-width: 1024px)').addEventListener('change', e => { if (e.matches) setMenu(false); });

  /* ---------- header border; floating WhatsApp hides over the final call to action ---------- */
  const header = $('[data-header]'), wa = $('.wa-float'), cta = $('[data-cta]');
  let ctaVisible = false;
  const onScroll = () => { header?.classList.toggle('is-scrolled', window.scrollY > 8); wa?.classList.toggle('is-hidden', ctaVisible); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (cta && 'IntersectionObserver' in window) new IntersectionObserver(en => { ctaVisible = en[0].isIntersecting; onScroll(); }).observe(cta);

  /* ---------- headings: split into words that rise from a mask ---------- */
  if (!still.matches) $$('[data-split]').forEach(el => {
    let i = 0;
    const walk = node => Array.from(node.childNodes).forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(part => {
          if (!part) return;
          if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
          const w = document.createElement('span'); w.className = 'w';
          const inner = document.createElement('span'); inner.textContent = part; inner.style.setProperty('--i', i++);
          w.appendChild(inner); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
    });
    el.setAttribute('aria-label', el.textContent.replace(/\s+/g, ' ').trim());
    walk(el);
    $$('.w', el).forEach(w => w.setAttribute('aria-hidden', 'true'));
  });

  /* ---------- reveals: threshold 0 so tall blocks never stay hidden ---------- */
  const reveal = $$('[data-reveal], [data-split]:not([data-hero-title])');
  if ('IntersectionObserver' in window && !still.matches) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }), { threshold: 0, rootMargin: '0px 0px -8% 0px' });
    reveal.forEach(el => io.observe(el));
  } else reveal.forEach(el => el.classList.add('is-in'));

  /* ---------- hero: entrance, mouse tilt, gentle scroll parallax ---------- */
  const hero = $('[data-hero]');
  if (hero) {
    const title = $('[data-hero-title]', hero);
    const start = () => requestAnimationFrame(() => { hero.classList.add('is-in'); title?.classList.add('is-in'); });
    const ready = () => { if (document.fonts && document.fonts.ready) Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 900))]).then(start); else start(); };
    if (document.documentElement.classList.contains('is-gated')) window.addEventListener('ndl:enter', () => setTimeout(start, 420), { once: true }); else ready();
    const tilt = $('[data-tilt]', hero), img = tilt && $('img', tilt), visual = $('[data-hero-visual]', hero);
    if (img && fine.matches && !still.matches) {
      hero.addEventListener('pointermove', e => {
        const r = tilt.getBoundingClientRect();
        const x = clamp((e.clientX - r.left) / r.width - 0.5, -0.6, 0.6), y = clamp((e.clientY - r.top) / r.height - 0.5, -0.6, 0.6);
        img.style.setProperty('--ry', (x * 9).toFixed(2) + 'deg'); img.style.setProperty('--rx', (-y * 7).toFixed(2) + 'deg');
      });
      hero.addEventListener('pointerleave', () => { img.style.setProperty('--ry', '0deg'); img.style.setProperty('--rx', '0deg'); });
    }
    if (visual && !still.matches) {
      let raf = 0;
      const par = () => { raf = 0; const y = window.scrollY; if (y < window.innerHeight * 1.2) visual.style.translate = '0 ' + (y * -0.08).toFixed(1) + 'px'; };
      window.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(par); }, { passive: true });
    }
  }

  /* ---------- scroll-expansion showcase ----------
     The tall section pins its inner block; scrolling through it writes --p
     (0 → 1): the frame grows from a card to full width while the two words
     part. Native scroll only. Slide 0 is a live site in an iframe, laid out
     at desktop size and scaled to the frame; « Essayer le site » hands it the
     pointer. */
  const sc = $('[data-sc]');
  if (sc) {
    const slides = $$('[data-sc-slide]', sc), tabs = $$('[data-sc-tab]', sc);
    const host = $('[data-sc-host]', sc), link = $('[data-sc-link]', sc), track = $('[data-sc-track]', sc), screen = $('[data-sc-screen]', sc);
    const site = $('[data-live-site]', sc), frame = site && $('iframe', site), tryBtn = $('[data-live-try]', sc);
    const CYCLE = 4800; let index = 0, timer = 0, open = false, visible = false, trying = false;
    function schedule(ms) { clearTimeout(timer); if (open && visible && !trying && !still.matches && !document.hidden) timer = setTimeout(() => show(index + 1), ms); }
    function live(on) {
      if (!site || trying === on) return;
      trying = on; site.classList.toggle('is-live', on); tryBtn?.setAttribute('aria-pressed', String(on));
      if (frame) frame.tabIndex = on ? 0 : -1;
      if (on) { clearTimeout(timer); frame?.focus({ preventScroll: true }); } else schedule(CYCLE);
    }
    function show(i, manual) {
      index = (i + slides.length) % slides.length;
      track?.style.setProperty('--i', index);
      slides.forEach((s, k) => s.classList.toggle('is-on', k === index));
      tabs.forEach((t, k) => { t.setAttribute('aria-selected', String(k === index)); if (k === index) { t.style.animation = 'none'; void t.offsetWidth; t.style.animation = ''; } });
      const t = tabs[index];
      if (t) { if (host) host.textContent = t.dataset.host; if (link) link.href = t.dataset.url; }
      if (index !== 0) live(false);
      schedule(manual ? CYCLE * 1.8 : +(t && t.dataset.cycle) || CYCLE);
    }
    tabs.forEach((t, k) => t.addEventListener('click', () => show(k, true)));
    if (track && screen) { // swipe or drag the filmstrip
      let x0 = 0, dx = 0, down = false;
      screen.addEventListener('pointerdown', e => { if (!open || trying) return; down = true; x0 = e.clientX; dx = 0; track.classList.add('is-dragging'); screen.setPointerCapture(e.pointerId); clearTimeout(timer); });
      screen.addEventListener('pointermove', e => { if (!down) return; dx = e.clientX - x0; track.style.transform = `translateX(calc(${index} * -100% + ${dx}px))`; });
      const up = () => { if (!down) return; down = false; track.classList.remove('is-dragging'); track.style.transform = ''; if (Math.abs(dx) > screen.clientWidth * 0.12) show(index + (dx < 0 ? 1 : -1), true); else schedule(CYCLE); };
      screen.addEventListener('pointerup', up); screen.addEventListener('pointercancel', up);
    }
    if (site && frame && screen) {
      const fit = () => { const w = screen.clientWidth, vw = w < 700 ? 1100 : 1440; site.style.setProperty('--vw', vw + 'px'); site.style.setProperty('--vh', Math.round(vw / 1.6) + 'px'); site.style.setProperty('--s', (w / vw).toFixed(4)); };
      if ('ResizeObserver' in window) new ResizeObserver(fit).observe(screen); else window.addEventListener('resize', fit);
      fit();
      const load = () => { if (frame.src) return; frame.addEventListener('load', () => site.classList.add('is-loaded'), { once: true }); frame.src = frame.dataset.src; };
      if ('IntersectionObserver' in window) { const io = new IntersectionObserver(en => { if (en[0].isIntersecting) { load(); io.disconnect(); } }, { rootMargin: '120% 0px' }); io.observe(sc); } else load();
      tryBtn?.addEventListener('click', () => live(!trying));
      if (fine.matches) screen.addEventListener('pointerleave', () => live(false));
      document.addEventListener('pointerdown', e => { if (trying && !site.contains(e.target) && !tryBtn?.contains(e.target)) live(false); });
    }
    show(0);
    let raf = 0;
    const update = () => {
      raf = 0;
      const r = sc.getBoundingClientRect(), travel = r.height - window.innerHeight;
      const p = travel > 0 ? clamp(-r.top / travel, 0, 1) : 1;
      const e = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2; // linger small, then commit
      sc.style.setProperty('--p', e.toFixed(4));
      const now = e > 0.9;
      if (now !== open) { open = now; sc.classList.toggle('is-open', open); if (open) schedule(CYCLE); else { clearTimeout(timer); live(false); } }
    };
    if (still.matches) { sc.style.setProperty('--p', '1'); sc.classList.add('is-open'); open = true; }
    else { window.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(update); }, { passive: true }); window.addEventListener('resize', update); update(); }
    if ('IntersectionObserver' in window) new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) schedule(CYCLE); else clearTimeout(timer); }).observe(sc); else visible = true;
    document.addEventListener('visibilitychange', () => { if (document.hidden) clearTimeout(timer); else schedule(CYCLE); });
  }

  /* ---------- project carousel: slow drift, drag, arrows, loop ----------
     The cards are static HTML; a second, hidden set makes the loop seamless.
     iOS rounds scrollLeft to whole pixels, so the exact position is kept in JS. */
  function carousel(view, rail, prevBtn, nextBtn, countEl) {
    if (!view || !rail) return;
    const originals = Array.from(rail.children);
    originals.forEach(c => { const copy = c.cloneNode(true); copy.setAttribute('aria-hidden', 'true'); $$('a', copy).forEach(a => a.tabIndex = -1); rail.appendChild(copy); });
    const half = () => rail.scrollWidth / 2;
    let pos = 0, paused = false, dragging = false, stepping = false, visible = false, raf = 0, last = 0, stepTimer = 0, touchTimer = 0;
    const wrap = () => { const h = half(); if (view.scrollLeft >= h) view.scrollLeft -= h; pos = view.scrollLeft; };
    function tick(now) {
      raf = 0;
      const dt = last ? Math.min(now - last, 50) : 16.7; last = now;
      if (!paused && !dragging && !stepping && visible && !document.hidden && !still.matches) {
        if (Math.abs(view.scrollLeft - pos) > 2) pos = view.scrollLeft;
        pos += dt * 0.03; if (pos >= half()) pos -= half();
        view.scrollLeft = pos;
      } else if (!stepping) wrap();
      if (visible) raf = requestAnimationFrame(tick);
    }
    const start = () => { if (!raf) { last = 0; raf = requestAnimationFrame(tick); } };
    view.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') paused = true; });
    view.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') paused = false; });
    view.addEventListener('focusin', () => { paused = true; });
    view.addEventListener('focusout', () => { paused = false; });
    view.addEventListener('touchstart', () => { paused = true; clearTimeout(touchTimer); }, { passive: true });
    ['touchend', 'touchcancel'].forEach(t => view.addEventListener(t, () => { clearTimeout(touchTimer); touchTimer = setTimeout(() => { paused = false; }, 2500); }, { passive: true }));
    // mouse drag (a press only becomes a drag after 6 px, so clicks still work)
    let pressed = false, px0 = 0, ps0 = 0, swallow = false;
    view.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button !== 0) return; pressed = true; px0 = e.clientX; ps0 = view.scrollLeft; });
    window.addEventListener('pointermove', e => {
      if (!pressed) return;
      const dx = e.clientX - px0;
      if (!dragging && Math.abs(dx) > 6) { dragging = true; view.classList.add('is-dragging'); }
      if (dragging) view.scrollLeft = ps0 - dx;
    });
    window.addEventListener('pointerup', () => { if (dragging) { swallow = true; setTimeout(() => { swallow = false; }, 0); } pressed = false; dragging = false; view.classList.remove('is-dragging'); pos = view.scrollLeft; });
    view.addEventListener('click', e => { if (swallow) { e.preventDefault(); e.stopPropagation(); } }, true);
    view.addEventListener('dragstart', e => e.preventDefault());
    // arrows and keyboard: hold the drift so the smooth scroll is not overwritten
    function move(dir) {
      const card = rail.firstElementChild; const step = card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(rail).columnGap || 20) : 400;
      stepping = true; clearTimeout(stepTimer);
      if (dir < 0 && view.scrollLeft < step) view.scrollLeft += half();
      else if (dir > 0 && view.scrollLeft + step >= half()) view.scrollLeft -= half();
      view.scrollBy({ left: dir * step, behavior: still.matches ? 'auto' : 'smooth' });
      stepTimer = setTimeout(() => { stepping = false; pos = view.scrollLeft; }, 900);
      paused = true; clearTimeout(touchTimer); touchTimer = setTimeout(() => { paused = false; }, 3500);
    }
    prevBtn?.addEventListener('click', () => move(-1));
    nextBtn?.addEventListener('click', () => move(1));
    view.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); move(e.key === 'ArrowRight' ? 1 : -1); } });
    if (countEl) countEl.textContent = originals.length;
    if ('IntersectionObserver' in window) new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) start(); }).observe(view); else { visible = true; start(); }
  }
  const view = $('[data-work]');
  carousel(view, $('[data-work-rail]'), $('[data-work-prev]'), $('[data-work-next]'), $('[data-work-count]'));
  carousel($('[data-reviews]'), $('[data-reviews-rail]'), $('[data-reviews-prev]'), $('[data-reviews-next]'), null);

  /* ---------- client logo band ----------
     The <li> list in the HTML is the source: the script repeats it until it is
     wider than the screen, then doubles that set so a -50% translate loops
     with no jump. Reduced motion keeps the plain list, wrapped. */
  const marquee = $('[data-marquee]'), mtrack = $('[data-marquee-track]');
  if (marquee && mtrack) {
    const originals = $$('li', mtrack).map(li => li.cloneNode(true));
    const SPEED = 38; let built = 0;
    function build() {
      if (still.matches || !originals.length) { marquee.classList.remove('is-running'); mtrack.replaceChildren(...originals.map(li => li.cloneNode(true))); return; }
      const w = window.innerWidth; if (w === built) return; built = w;
      mtrack.replaceChildren(...originals.map(li => li.cloneNode(true)));
      marquee.classList.add('is-running');
      let guard = 0;
      while (mtrack.scrollWidth < w + 200 && guard++ < 40) originals.forEach(li => mtrack.appendChild(li.cloneNode(true)));
      Array.from(mtrack.children).forEach(li => mtrack.appendChild(li.cloneNode(true)));
      $$('li', mtrack).forEach((li, i) => { if (i >= originals.length) { li.setAttribute('aria-hidden', 'true'); li.querySelector('img')?.setAttribute('alt', ''); } });
      mtrack.style.setProperty('--dur', (mtrack.scrollWidth / 2 / SPEED).toFixed(1) + 's');
    }
    const imgs = $$('img', mtrack);
    Promise.all(imgs.map(i => i.complete ? 0 : new Promise(r => { i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); }))).then(build);
    let t = 0; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 200); });
  }

  /* ---------- magnetic buttons ---------- */
  if (fine.matches && !still.matches) $$('[data-magnetic]').forEach(btn => {
    btn.addEventListener('pointermove', e => {
      const r = btn.getBoundingClientRect();
      btn.style.transform = `translate(${((e.clientX - r.left) / r.width - 0.5) * 10}px, ${((e.clientY - r.top) / r.height - 0.5) * 8}px)`;
    });
    btn.addEventListener('pointerleave', () => { btn.style.transform = ''; });
  });

  /* ---------- "Voir" cursor over project images ---------- */
  const dot = $('[data-cursor-dot]');
  if (dot && fine.matches && !still.matches) {
    window.addEventListener('pointermove', e => { dot.style.setProperty('--x', e.clientX + 'px'); dot.style.setProperty('--y', e.clientY + 'px'); }, { passive: true });
    document.addEventListener('pointerover', e => { dot.classList.toggle('is-on', !!e.target.closest('[data-cursor]') && !view?.classList.contains('is-dragging')); });
  }

  /* ---------- review score counts up ---------- */
  const score = $('[data-count-to]');
  if (score && 'IntersectionObserver' in window && !still.matches) {
    const target = parseFloat(score.dataset.countTo.replace(',', '.'));
    const io = new IntersectionObserver(en => {
      if (!en[0].isIntersecting) return; io.disconnect();
      const t0 = performance.now();
      const run = now => { const k = clamp((now - t0) / 1200, 0, 1), v = target * (1 - Math.pow(1 - k, 3)); score.textContent = v.toFixed(1).replace('.', ','); if (k < 1) requestAnimationFrame(run); };
      requestAnimationFrame(run);
    });
    io.observe(score);
  }

  /* ---------- portrait: monogram until images/amin.jpg exists, soft parallax ---------- */
  $$('[data-photo]').forEach(fig => {
    const img = $('img', fig);
    if (!img) return;
    const miss = () => fig.classList.add('is-missing');
    if (img.complete && !img.naturalWidth) miss(); else img.addEventListener('error', miss, { once: true });
    if (still.matches) return;
    let raf = 0;
    const par = () => { raf = 0; const r = fig.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; const c = (r.top + r.height / 2 - innerHeight / 2) / innerHeight; const v = (c * -28).toFixed(1) + 'px'; img.style.translate = '0 ' + v; $('.about__mono', fig).style.translate = '0 ' + v; };
    window.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(par); }, { passive: true });
    par();
  });
})();
