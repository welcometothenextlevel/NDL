/* Next Digital Level · site romand: menu, header state, scroll reveals,
   client logo band, photo fallback. No library. */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- mobile menu ---------- */
  const burger = $('[data-burger]'), menu = $('[data-menu]');
  function setMenu(open) {
    if (!burger || !menu) return;
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    menu.hidden = !open;
    document.body.classList.toggle('is-locked', open);
  }
  burger?.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  $$('a', menu || document.createElement('div')).forEach(a => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && burger?.getAttribute('aria-expanded') === 'true') { setMenu(false); burger.focus(); } });
  window.matchMedia('(min-width: 1024px)').addEventListener('change', e => { if (e.matches) setMenu(false); });

  /* ---------- header border once the page scrolls; floating WhatsApp hides over the final call to action ---------- */
  const header = $('[data-header]'), wa = $('.wa-float'), cta = $('.cta');
  let ctaVisible = false;
  const onScroll = () => {
    header?.classList.toggle('is-scrolled', window.scrollY > 8);
    wa?.classList.toggle('is-hidden', ctaVisible);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (cta && 'IntersectionObserver' in window) new IntersectionObserver(en => { ctaVisible = en[0].isIntersecting; onScroll(); }).observe(cta);

  /* ---------- reveals: threshold 0 so tall blocks never stay hidden ---------- */
  const reveal = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !still.matches) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }), { threshold: 0, rootMargin: '0px 0px -6% 0px' });
    reveal.forEach(el => io.observe(el));
  } else reveal.forEach(el => el.classList.add('is-in'));

  /* ---------- client logo band ----------
     The <li> list in the HTML is the source: the script repeats it until it is
     wider than the screen, then doubles that set so a -50% translate loops
     with no jump. Reduced motion keeps the plain list, wrapped. */
  const marquee = $('[data-marquee]'), track = $('[data-marquee-track]');
  if (marquee && track) {
    const originals = $$('li', track).map(li => li.cloneNode(true));
    const SPEED = 36; // px per second
    let built = 0;
    function build() {
      if (still.matches || !originals.length) { marquee.classList.remove('is-running'); track.replaceChildren(...originals.map(li => li.cloneNode(true))); return; }
      const w = window.innerWidth;
      if (w === built) return;
      built = w;
      track.replaceChildren(...originals.map(li => li.cloneNode(true)));
      marquee.classList.add('is-running');
      let guard = 0;
      while (track.scrollWidth < w + 200 && guard++ < 40) originals.forEach(li => track.appendChild(li.cloneNode(true)));
      const half = Array.from(track.children);
      half.forEach(li => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.querySelector('img')?.setAttribute('alt', ''); track.appendChild(c); });
      $$('li', track).forEach((li, i) => { if (i >= originals.length) { li.setAttribute('aria-hidden', 'true'); li.querySelector('img')?.setAttribute('alt', ''); } });
      track.style.setProperty('--dur', (track.scrollWidth / 2 / SPEED).toFixed(1) + 's');
    }
    const imgs = $$('img', track);
    Promise.all(imgs.map(i => i.complete ? 0 : new Promise(r => { i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); }))).then(build);
    let t = 0;
    window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 200); });
    still.addEventListener?.('change', () => { built = 0; build(); });
  }

  /* ---------- portrait: show the monogram until images/amin.jpg exists ---------- */
  $$('[data-photo]').forEach(fig => {
    const img = $('img', fig);
    if (!img) return;
    const miss = () => fig.classList.add('is-missing');
    if (img.complete && !img.naturalWidth) miss(); else img.addEventListener('error', miss, { once: true });
  });
})();
