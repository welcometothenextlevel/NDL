"""Checks for the static French site (GitHub Pages).

    python3 scripts/check-site.py

Real pages: index.html, mentions-legales.html, confidentialite.html, 404.html.
Every other root page is a redirect stub to the home page. owner/ (unlisted)
and au/ are left as they are.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re, json

ROOT = Path(__file__).resolve().parent.parent
REAL = ['index.html', 'mentions-legales.html', 'confidentialite.html', '404.html']
FORBIDDEN = r'Google Ads|Meta Ads|publicité Meta|\bAustrali|lead gen|génération de leads|volume garanti|garanti chaque mois|société suisse|entreprise suisse|\bCHF\s*\d|\d\s*CHF|nextdigitallevel'


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.h1, self.lang, self.text, self._skip = set(), [], 0, None, [], 0
        self.ld = False; self.buf = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang')
        if a.get('id'):
            assert a['id'] not in self.ids, f'duplicate id {a["id"]}'
            self.ids.add(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'img': assert a.get('alt') is not None, f'image without alt: {a.get("src")}'
        for k in ('href', 'src'):
            if a.get(k) and tag != 'base': self.links.append(a[k])
        if tag in ('script', 'style'): self._skip += 1
        if tag == 'script' and a.get('type') == 'application/ld+json': self.ld, self.buf = True, ''

    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self._skip -= 1
        if tag == 'script' and self.ld: json.loads(self.buf); self.ld = False

    def handle_data(self, d):
        if self.ld: self.buf += d
        elif not self._skip: self.text.append(d)


pages = {}
for name in REAL:
    p = ROOT / name; src = p.read_text(); pg = Page(); pg.feed(src)
    text = ' '.join(pg.text)
    assert pg.lang == 'fr', f'{name}: lang must be fr'
    assert pg.h1 == 1, f'{name}: expected one h1, found {pg.h1}'
    assert not re.search(FORBIDDEN, src, re.I), f'{name}: forbidden wording {re.search(FORBIDDEN, src, re.I).group(0)!r}'
    assert not re.search('[–—]', text), f'{name}: dash in the text'
    for tok in ('<title>', 'name="description"', 'rel="canonical"', 'property="og:title"'):
        assert tok in src, f'{name}: missing {tok}'
    for link in pg.links:
        u = urlsplit(link)
        if u.scheme == 'tel': assert link == 'tel:+41762632817', f'{name}: phone {link}'
        if u.netloc == 'wa.me': assert u.path == '/41762632817', f'{name}: WhatsApp {link}'
        if u.scheme == 'mailto': assert link == 'mailto:contact@nextdigitalevel.com', f'{name}: email {link}'
        if u.scheme or u.netloc: continue
        if name != '404.html': assert not link.startswith('/'), f'{name}: absolute path {link} (use relative paths)'
        target = (ROOT / u.path) if u.path else p
        if target.is_dir(): target = target / 'index.html'
        # images/amin.jpg is added by the owner; until then the page shows a monogram
        assert target.exists() or u.path == 'images/amin.jpg', f'{name}: missing {link}'
        if u.fragment and target.name in REAL:
            other = pages.get(target.name)
            if target == p: assert unquote(u.fragment) in pg.ids, f'{name}: missing #{u.fragment}'
    pages[name] = pg

# fragments pointing at the home page
home_ids = pages['index.html'].ids
for name in REAL:
    for link in pages[name].links:
        u = urlsplit(link)
        if u.path in ('index.html', './', '') and u.fragment and not u.scheme: assert u.fragment in home_ids, f'{name}: missing index.html#{u.fragment}'

stubs = [f for f in ROOT.glob('*.html') if f.name not in REAL]
for f in stubs:
    s = f.read_text(); assert 'http-equiv="refresh"' in s and 'noindex' in s, f'{f.name}: should be a redirect stub'
assert (ROOT / 'CNAME').read_text().strip() == 'nextdigitalevel.com', 'CNAME changed'
print(f'PASS: {len(REAL)} pages, {len(stubs)} redirect stubs; French, one h1, relative paths, links, contacts, forbidden wording, dashes.')
