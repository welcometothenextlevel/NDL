/* Next Digital Level — progressively enhanced static pages. */
(function () {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => Array.from(root.querySelectorAll(s));
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.documentElement.classList.add('js');

  const burger = $('.nav__burger');
  const drawer = $('.drawer');
  function closeMenu(restoreFocus = false) {
    if (!drawer) return;
    drawer.classList.remove('is-open');
    drawer.inert = true;
    burger.setAttribute('aria-expanded', 'false');
    burger.setAttribute('aria-label', 'Open menu');
    document.body.classList.remove('is-locked');
    if (restoreFocus) burger.focus();
  }
  burger?.addEventListener('click', () => {
    if (burger.getAttribute('aria-expanded') === 'true') return closeMenu(true);
    drawer.inert = false;
    drawer.classList.add('is-open');
    burger.setAttribute('aria-expanded', 'true');
    burger.setAttribute('aria-label', 'Close menu');
    document.body.classList.add('is-locked');
    $('a', drawer).focus();
  });
  $$('.drawer a').forEach(a => a.addEventListener('click', () => closeMenu()));
  document.addEventListener('keydown', e => {
    if (burger?.getAttribute('aria-expanded') !== 'true') return;
    if (e.key === 'Escape') closeMenu(true);
    if (e.key !== 'Tab') return;
    const items = [burger, ...$$('a, button', drawer)];
    const first = items[0], last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  window.matchMedia('(min-width: 1041px)').addEventListener('change', e => { if (e.matches) closeMenu(); });
  const header = $('.site-header');
  const updateHeader = () => header?.classList.toggle('is-scrolled', window.scrollY > 24);
  window.addEventListener('scroll', updateHeader, { passive: true });
  updateHeader();

  const targets = $$('.reveal, .stagger, .panel');
  if (!('IntersectionObserver' in window) || reduced.matches) targets.forEach(el => el.classList.add('is-in'));
  else {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('is-in'); observer.unobserve(entry.target); }
    }), { threshold: 0.06 });
    targets.forEach(el => observer.observe(el));
  }
  reduced.addEventListener('change', e => { if (e.matches) targets.forEach(el => el.classList.add('is-in')); });
  $$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  // Two lightweight dot layers. Only transform is animated; no per-dot canvas loop.
  // 1.4-second time constant: intentionally slow, frame-rate independent trailing.
  // At most 12px displacement. Stop when settled, offscreen, hidden or reduced motion.
  $$('.dot-field').forEach(field => {
    const region = field.parentElement;
    const fine = window.matchMedia('(hover: hover) and (pointer: fine)');
    let x = 0, y = 0, tx = 0, ty = 0, raf = 0, last = 0, visible = true;
    const enabled = () => fine.matches && !reduced.matches && visible && !document.hidden;
    function stop() { cancelAnimationFrame(raf); raf = 0; last = 0; }
    function frame(now) {
      raf = 0;
      if (!enabled()) return;
      const dt = last ? Math.min(now - last, 50) : 16.67;
      last = now;
      const alpha = 1 - Math.exp(-dt / 1400);
      x += (tx - x) * alpha; y += (ty - y) * alpha;
      field.style.setProperty('--dot-x', x.toFixed(3) + 'px');
      field.style.setProperty('--dot-y', y.toFixed(3) + 'px');
      if (Math.abs(tx - x) + Math.abs(ty - y) > .03) raf = requestAnimationFrame(frame);
      else last = 0;
    }
    function start() { if (!raf && enabled()) raf = requestAnimationFrame(frame); }
    region.addEventListener('pointermove', e => {
      if (!enabled()) return;
      const r = region.getBoundingClientRect();
      tx = ((e.clientX - r.left) / r.width - .5) * 24;
      ty = ((e.clientY - r.top) / r.height - .5) * 24;
      start();
    }, { passive: true });
    region.addEventListener('pointerleave', () => { tx = ty = 0; start(); });
    function reset() { stop(); x = y = tx = ty = 0; field.style.removeProperty('--dot-x'); field.style.removeProperty('--dot-y'); }
    reduced.addEventListener('change', reset); fine.addEventListener('change', reset);
    document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); else start(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(entries => {
      visible = entries[0].isIntersecting; if (visible) start(); else stop();
    }).observe(region);
  });
  // Greenedge stays first in the homepage work list.
  var WORK = [
    { name: "Greenedge Fencing", cat: "Fencing & landscaping · Melbourne", url: "https://greenedgefencing.com.au/", img: "greenedge", caseUrl: "/work/greenedge-fencing/" },
    { name: "Genesis Beauty Lounge", cat: "Beauty salon · Collingwood, VIC", url: "https://genesisbeautylounge.com.au/", img: "genesisbeautylounge", caseUrl: "/work/genesis-beauty-lounge/" },
    { name: "Immaculate Pool Services", cat: "Pool heating & equipment · Cobbitty, NSW", url: "https://immaculatepoolservices.com.au/", img: "immaculatepool", caseUrl: "/work/immaculate-pool-services/" },
    { name: "Bluetech Sanitaire", cat: "Plumbing · Prilly, Switzerland", url: "https://bluetech-sarl.com/", img: "bluetech", caseUrl: "/work/bluetech-sanitaire/" },
    { name: "Noosa Food & Coffee Co", cat: "Roasted coffee & raw honey · Noosa, QLD", url: "https://noosafoodandcoffeeco.com.au/", img: "noosa", caseUrl: "/work/noosa-food-and-coffee/" },
    { name: "Care United Group", cat: "NDIS provider · Auburn, Sydney", url: "https://www.cugndis.com.au/", img: "careunited", caseUrl: "/work/care-united-group/" },
    { name: "My Massage Guy", cat: "Remedial massage · Albury, NSW", url: "https://mymassageguy.com.au/", img: "mymassageguy", caseUrl: "/work/my-massage-guy/" },
    { name: "Char's Beauty Room", cat: "Beauty studio · Altona Meadows, VIC", url: "https://charsbeautyroom.com.au/", img: "charsbeautyroom", caseUrl: "/work/chars-beauty-room/" },
    { name: "Jolly Nail Printing", cat: "Nail printing · Hoppers Crossing, VIC", url: "https://jollynailprinting.com.au/", img: "jollynail", caseUrl: "/work/jolly-nail-printing/" },
    { name: "Trident Cross Marine", cat: "Mobile boat detailing · Gold Coast", url: "https://tridentcrossmarineservices.com/", img: "trident", caseUrl: "/work/trident-cross-marine/" },
    { name: "Talofa Support Services", cat: "NDIS services · Melbourne", url: "https://talofasupportservices.com.au/", img: "talofa", caseUrl: "/work/talofa-support-services/" },
    { name: "E&J Carpet Cleaning", cat: "Carpet cleaning · Liverpool & Fairfield, NSW", url: "https://ej-carpetcleaning.com/", img: "ejcarpet", caseUrl: "/work/ej-carpet-cleaning/" },
    { name: "Mama Africa Beauty", cat: "Braids & hair care · Payerne, Switzerland", url: "https://mamaafrica-beauty.ch/", img: "mamaafrica", caseUrl: "/work/mama-africa-beauty/" },
    { name: "GS Service Gotsevski", cat: "Painting & renovation · Puidoux, Switzerland", url: "https://welcometothenextlevel.github.io/GS-Service/", img: "gsservice", caseUrl: "/work/gs-service/" },
    { name: "Just Quality Lawn Care", cat: "Lawn & garden · Melbourne", url: "https://welcometothenextlevel.github.io/justqualitylawncare/", img: "justquality", caseUrl: "/work/just-quality-lawn-care/" },
    { name: "All In 1 Party World", cat: "Party hire · Victoria", url: "https://welcometothenextlevel.github.io/allin1partyworld/", img: "allin1", caseUrl: "/work/all-in-1-party-world/" },
    { name: "Christus Jewelry", cat: "Jewellery · online shop", url: "https://christusjewelry.com/", img: "christusjewelry", caseUrl: "/work/christus-jewelry/" },
    { name: "The Visa Centre", cat: "Migration agency", url: "https://welcometothenextlevel.github.io/thevisacentre/", img: "thevisacentre", caseUrl: "/work/the-visa-centre/" },
    { name: "Ortensia Wedding", cat: "Marriage celebrant", url: "https://welcometothenextlevel.github.io/ortensiawedding/", img: "ortensia", caseUrl: "/work/ortensia-wedding/" },
    { name: "Citiport", cat: "Transport & booking", url: "https://welcometothenextlevel.github.io/citiport/", img: "citiport", caseUrl: "/work/citiport/" },
    { name: "Everest Badminton", cat: "Badminton centre · Melbourne", url: "https://everestbadmintoncentre.com.au/", img: "everest", caseUrl: "/work/everest-badminton/" }
  ];
  // Auto-scroll for the looping strips. A frame moves the strip by about half
  // a pixel and iOS Safari rounds scrollLeft to whole pixels, so adding to
  // scrollLeft directly never moved anything on iPhone. The exact position is
  // kept on the element instead, and re-read whenever the visitor scrolled.
  function wrap(view, half) {
    if (view.scrollLeft >= half) view.scrollLeft -= half;
    else if (view.scrollLeft < 0) view.scrollLeft += half;
    view._pos = view.scrollLeft;
  }
  function drift(view, px, half) {
    if (view._pos === undefined || Math.abs(view.scrollLeft - view._pos) > 2) view._pos = view.scrollLeft;
    view._pos += px;
    if (view._pos >= half) view._pos -= half;
    view.scrollLeft = view._pos;
  }

  const viewport = $('[data-work]');
  if (viewport) {
    const EN = window.NDL_LANG === 'en';
    const rail = document.createElement('div'); rail.className = 'work__rail';
    // Each card is built with its own handlers, so the duplicate set used for
    // the seamless loop behaves exactly like the original — cloneNode() drops
    // listeners, which is why the copies used to open previews in the wrong card.
    function makeCard(item, index, copy) {
      const card = document.createElement('article'); card.className = 'wcard';
      const monogram = item.name.split(' ').slice(0, 2).map(w => w[0]).join('');
      const host = item.url.replace(/^https?:\/\//, '').replace(/\/$/, '');
      const caseUrl = item.caseUrl || item.url;
      const external = !item.caseUrl;
      const label = item.caseUrl
        ? ((EN ? 'Read the case study for ' : 'Lire l’étude de cas ') + item.name)
        : ((EN ? 'Visit the site ' : 'Voir le site ') + item.name + (EN ? ' (new tab)' : ' (nouvel onglet)'));
      const shotAttrs = external ? ' target="_blank" rel="noopener noreferrer"' : '';
      card.innerHTML = `<a class="project-shot" href="${caseUrl}"${shotAttrs} draggable="false" aria-label="${label}"><div class="project-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>${host}</span></div><img src="/assets/work/${item.img}-sm.webp" srcset="/assets/work/${item.img}-sm.webp 720w, /assets/work/${item.img}.webp 1280w" sizes="(max-width: 720px) 78vw, 350px" width="720" height="500" loading="lazy" decoding="async" draggable="false" alt="Home page of the ${item.name} website"><span class="project-shot__num" aria-hidden="true">${monogram}</span><span class="project-shot__badge">Project ${String(index + 1).padStart(2, '0')}</span></a><div class="wcard__meta"><div><b>${item.name}</b><span>${item.cat}</span></div>${item.review ? `<a class="wcard__review" href="/reviews#${item.review}" draggable="false"><svg viewBox="0 0 20 20" width="13" height="13" aria-hidden="true"><path fill="currentColor" d="M10 1.8l2.5 5.3 5.8.7-4.3 4 1.1 5.7L10 14.7l-5.1 2.8 1.1-5.7-4.3-4 5.8-.7z"/></svg>${EN ? 'Client review' : 'Avis client'}</a>` : ''}</div><div class="project-actions"><a href="${caseUrl}"${shotAttrs} draggable="false" aria-label="${label}">${item.caseUrl ? (EN ? 'Case study' : 'Étude de cas') : (EN ? 'Visit site' : 'Voir le site')} <svg class="ico" viewBox="0 0 16 16" width="14" height="14" fill="none" aria-hidden="true"><path d="M4 12 12 4M6 4h6v6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a><button type="button" aria-expanded="false">${EN ? 'Live preview' : 'Aperçu en direct'}</button></div>`;
      if (copy) { card.setAttribute('aria-hidden', 'true'); $$('a, button', card).forEach(el => { el.tabIndex = -1; }); }
      const toggle = $('button', card);
      toggle.addEventListener('click', () => {
        let frame = $('iframe', card);
        if (!frame) {
          frame = document.createElement('iframe');
          frame.className = 'project-frame'; frame.title = (EN ? 'Preview of ' : 'Aperçu du site ') + item.name;
          frame.loading = 'lazy'; frame.setAttribute('sandbox', 'allow-scripts allow-same-origin');
          frame.referrerPolicy = 'no-referrer'; frame.src = item.url;
          card.appendChild(frame);
          const note = document.createElement('p'); note.className = 'project-preview-note';
          note.textContent = EN ? 'External site. If the preview is unavailable, use “Visit site”.' : 'Site externe. Si l’aperçu est indisponible, utilisez « Voir le site ».';
          card.appendChild(note);
        }
        const open = toggle.getAttribute('aria-expanded') !== 'true';
        frame.hidden = !open; $('.project-preview-note', card).hidden = !open;
        toggle.setAttribute('aria-expanded', String(open));
        toggle.textContent = EN ? (open ? 'Close preview' : 'Live preview') : (open ? 'Fermer l’aperçu' : 'Aperçu en direct');
      });
      return card;
    }
    WORK.forEach((item, i) => rail.appendChild(makeCard(item, i, false)));
    WORK.forEach((item, i) => rail.appendChild(makeCard(item, i, true)));   // second set for the loop
    viewport.appendChild(rail);

    // Slow continuous drift; pauses on hover, touch, focus, drag and while a live preview is open.
    let paused = false, stepping = false, stepTimer = 0, dragging = false, visible = false, raf = 0, last = 0;
    const half = () => rail.scrollWidth / 2;
    function tick(now) {
      raf = 0;
      const dt = last ? Math.min(now - last, 50) : 16.7; last = now;
      if (!paused && !stepping && !dragging && visible && !document.hidden && !reduced.matches && !$('iframe:not([hidden])', rail)) drift(viewport, dt * 0.028, half());
      else if (!stepping) wrap(viewport, half());
      raf = requestAnimationFrame(tick);
    }
    const start = () => { if (!raf) { last = 0; raf = requestAnimationFrame(tick); } };
    // Only a real mouse pauses on hover; touch pointers fire enter without ever leaving.
    viewport.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') paused = true; });
    viewport.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') paused = false; });
    viewport.addEventListener('focusin', () => { paused = true; });
    viewport.addEventListener('focusout', () => { paused = false; });

    // Mouse drag-to-scroll. A press only becomes a drag once it has moved more
    // than DRAG_PX: entering drag mode on press set pointer-events:none on the
    // cards before the button was released, so the release landed behind them
    // and every click in the strip was swallowed. Touch keeps native scrolling.
    const DRAG_PX = 6;
    let pressed = false, pressX = 0, pressScroll = 0, swallowClick = false;
    viewport.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      pressed = true; pressX = e.clientX; pressScroll = viewport.scrollLeft;
    });
    window.addEventListener('pointermove', e => {
      if (!pressed) return;
      const dx = e.clientX - pressX;
      if (!dragging && Math.abs(dx) > DRAG_PX) { dragging = true; viewport.classList.add('is-dragging'); }
      if (dragging) viewport.scrollLeft = pressScroll - dx;
    });
    window.addEventListener('pointerup', () => {
      if (dragging) { swallowClick = true; setTimeout(() => { swallowClick = false; }, 0); }
      pressed = false; dragging = false; viewport.classList.remove('is-dragging');
    });
    // Only a genuine drag cancels the click that follows it; taps and clicks pass through.
    viewport.addEventListener('click', e => { if (swallowClick) { e.preventDefault(); e.stopPropagation(); } }, true);
    viewport.addEventListener('dragstart', e => e.preventDefault());

    let touchTimer = 0;
    viewport.addEventListener('touchstart', () => { paused = true; clearTimeout(touchTimer); }, { passive: true });
    viewport.addEventListener('touchend', () => { clearTimeout(touchTimer); touchTimer = setTimeout(() => { paused = false; }, 2500); }, { passive: true });
    viewport.addEventListener('touchcancel', () => { clearTimeout(touchTimer); touchTimer = setTimeout(() => { paused = false; }, 2500); }, { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) start(); }).observe(viewport); else { visible = true; start(); }
    // An arrow press holds the drift for a moment: drift() writes scrollLeft every
    // frame, which cancels a smooth scroll. Stepping past either end of the first
    // set jumps to the same card in the other set first, so the loop never stops.
    function move(direction) {
      const step = $('.wcard', rail).offsetWidth + 22;
      stepping = true; clearTimeout(stepTimer);
      if (direction < 0 && viewport.scrollLeft < step) viewport.scrollLeft += half();
      else if (direction > 0 && viewport.scrollLeft + step >= half()) viewport.scrollLeft -= half();
      viewport.scrollBy({ left: direction * step, behavior: reduced.matches ? 'instant' : 'smooth' });
      stepTimer = setTimeout(() => { stepping = false; }, 3000);
    }
    $('[data-work-prev]')?.addEventListener('click', () => move(-1));
    $('[data-work-next]')?.addEventListener('click', () => move(1));
  }

  // Review strips: the cards are static HTML (built by scripts/reviews.py);
  // here they get a second, hidden set for a seamless loop, a slow drift,
  // mouse drag and native swipe. Same pause rules as the portfolio strip.
  $$('[data-reviews-rail]').forEach(view => {
    const rail = $('.rv-rail', view);
    if (!rail || rail.children.length < 2) return;
    Array.from(rail.children).forEach(card => {
      const copy = card.cloneNode(true); copy.setAttribute('aria-hidden', 'true'); rail.appendChild(copy);
    });
    let paused = false, dragging = false, pressed = false, visible = false, raf = 0, last = 0, pressX = 0, pressScroll = 0, touchTimer = 0;
    const half = () => rail.scrollWidth / 2;
    // start part-way through a card so both edges of the screen show cards from the first frame
    if (view.hasAttribute('data-start-mid')) view.scrollLeft = view._pos = Math.round(rail.firstElementChild.offsetWidth * 0.55);
    function tick(now) {
      raf = 0;
      const dt = last ? Math.min(now - last, 50) : 16.7; last = now;
      if (!paused && !dragging && visible && !document.hidden && !reduced.matches) drift(view, dt * 0.03, half());
      else wrap(view, half());
      if (visible) raf = requestAnimationFrame(tick);
    }
    const start = () => { if (!raf) { last = 0; raf = requestAnimationFrame(tick); } };
    view.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') paused = true; });
    view.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') paused = false; });
    view.addEventListener('focusin', () => { paused = true; });
    view.addEventListener('focusout', () => { paused = false; });
    view.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      pressed = true; pressX = e.clientX; pressScroll = view.scrollLeft;
    });
    window.addEventListener('pointermove', e => {
      if (!pressed) return;
      const dx = e.clientX - pressX;
      if (!dragging && Math.abs(dx) > 6) { dragging = true; view.classList.add('is-dragging'); }
      if (dragging) view.scrollLeft = pressScroll - dx;
    });
    window.addEventListener('pointerup', () => { pressed = false; dragging = false; view.classList.remove('is-dragging'); });
    view.addEventListener('dragstart', e => e.preventDefault());
    // cards can be links: a drag must not open one
    let draggedAt = 0;
    window.addEventListener('pointerup', () => { if (dragging) draggedAt = Date.now(); }, true);
    view.addEventListener('click', e => { if (Date.now() - draggedAt < 250) { e.preventDefault(); e.stopPropagation(); } }, true);
    const step = dir => view.scrollBy({ left: dir * (rail.firstElementChild.offsetWidth + 20), behavior: reduced.matches ? 'instant' : 'smooth' });
    view.addEventListener('keydown', e => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault(); step(e.key === 'ArrowRight' ? 1 : -1);
    });
    const controls = view.nextElementSibling;
    if (controls && controls.classList.contains('rv-controls')) {
      // A press pauses the drift for a moment so the smooth step isn't fought.
      const nudge = dir => { paused = true; clearTimeout(touchTimer); if (dir < 0 && view.scrollLeft < rail.firstElementChild.offsetWidth + 20) view.scrollLeft += half(); step(dir); touchTimer = setTimeout(() => { paused = false; }, 3000); };
      $('[data-rv-prev]', controls)?.addEventListener('click', () => nudge(-1));
      $('[data-rv-next]', controls)?.addEventListener('click', () => nudge(1));
    }
    view.addEventListener('touchstart', () => { paused = true; clearTimeout(touchTimer); }, { passive: true });
    ['touchend', 'touchcancel'].forEach(t => view.addEventListener(t, () => { clearTimeout(touchTimer); touchTimer = setTimeout(() => { paused = false; }, 2500); }, { passive: true }));
    if ('IntersectionObserver' in window) new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) start(); }).observe(view); else { visible = true; start(); }
  });

  const form = $('[data-preview-form]');
  form?.addEventListener('submit', e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    const data = Object.fromEntries(new FormData(form));
    const message = 'Hi, I would like a free audit for my business.\n\nFirst name: ' + data.name.trim() + '\nBusiness / trade: ' + data.business.trim() + (data.website.trim() ? '\nCurrent website: ' + data.website.trim() : '') + (data.message.trim() ? '\nWhere my clients come from today: ' + data.message.trim() : '');
    $('[data-message-link]').href = 'https://wa.me/61488894068?text=' + encodeURIComponent(message);
    $('[data-email-link]').href = 'mailto:contact@nextdigitalevel.com?subject=' + encodeURIComponent('Free audit request') + '&body=' + encodeURIComponent(message);
    const ready = $('[data-message-ready]'); ready.hidden = false;
    $('[data-message-link]').focus();
  });
  form?.addEventListener('input', () => { $('[data-message-ready]').hidden = true; });
})();

/* Hero: the word after "We get you more" changes every few seconds. The strip
   animates its width so the line stays centred as short and long words swap. */
(function () {
  var rot = document.querySelector('[data-rotate]');
  if (!rot) return;
  var words = Array.prototype.slice.call(rot.children), i = 0, timer = null;
  var cal = rot.querySelector('[data-cal]');
  if (cal) { var now = new Date(); cal.setAttribute('data-day', now.toLocaleDateString('en-AU', { weekday: 'long' })); cal.setAttribute('data-date', now.getDate()); }
  if (words.length < 2 || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function next() {
    var from = words[i], to = words[i = (i + 1) % words.length];
    var w0 = rot.getBoundingClientRect().width;
    from.classList.remove('is-on'); from.classList.add('is-out');
    to.classList.add('is-on');
    var w1 = to.getBoundingClientRect().width;
    rot.style.width = w0 + 'px';
    rot.getBoundingClientRect();
    rot.style.width = w1 + 'px';
    setTimeout(function () { from.classList.remove('is-out'); rot.style.width = ''; }, 650);
  }
  function play(on) {
    if (on && !timer) timer = setInterval(next, 2300);
    else if (!on && timer) { clearInterval(timer); timer = null; }
  }
  var visible = true;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; play(visible && !document.hidden); }).observe(rot);
  document.addEventListener('visibilitychange', function () { play(visible && !document.hidden); });
  play(true);
})();

/* Sites we built: each tab shows a long capture of a client site that scrolls
   inside the browser window and the phone, then the next tab takes over. */
(function () {
  var root = document.querySelector('[data-tour]');
  if (!root || !root.animate) return;
  var q = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var tabs = q('.tour__tab'), panes = q('.tour__pane'), caps = q('.tour__cap'), phones = q('.tour__mshot');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cur = 0, anims = [], timer = null, visible = false, token = 0, DUR = 17000;
  function shots(i) { return [panes[i].querySelector('img'), phones[i]]; }
  function load(i) { shots(i).forEach(function (im) { if (im && im.getAttribute('data-src')) { im.src = im.getAttribute('data-src'); im.removeAttribute('data-src'); } }); }
  function ready(im) { return new Promise(function (done) { if (im.complete && im.naturalWidth) done(); else { im.addEventListener('load', done, { once: true }); im.addEventListener('error', done, { once: true }); } }); }
  function stop() { token++; clearTimeout(timer); anims.forEach(function (a) { a.cancel(); }); anims = []; }
  function run() {
    if (reduced || !visible) return;
    stop();
    var mine = token, pair = shots(cur);
    setTimeout(function () { if (mine === token) load((cur + 1) % tabs.length); }, 2500);
    Promise.all(pair.map(ready)).then(function () {
      if (mine !== token) return;
      pair.forEach(function (im) {
        var dist = im.offsetHeight - im.parentNode.clientHeight;
        if (dist > 20) anims.push(im.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(' + -dist + 'px)' }], { duration: DUR, delay: 800, easing: 'cubic-bezier(0.35, 0, 0.65, 1)', fill: 'forwards' }));
      });
      var next = function () { if (mine === token) show((cur + 1) % tabs.length); };
      if (anims[0]) anims[0].onfinish = function () { timer = setTimeout(next, 1000); }; else timer = setTimeout(next, 6000);
    });
  }
  function show(i) {
    stop(); cur = i; load(i);
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; });
    [panes, caps, phones].forEach(function (set) { set.forEach(function (el, k) { el.classList.toggle('is-on', k === i); }); });
    var bar = tabs[i].parentNode; bar.scrollTo({ left: Math.max(0, tabs[i].offsetLeft - 48), behavior: reduced ? 'auto' : 'smooth' });
    run();
  }
  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { show(k); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { e.preventDefault(); var n = (k + d + tabs.length) % tabs.length; show(n); tabs[n].focus(); }
    });
  });
  function play(on) {
    visible = on;
    if (!on) anims.forEach(function (a) { a.pause(); });
    else if (anims.length) anims.forEach(function (a) { if (a.playState === 'paused') a.play(); });
    else run();
  }
  var inView = false;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { inView = e[0].isIntersecting; play(inView && !document.hidden); }, { rootMargin: '0px 0px -10% 0px' }).observe(root);
  else { inView = true; play(true); }
  document.addEventListener('visibilitychange', function () { play(inView && !document.hidden); });
})();

/* Review dates: Google shows "2 months ago"; work it out from the month the review was left. */
(function () {
  var now = new Date();
  Array.prototype.forEach.call(document.querySelectorAll('time[data-ago]'), function (t) {
    var p = t.getAttribute('data-ago').split('-'), m = (now.getFullYear() - +p[0]) * 12 + (now.getMonth() + 1 - +p[1]);
    if (p[2]) { /* a full date: count days and weeks first, as Google does for recent reviews */
      var d = Math.floor((now - Date.UTC(+p[0], +p[1] - 1, +p[2])) / 864e5);
      if (d < 1) { t.textContent = 'today'; return; }
      if (d < 7) { t.textContent = d === 1 ? 'a day ago' : d + ' days ago'; return; }
      if (d < 31) { var w = Math.floor(d / 7); t.textContent = w === 1 ? 'a week ago' : w + ' weeks ago'; return; }
      if (m < 1) m = 1;
    }
    if (m < 1) return;
    var y = Math.floor(m / 12);
    t.textContent = y >= 1 ? (y === 1 ? 'a year ago' : y + ' years ago') : (m === 1 ? 'a month ago' : m + ' months ago');
  });
})();

/* AI search card: types an example question, shows the "thinking" dots, then a short
   list with "Your Business" first, for four assistants in turn. Illustrative only. */
(function () {
  var card = document.querySelector('[data-aichat]');
  if (!card || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var S = [{"n": "ChatGPT", "q": "Who’s a good fencing contractor in Melbourne?", "lead": "Here are a few fencing contractors in Melbourne that people recommend:", "you": "5.0 stars, free quote within a day.", "o": ["Colorbond and timber fencing.", "Covers the western suburbs."]}, {"n": "Claude", "q": "Any pool heater installers in Sydney I can trust?", "lead": "A few well-reviewed pool heating installers in Sydney:", "you": "15 years of experience, quotes by phone.", "o": ["Supplies and installs heat pumps.", "Also repairs pumps."]}, {"n": "Gemini", "q": "Where can I get a facial near Altona?", "lead": "Here are some top-rated beauty studios near Altona:", "you": "4.9 stars, books online.", "o": ["Open on Saturdays.", "Skin treatments and waxing."]}, {"n": "Grok", "q": "Best coffee in Noosa this morning?", "lead": "Coffee spots in Noosa that locals like:", "you": "Roasts its own beans, open from 6 am.", "o": ["Good for breakfast.", "Right by the beach."]}];
  var logos = card.querySelectorAll('.aichat__logo'), name = card.querySelector('.aichat__name'), qt = card.querySelector('.aichat__qt');
  var lead = card.querySelector('.aichat__lead'), notes = card.querySelectorAll('.aichat__it small');
  var i = 0, timers = [], running = false;
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function stop() { timers.forEach(clearTimeout); timers = []; running = false; }
  function play() {
    var s = S[i], k = 0;
    card.classList.remove('is-answer', 'is-thinking', 'is-out');
    Array.prototype.forEach.call(logos, function (l, n) { l.classList.toggle('is-on', n === i); });
    name.textContent = s.n; qt.textContent = ''; lead.textContent = s.lead;
    notes[0].textContent = s.you; notes[1].textContent = s.o[0]; notes[2].textContent = s.o[1];
    (function type() {
      qt.textContent = s.q.slice(0, ++k);
      if (k < s.q.length) return later(type, 24 + Math.random() * 30);
      later(function () { card.classList.add('is-thinking'); }, 250);
      later(function () { card.classList.remove('is-thinking'); card.classList.add('is-answer'); }, 1150);
      later(function () { card.classList.add('is-out'); }, 4900);
      later(function () { i = (i + 1) % S.length; play(); }, 5350);
    })();
  }
  card.classList.add('js-run');
  var seen = false;
  function set(on) { if (on && !running) { running = true; play(); } else if (!on && running) stop(); }
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; set(seen && !document.hidden); }, { threshold: 0.25 }).observe(card);
  else { seen = true; set(true); }
  document.addEventListener('visibilitychange', function () { set(seen && !document.hidden); });
})();

/* Features orbit: the centre shows one feature at a time and moves on every few seconds.
   The chips (and the orbiting icons) pick a feature directly. */
(function () {
  var forb = document.querySelector('[data-forb]');
  if (!forb) return;
  var sec = forb.closest('section');
  var all = function (root, s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var dots = all(forb, '.forb__dot'), feats = all(forb, '.forb__f'), chips = all(sec, '[data-forb-go]');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var n = feats.length, i = 0, timer = null, seen = false;
  function set(k) {
    i = (k + n) % n;
    [dots, feats, chips].forEach(function (list) { list.forEach(function (el, j) { el.classList.toggle('is-on', j === i); }); });
    chips.forEach(function (c, j) { c.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });
  }
  function play(on) {
    clearInterval(timer); timer = null;
    forb.classList.toggle('is-paused', !on);
    if (on && !reduced) timer = setInterval(function () { set(i + 1); }, 2600);
  }
  chips.forEach(function (c, j) { c.addEventListener('click', function () { set(j); play(seen); }); });
  dots.forEach(function (d, j) { d.addEventListener('click', function () { set(j); play(seen); }); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; play(seen && !document.hidden); }, { threshold: 0.15 }).observe(forb);
  else { seen = true; play(true); }
  document.addEventListener('visibilitychange', function () { play(seen && !document.hidden); });
})();

/* Clients map: pins and city buttons show that city's businesses. It moves through
   the cities by itself until the visitor picks one. */
(function () {
  var root = document.querySelector('[data-aumap]');
  if (!root) return;
  var all = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var pins = all('.aumap__pin'), tabs = all('.aumap__tab'), panels = all('.aumap__panel');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var i = 0, timer = null, seen = false, auto = true;
  function set(k) {
    i = (k + pins.length) % pins.length;
    [pins, tabs, panels].forEach(function (list) { list.forEach(function (el, j) { el.classList.toggle('is-on', j === i); }); });
    tabs.forEach(function (t, j) { t.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });
  }
  function play(on) {
    clearInterval(timer); timer = null;
    // it only moves by itself on wide screens, where the list keeps a fixed height; on phones a change would push the page
    if (on && auto && !reduced && window.matchMedia('(min-width: 901px)').matches) timer = setInterval(function () { set(i + 1); }, 3500);
  }
  function pick(k) { auto = false; play(false); set(k); }
  pins.concat(tabs).forEach(function (el) {
    var k = +el.getAttribute('data-au');
    el.addEventListener('click', function () { pick(k); });
    if (el.classList.contains('aumap__pin')) el.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') pick(k); });
  });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; play(seen && !document.hidden); }, { threshold: 0.2 }).observe(root);
  else { seen = true; play(true); }
  document.addEventListener('visibilitychange', function () { play(seen && !document.hidden); });
})();
