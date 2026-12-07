#!/usr/bin/env python3
"""Checks for nextdigitalevel.com (English, Australian market, website built before payment).
Run from the repo root: python3 scripts/check-site.py"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'reviews.html', 'privacy.html', '404.html']
# wording from the old Google Ads offer and the French site must not come back
FORBIDDEN = re.compile(r'free audit|Request (my|a) (free )?audit|Google Ads|Meta ads|guaranteed|exclusive (calls|enquir)|ad budget|lead generation|'
                       r'Création de site|Suisse romande|nextdigitallevel|\$\s?\d|AUD\s?\d|CHF', re.I)
errors = []
for name in PAGES:
    s = (ROOT / name).read_text()
    if not re.search(r'<html lang="en', s): errors.append(f'{name}: not lang en')
    if len(re.findall(r'<h1[\s>]', s)) != 1: errors.append(f'{name}: needs exactly one h1')
    visible = re.sub(r'<script(?! type="application/ld).*?</script>|<style.*?</style>', '', s, flags=re.S)
    visible = re.sub(r'<blockquote.*?</blockquote>', '', visible, flags=re.S)  # client reviews are quoted as written
    for m in FORBIDDEN.finditer(visible):
        errors.append(f'{name}: forbidden wording "{m.group(0)}"')
    if '+61 488 894 068' not in s: errors.append(f'{name}: Australian number missing')
    if 'wa.me/41' in s or '+41 76' in s: errors.append(f'{name}: Swiss number on the English site')
    for ref in re.findall(r'(?:href|src)="(/[^"#?]*)', s):
        p = ref.rstrip('/') or '/index.html'
        cands = [ROOT / p.lstrip('/'), ROOT / (p.lstrip('/') + '.html'), ROOT / p.lstrip('/') / 'index.html']
        if not any(c.exists() for c in cands): errors.append(f'{name}: broken local link {ref}')
for p in ROOT.glob('*.html'):
    if p.name in PAGES: continue
    t = p.read_text()
    if 'noindex' not in t or 'location.replace' not in t: errors.append(f'{p.name}: should be a noindex redirect stub')
# US page (/us/): its own market, must never send visitors to the Australian site
for name in ['us/index.html', 'us/privacy.html']:
    s = (ROOT / name).read_text()
    if '<html lang="en-US"' not in s: errors.append(f'{name}: not lang en-US')
    if len(re.findall(r'<h1[\s>]', s)) != 1: errors.append(f'{name}: needs exactly one h1')
    if re.search(r'\+61|wa\.me|\+41', s): errors.append(f'{name}: non-US phone or WhatsApp')
    for ref in re.findall(r'<a [^>]*href="([^"]*)"', s):
        if ref.startswith('/') or re.match(r'https?://(www\.)?nextdigitalevel\.com(/(?!us/)|/?$)', ref):
            errors.append(f'{name}: links to the main site ({ref})')
        elif not re.match(r'(https?:|mailto:|tel:|sms:|#|\[)', ref):
            if not (ROOT / 'us' / ref.split('#')[0]).exists(): errors.append(f'{name}: broken link {ref}')
    if 'location.replace' in s: errors.append(f'{name}: must not redirect')
for name in PAGES:
    if 'location.replace("/us/")' not in (ROOT / name).read_text(): errors.append(f'{name}: US time-zone redirect missing')
if (ROOT / 'CNAME').read_text().strip() != 'nextdigitalevel.com': errors.append('CNAME changed')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'PASS: {len(PAGES)} pages in English, Australian number, no old-offer wording, local links resolve; /us/ clean; {len(list(ROOT.glob("*.html"))) - len(PAGES)} redirect stubs.')
