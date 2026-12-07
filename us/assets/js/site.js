/* Next Digital Level US: menu, reveals, reviews toggle, preview form. */
(function () {
  'use strict';

  // ---- Settings the owner fills in ----
  // Formspree endpoint, e.g. "https://formspree.io/f/abcdwxyz". Set it in index.html:
  // <form id="preview-form" action="...">. Until then the form opens an email instead.
  // Calendly link, e.g. "https://calendly.com/your-name/10min". Empty keeps the email link.
  var CALENDLY_LINK = '';
  var FALLBACK_EMAIL = 'contact@nextdigitalevel.com';

  var root = document.documentElement;

  // Mobile menu
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  var header = document.querySelector('.header');
  function setMenu(open) {
    root.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (open) root.style.setProperty('--menu-top', header.getBoundingClientRect().bottom + 'px');
  }
  if (burger && nav) {
    burger.addEventListener('click', function () { setMenu(!root.classList.contains('menu-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && root.classList.contains('menu-open')) { setMenu(false); burger.focus(); }
    });
    window.matchMedia('(min-width: 901px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });
  }

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Work: show all on mobile
  var moreWork = document.querySelector('.more-work');
  var workList = document.getElementById('work-list');
  if (moreWork && workList) {
    moreWork.setAttribute('aria-expanded', 'false');
    moreWork.addEventListener('click', function () {
      workList.classList.add('all');
      moreWork.setAttribute('aria-expanded', 'true');
      var fifth = workList.children[4];
      if (fifth) fifth.focus({ preventScroll: true });
    });
  }

  // Reviews: show all on mobile
  var more = document.querySelector('.more-reviews');
  var list = document.getElementById('review-list');
  if (more && list) {
    more.setAttribute('aria-expanded', 'false');
    more.addEventListener('click', function () {
      list.classList.add('all');
      more.setAttribute('aria-expanded', 'true');
      var fifth = list.children[4];
      if (fifth) { fifth.setAttribute('tabindex', '-1'); fifth.focus({ preventScroll: true }); }
    });
  }

  // Calendly link
  if (CALENDLY_LINK) {
    document.querySelectorAll('[data-calendly]').forEach(function (a) {
      a.href = CALENDLY_LINK; a.target = '_blank'; a.rel = 'noopener';
    });
  }

  // Preview form
  var form = document.getElementById('preview-form');
  if (!form) return;
  var err = document.getElementById('form-error');
  var ok = document.getElementById('form-success');
  var btn = form.querySelector('button[type="submit"]');
  var btnHTML = btn.innerHTML;

  function showError(msg) { err.textContent = msg; err.classList.add('show'); }
  function done() {
    form.hidden = true;
    ok.classList.add('show');
    ok.focus();
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    err.classList.remove('show');
    if (!form.checkValidity()) {
      var bad = form.querySelector(':invalid');
      var label = bad && form.querySelector('label[for="' + bad.id + '"]');
      showError('Please fill in ' + (label ? label.firstChild.textContent.trim().toLowerCase() : 'the required fields') + (bad && bad.type === 'email' && bad.value ? ' with a valid email address' : '') + '.');
      if (bad) bad.focus();
      return;
    }
    if (form._gotcha && form._gotcha.value) { done(); return; }

    var endpoint = form.getAttribute('action') || '';
    var data = new FormData(form);

    if (!/^https:\/\//.test(endpoint)) {
      // No form service connected yet: hand the request to the visitor's email app.
      var lines = [];
      data.forEach(function (v, k) { if (k.charAt(0) !== '_' && v) lines.push(k.replace(/_/g, ' ') + ': ' + v); });
      window.location.href = 'mailto:' + FALLBACK_EMAIL + '?subject=' + encodeURIComponent('Free preview request: ' + data.get('business')) + '&body=' + encodeURIComponent(lines.join('\n'));
      done();
      return;
    }

    btn.disabled = true;
    btn.textContent = 'Sending…';
    fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); done(); })
      .catch(function () {
        showError('Something went wrong sending the form. Please try again, or email ' + FALLBACK_EMAIL + '.');
      })
      .finally(function () { btn.disabled = false; btn.innerHTML = btnHTML; });
  });
})();
