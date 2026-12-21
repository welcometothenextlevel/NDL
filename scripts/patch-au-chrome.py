#!/usr/bin/env python3
"""Update shared chrome on the existing Australian pages."""
from pathlib import Path
import importlib.util
import re

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_au_pages", ROOT / "scripts" / "build-au-pages.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

PAGES = ["index.html", "reviews.html", "privacy.html", "404.html"]
NAV = """<div class="nav__links"><a class="nav__link" href="/website-design">Website design</a><a class="nav__link" href="/#work">Our work</a><a class="nav__link" href="/website-cost-australia">Pricing</a><a class="nav__link" href="/reviews">Reviews</a><a class="nav__link" href="/about">About</a><a class="nav__link" href="/#faq">FAQ</a>
</div>"""
DRAWER = """<div class="drawer" id="drawer" inert="">
<a class="drawer__link" href="/website-design"><span>01</span> Website design</a><a class="drawer__link" href="/#work"><span>02</span> Our work</a><a class="drawer__link" href="/website-cost-australia"><span>03</span> Pricing</a><a class="drawer__link" href="/reviews"><span>04</span> Reviews</a><a class="drawer__link" href="/about"><span>05</span> About</a><a class="drawer__link" href="/tradie-websites"><span>06</span> Tradies</a><a class="drawer__link" href="/web-design-melbourne"><span>07</span> Melbourne</a><a class="drawer__link" href="/#faq"><span>08</span> FAQ</a>
<div class="drawer__foot">"""

TRUST = """
<!-- ═══════════ AUSTRALIAN TRUST ═══════════ -->
<section class="section trust-au" id="australia">
<div class="container">
<div class="sec-head reveal">
<span class="eyebrow">/ Across Australia</span>
<h2 class="t-display-lg">Real Australian clients.<br><em>Built before you pay.</em></h2>
<p class="t-body-lg">Live websites for small businesses in Melbourne, Sydney, the Gold Coast, Noosa, Albury and beyond. You see your own site first, then pay once only if you love it.</p>
</div>
<div class="trust-au__grid stagger">
<a class="trust-au__card" href="/work/chars-beauty-room"><b>Char’s Beauty Room</b><span>Beauty studio · Altona Meadows, Melbourne</span></a>
<a class="trust-au__card" href="/work/greenedge-fencing"><b>Greenedge Fencing</b><span>Fencing & landscaping · Tarneit and Epping</span></a>
<a class="trust-au__card" href="/work/care-united-group"><b>Care United Group</b><span>NDIS provider · Auburn, Sydney</span></a>
<a class="trust-au__card" href="/work/ej-carpet-cleaning"><b>E&amp;J Carpet Cleaning</b><span>Carpet cleaning · Liverpool &amp; Fairfield</span></a>
<a class="trust-au__card" href="/work/trident-cross-marine"><b>Trident Cross Marine</b><span>Boat detailing · Gold Coast</span></a>
<a class="trust-au__card" href="/work/noosa-food-and-coffee"><b>Noosa Food &amp; Coffee Co</b><span>Coffee &amp; honey · Noosa, QLD</span></a>
<a class="trust-au__card" href="/work/immaculate-pool-services"><b>Immaculate Pool Services</b><span>Pool heating · Cobbitty, NSW</span></a>
<a class="trust-au__card" href="/work/talofa-support-services"><b>Talofa Support Services</b><span>NDIS services · Melbourne</span></a>
</div>
<div class="trust-au__links">
<a href="/website-design">Website design</a>
<a href="/website-cost-australia">Website cost in Australia</a>
<a href="/tradie-websites">Tradie websites</a>
<a href="/beauty-salon-websites">Beauty salons</a>
<a href="/ndis-provider-websites">NDIS providers</a>
<a href="/cafe-hospitality-websites">Cafés &amp; hospitality</a>
<a href="/cleaning-business-websites">Cleaning businesses</a>
<a href="/web-design-melbourne">Melbourne</a>
<a href="/web-design-sydney">Sydney</a>
<a href="/web-design-gold-coast">Gold Coast</a>
<a href="/about">About the studio</a>
</div>
</div>
</section>
"""


def patch(name: str) -> None:
    path = ROOT / name
    s = path.read_text(encoding="utf-8")
    s = s.replace('href="/css/style.css?v=20261207"', 'href="/css/style.css?v=20261221"')
    s = s.replace('href="/css/animations.css?v=20261207"', 'href="/css/animations.css?v=20261221"')
    s = s.replace('href="/css/motion.css?v=20261207"', 'href="/css/motion.css?v=20261221"')
    s = s.replace('href="/css/v4.css?v=20261207"', 'href="/css/v4.css?v=20261221"')
    if "pages.css" not in s:
        s = s.replace(
            f'href="/css/v4.css?v=20261221">',
            f'href="/css/v4.css?v=20261221">\n<link rel="stylesheet" href="/css/pages.css?v=20261221">',
        )
    s = s.replace('src="/js/i18n.js?v=20261207"', 'src="/js/i18n.js?v=20261221"')
    s = s.replace('src="/js/motion.js?v=20261207"', 'src="/js/motion.js?v=20261221"')
    s = re.sub(r'<div class="nav__links">.*?</div>', NAV, s, count=1, flags=re.S)
    s = re.sub(
        r'<div class="drawer" id="drawer" inert="">.*?<div class="drawer__foot">',
        DRAWER,
        s,
        count=1,
        flags=re.S,
    )
    s = re.sub(
        r'<footer class="site-footer">.*?</footer>\s*<div class="mobile-contact".*?</div>',
        mod.chrome_footer(),
        s,
        count=1,
        flags=re.S,
    )
    if name == "index.html":
        s = s.replace(
            '<p><a href="https://charsbeautyroom.com.au/">Char’s Beauty Room</a> · <a href="https://talofasupportservices.com.au/">Talofa Support Services</a> · <a href="https://immaculatepoolservices.com.au/">Immaculate Pool Services</a> · <a href="https://greenedgefencing.com.au/">Greenedge Fencing &amp; Landscaping</a> · <a href="https://ej-carpetcleaning.com/">E&amp;J Carpet Cleaning</a></p>',
            '<p><a href="/work/chars-beauty-room">Char’s Beauty Room</a> · <a href="/work/talofa-support-services">Talofa Support Services</a> · <a href="/work/immaculate-pool-services">Immaculate Pool Services</a> · <a href="/work/greenedge-fencing">Greenedge Fencing &amp; Landscaping</a> · <a href="/work/ej-carpet-cleaning">E&amp;J Carpet Cleaning</a></p>',
        )
        if 'id="australia"' not in s:
            s = s.replace("<!-- ═══════════ REVIEWS ═══════════ -->", TRUST + "\n<!-- ═══════════ REVIEWS ═══════════ -->")
        s = s.replace('href="/#studio">About</a>', 'href="/about">About</a>')
        pass
    if name in ("reviews.html", "privacy.html") and "BreadcrumbList" not in s:
        crumb_name = "Google reviews" if name == "reviews.html" else "Privacy policy"
        crumb_path = "/reviews" if name == "reviews.html" else "/privacy"
        ld = (
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
            '{"@type":"ListItem","position":1,"name":"Home","item":"https://nextdigitalevel.com/"},'
            f'{{"@type":"ListItem","position":2,"name":"{crumb_name}","item":"https://nextdigitalevel.com{crumb_path}"}}'
            "]}</script>\n"
        )
        s = s.replace('<script src="/js/i18n.js', ld + '<script src="/js/i18n.js', 1)
    path.write_text(s, encoding="utf-8")
    print("patched", name)


if __name__ == "__main__":
    for page in PAGES:
        patch(page)
