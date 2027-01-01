#!/usr/bin/env python3
"""Checks for nextdigitalevel.com (English, Australian market, website built before payment).
Run from the repo root: python3 scripts/check-site.py"""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
CORE = ["index.html", "reviews.html", "privacy.html", "404.html"]
import importlib.util

_spec = importlib.util.spec_from_file_location("build_au_pages", ROOT / "scripts" / "build-au-pages.py")
GEN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(GEN)
GEN.load_content()
# every indexable Australian page, from the generator's own list (so new pages are checked as soon as they exist)
INDEXABLE = [GEN.rel_for(p) for p in GEN.site_paths() if not p.startswith("/us/")]
SERVICE_PAGES = {"website-design.html", "website-cost-australia.html"} | {
    GEN.rel_for(p) for p, sp in GEN.SPECS.items() if sp["type"] in ("industry", "location")
}
ARTICLE_PAGES = {GEN.rel_for(p) for p, sp in GEN.SPECS.items() if sp["type"] == "guide"}
FORBIDDEN = re.compile(
    r"free audit|Request (my|a) (free )?audit|Google Ads|Meta ads|guaranteed|exclusive (calls|enquir)|ad budget|lead generation|"
    r"Création de site|Suisse romande|nextdigitallevel|CHF|no public price list|does not publish a fixed price list|there is no price list",
    re.I,
)
errors = []


def local_exists(ref: str) -> bool:
    p = ref.rstrip("/") or "/index.html"
    cands = [ROOT / p.lstrip("/"), ROOT / (p.lstrip("/") + ".html"), ROOT / p.lstrip("/") / "index.html"]
    return any(c.exists() for c in cands)


for name in INDEXABLE:
    path = ROOT / name
    if not path.exists():
        errors.append(f"{name}: missing")
        continue
    s = path.read_text()
    if 'lang="en-AU"' not in s:
        errors.append(f"{name}: not lang en-AU")
    if len(re.findall(r"<h1[\s>]", s)) != 1:
        errors.append(f"{name}: needs exactly one h1")
    if 'content="index, follow' not in s and name != "privacy.html":
        if name != "privacy.html":
            errors.append(f"{name}: missing index, follow")
    if name == "privacy.html" and "index, follow" not in s:
        errors.append(f"{name}: missing index, follow")
    if re.search(r'<meta name="robots" content="[^"]*noindex', s):
        errors.append(f"{name}: stray noindex")
    visible = re.sub(r'<script(?! type="application/ld).*?</script>|<style.*?</style>', "", s, flags=re.S)
    visible = re.sub(r"<blockquote.*?</blockquote>", "", visible, flags=re.S)
    # the owner's own features list (2026-12-23) names his ads services; the old-offer wording stays banned everywhere else
    visible = re.sub(r"<!-- features:owner -->.*?<!-- /features:owner -->", "", visible, flags=re.S)
    for m in FORBIDDEN.finditer(visible):
        errors.append(f'{name}: forbidden wording "{m.group(0)}"')
    if "+61 488 894 068" not in s:
        errors.append(f"{name}: Australian number missing")
    if "wa.me/41" in s or "+41 76" in s:
        errors.append(f"{name}: Swiss number on the English site")
    if 'rel="canonical"' not in s:
        errors.append(f"{name}: missing canonical")
    if 'og:locale" content="en_AU"' not in s:
        errors.append(f"{name}: missing og:locale en_AU")
    for ref in re.findall(r'(?:href|src)="(/[^"#?]*)', s):
        if not local_exists(ref):
            errors.append(f"{name}: broken local link {ref}")
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S):
        try:
            json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"{name}: invalid JSON-LD ({exc})")
    if name != "index.html" and "BreadcrumbList" not in s:
        errors.append(f"{name}: missing BreadcrumbList")
    if name.startswith("work/") and "CreativeWork" not in s:
        errors.append(f"{name}: missing CreativeWork")
    if name in SERVICE_PAGES and '"@type":"Service"' not in s and '"@type": "Service"' not in s:
        errors.append(f"{name}: missing Service schema")
    if name in ARTICLE_PAGES and '"@type":"Article"' not in s:
        errors.append(f"{name}: missing Article schema")
    for ref in re.findall(r'href="(/work/[a-z0-9-]+)"', s):
        errors.append(f"{name}: {ref} redirects, link to {ref}/")

# 404 stays noindex
s404 = (ROOT / "404.html").read_text()
if "noindex" not in s404:
    errors.append("404.html: should stay noindex")
if "+61 488 894 068" not in s404:
    errors.append("404.html: Australian number missing")

for p in ROOT.glob("*.html"):
    if p.name in INDEXABLE or p.name == "404.html":
        continue
    t = p.read_text()
    if p.name == "websites.html":
        if "/website-design" not in t or "noindex" not in t:
            errors.append("websites.html: should redirect to /website-design")
        continue
    if p.name.startswith("openai-business-profile-") and p.name.endswith(".html"):
        continue
    if "noindex" not in t or "location.replace" not in t:
        errors.append(f"{p.name}: should be a noindex redirect stub")

# restored pages must not remain stubs
for name in [
    "tradie-websites.html",
    "beauty-salon-websites.html",
    "ndis-provider-websites.html",
    "website-cost-australia.html",
    "web-design-melbourne.html",
]:
    t = (ROOT / name).read_text()
    if "location.replace('/')" in t or 'location.replace("/")' in t:
        errors.append(f"{name}: still a homepage redirect stub")

# US page (/us/): its own market, must never send visitors to the Australian site
for name in ["us/index.html", "us/privacy.html"]:
    s = (ROOT / name).read_text()
    if '<html lang="en-US"' not in s:
        errors.append(f"{name}: not lang en-US")
    if len(re.findall(r"<h1[\s>]", s)) != 1:
        errors.append(f"{name}: needs exactly one h1")
    if re.search(r"\+61|wa\.me|\+41", s):
        errors.append(f"{name}: non-US phone or WhatsApp")
    for ref in re.findall(r'<a [^>]*href="([^"]*)"', s):
        if ref.startswith("/") or re.match(r"https?://(www\.)?nextdigitalevel\.com(/(?!us/)|/?$)", ref):
            errors.append(f"{name}: links to the main site ({ref})")
        elif not re.match(r"(https?:|mailto:|tel:|sms:|#|\[)", ref):
            if not (ROOT / "us" / ref.split("#")[0]).exists():
                errors.append(f"{name}: broken link {ref}")
    if "location.replace" in s:
        errors.append(f"{name}: must not redirect")

for name in CORE:
    text = (ROOT / name).read_text()
    if 'location.replace("/us/")' not in text:
        errors.append(f"{name}: US time-zone redirect missing")
    if "navigator.webdriver" not in text or "inspection" not in text or "facebookexternalhit" not in text:
        errors.append(f"{name}: US time-zone redirect must skip crawlers, inspection tools and headless browsers")

home = (ROOT / "index.html").read_text()
if 'hreflang="en-AU"' not in home or 'hreflang="en-US"' not in home:
    errors.append("index.html: hreflang pairing missing")
if "<title>Small business web design Australia | Built before you pay</title>" not in home:
    errors.append("index.html: homepage title changed")
if "Web design for Australian small businesses" not in home:
    errors.append("index.html: homepage H1 kicker missing")

# sitemap
try:
    tree = ET.parse(ROOT / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in tree.findall("sm:url/sm:loc", ns)]
    lastmods = [el.text for el in tree.findall("sm:url/sm:lastmod", ns)]
    import datetime
    today = datetime.date.today().isoformat()
    if any(not re.fullmatch(r"\d{4}-\d\d-\d\d", d or "") or d > today for d in lastmods):
        errors.append("sitemap.xml: lastmod must be a real date, not in the future")
    for loc in locs:
        if re.fullmatch(r"https://nextdigitalevel\.com/work/[a-z0-9-]+", loc):
            errors.append(f"sitemap.xml: {loc} redirects, list it with the trailing slash")
    needed = [
        "https://nextdigitalevel.com/",
        "https://nextdigitalevel.com/reviews",
        "https://nextdigitalevel.com/privacy",
        "https://nextdigitalevel.com/us/",
        "https://nextdigitalevel.com/website-design",
        "https://nextdigitalevel.com/about",
    ]
    for loc in needed:
        if loc not in locs:
            errors.append(f"sitemap.xml: missing {loc}")
    if "https://nextdigitalevel.com/us/privacy" in locs:
        errors.append("sitemap.xml: /us/privacy is noindex and must not be listed")
    for loc in locs:
        path = loc.replace("https://nextdigitalevel.com", "") or "/"
        rel = GEN.rel_for(path) if path != "/" else "index.html"
        page = ROOT / rel
        if page.is_file() and re.search(r'<meta name="robots" content="[^"]*noindex', page.read_text()):
            errors.append(f"sitemap.xml: {loc} is noindex")
    if len(locs) < 30:
        errors.append(f"sitemap.xml: expected the full AU set, found {len(locs)}")
except ET.ParseError as exc:
    errors.append(f"sitemap.xml: invalid XML ({exc})")

if (ROOT / "CNAME").read_text().strip() != "nextdigitalevel.com":
    errors.append("CNAME changed")

robots = (ROOT / "robots.txt").read_text()
for bot in [
    "Googlebot",
    "Bingbot",
    "OAI-SearchBot",
    "GPTBot",
    "ChatGPT-User",
    "PerplexityBot",
    "ClaudeBot",
    "Google-Extended",
]:
    if f"User-agent: {bot}" not in robots:
        errors.append(f"robots.txt: missing User-agent {bot}")
if "Sitemap: https://nextdigitalevel.com/sitemap.xml" not in robots:
    errors.append("robots.txt: missing Sitemap")
if "Allow: /" not in robots:
    errors.append("robots.txt: missing Allow")

llms = (ROOT / "llms.txt").read_text()
for needle in [
    "$500 AUD",
    "https://nextdigitalevel.com/",
    "contact@nextdigitalevel.com",
    "+61 488 894 068",
    "https://wa.me/61488894068",
    "West Melbourne VIC 3003",
    "/website-cost-australia",
    "/work/greenedge-fencing",
]:
    if needle not in llms:
        errors.append(f"llms.txt: missing {needle}")

for name in ["index.html", "website-design.html", "website-cost-australia.html"]:
    if "$500 AUD" not in (ROOT / name).read_text():
        errors.append(f"{name}: missing $500 AUD general price")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(
    f"PASS: {len(INDEXABLE)} indexable AU pages, sitemap and local links resolve; /us/ clean; remaining stubs intact."
)
