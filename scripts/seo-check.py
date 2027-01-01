#!/usr/bin/env python3
"""Content checks for the long-form pages of nextdigitalevel.com.

    python3 scripts/seo-check.py              check every content file, then the built site as a whole
    python3 scripts/seo-check.py FILE [...]   check single content files (drafts outside scripts/content are fine)
    python3 scripts/seo-check.py --report     print the page table (address, title, H1, words)

Errors make the script exit with 1. Warnings are things to read and judge.
"""
import html
import importlib.util
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
spec_ = importlib.util.spec_from_file_location("build_au_pages", ROOT / "scripts" / "build-au-pages.py")
B = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(B)

WORDS = {"industry": (700, 1000), "location": (700, 1000), "case": (350, 500), "guide": (1200, 1800), "cost": (1800, 2200)}
FAQS = {"industry": (5, 6), "location": (5, 6), "guide": (3, 6), "cost": (8, 8)}
REQUIRED = {
    "industry": ["path", "title", "description", "eyebrow", "crumb", "h1", "lead", "sections", "faqs", "cta"],
    "location": ["path", "title", "description", "eyebrow", "crumb", "h1", "lead", "areas", "sections", "faqs", "cta"],
    "case": ["slug", "title", "description", "lead", "business", "needed", "built", "live", "cta"],
    "guide": ["path", "title", "description", "crumb", "h1", "answer", "published", "card", "sections", "faqs", "sources", "cta"],
    "cost": ["path", "title", "description", "crumb", "h1", "answer", "published", "sections", "faqs", "sources", "cta"],
    "hub": ["path", "title", "description", "eyebrow", "crumb", "h1", "lead", "groups", "cta"],
}
# The real clients each page is built around (the brief). A page must show every one of them.
CLIENTS_FOR = {
    "/tradie-websites": ["greenedge-fencing", "immaculate-pool-services", "trident-cross-marine", "just-quality-lawn-care"],
    "/beauty-salon-websites": ["genesis-beauty-lounge", "chars-beauty-room", "jolly-nail-printing", "mama-africa-beauty"],
    "/ndis-provider-websites": ["care-united-group", "talofa-support-services"],
    "/cafe-hospitality-websites": ["noosa-food-and-coffee"],
    "/cleaning-business-websites": ["ej-carpet-cleaning"],
    "/web-design-melbourne": ["genesis-beauty-lounge", "chars-beauty-room", "jolly-nail-printing", "greenedge-fencing", "talofa-support-services", "just-quality-lawn-care", "all-in-1-party-world"],
    "/web-design-sydney": ["care-united-group", "ej-carpet-cleaning", "immaculate-pool-services"],
    "/web-design-gold-coast": ["trident-cross-marine"],
    "/web-design-werribee": ["jolly-nail-printing"],
    "/web-design-tarneit": ["greenedge-fencing", "all-in-1-party-world"],
    "/web-design-altona": ["chars-beauty-room"],
    "/web-design-noosa": ["noosa-food-and-coffee"],
    "/web-design-albury": ["my-massage-guy"],
    "/web-design-macarthur": ["immaculate-pool-services"],
    "/web-design-western-sydney": ["ej-carpet-cleaning", "care-united-group"],
    "/pool-service-websites": ["immaculate-pool-services"],
    "/massage-therapist-websites": ["my-massage-guy"],
    "/landscaping-lawn-care-websites": ["greenedge-fencing", "just-quality-lawn-care"],
    "/online-shop-websites": ["noosa-food-and-coffee", "christus-jewelry"],
    "/migration-agent-websites": ["the-visa-centre"],
    "/wedding-event-websites": ["ortensia-wedding", "all-in-1-party-world"],
}
PLANNED = set(B.LABELS) | {f"/work/{c['slug']}/" for c in B.CLIENTS} | {"/", "/privacy"}
SERVICE_PAGES = {p for p in B.LABELS if not p.startswith("/guides/") and p not in ("/about", "/reviews", "/industries", "/locations")}

BANNED = [
    # wording the site check forbids
    r"free audit", r"Google Ads", r"Meta ads", r"guaranteed", r"ad budget", r"lead generation", r"\bCHF\b",
    # stock marketing phrases and filler
    r"in today[’']s (digital|online|fast)", r"digital (age|landscape|world|era)", r"look no further", r"one[- ]stop[- ]shop",
    r"take (your|their) business to the next level", r"stand out from the crowd", r"game[- ]chang", r"cutting[- ]edge",
    r"state[- ]of[- ]the[- ]art", r"seamless", r"\bunlock", r"\bunleash", r"\belevate", r"\bsupercharge", r"\bskyrocket",
    r"\bleverag", r"\brobust\b", r"\bdelve", r"tailored solutions?", r"bespoke solutions?", r"\bholistic", r"\bsynerg",
    r"when it comes to", r"it[’']s no secret", r"at the end of the day", r"needless to say", r"it goes without saying",
    r"more important than ever", r"\bworld[- ]class", r"\bbest[- ]in[- ]class", r"\bnext[- ]level\b(?! digital)", r"\bturnkey",
    r"\bwhether you[’']re\b", r"\bpart of the portfolio\b", r"named on the homepage", r"\bboasts?\b", r"\bnestled\b",
    r"\bvibrant\b", r"\bbustling\b", r"\btestament\b", r"\btapestry\b", r"\brealm\b", r"\bfoster", r"\bin conclusion\b",
    r"\bfurthermore\b", r"\bmoreover\b", r"\bnot only\b", r"\bplays? a (crucial|vital|key) role", r"\bever[- ]evolving",
    r"\bdigital presence\b", r"\bonline presence\b", r"\bdrive (more )?(traffic|growth|results)", r"\bboost (your|their)",
    r"\bhassle[- ]free", r"\bpeace of mind", r"\bsay goodbye", r"\bdive in", r"\bdeep dive",
    # the owner's rules
    r"\b\d+\s+(five[- ]star |5[- ]star |Google )?reviews\b", r"\b(twelve|thirteen|fourteen|eleven|ten)\s+(Google )?reviews\b",
]
BANNED_RE = [re.compile(b, re.I) for b in BANNED]
RISKY = [
    (r"\bguarantee", "a guarantee is mentioned: make sure it promises nothing"),
    (r"\b(first page|page one|page 1|number one|#1|top of google|rank(s|ed|ing)? (first|higher|well))\b", "a ranking claim: only the verified client facts may be stated, exactly"),
    (r"\b(we|our|us)\b", "first person plural: the site speaks as I"),
    (r"\b(color|colors|organize|organized|specialize|specializes|specialized|optimize|optimized|optimizing|customize|customized|favorite|center|centers|neighbor|neighboring|inquiry|inquiries|license[sd]?)\b", "American spelling: use Australian English"),
    (r"\b(very|really|simply put|basically|actually|just)\b", "filler word"),
]
RISKY_RE = [(re.compile(a, re.I), b) for a, b in RISKY]
ALLOWED_TAG = re.compile(r"</?(a|strong|em|br)\b[^>]*>", re.I)
ANY_TAG = re.compile(r"<[^>]+>")


def strings(node, key=""):
    """Every text string of a spec with the key it sits under."""
    if isinstance(node, str):
        yield key, node
    elif isinstance(node, list):
        for x in node:
            yield from strings(x, key)
    elif isinstance(node, dict):
        for k, v in node.items():
            if k in ("url", "href", "checked", "published", "updated", "slug", "type", "path", "id", "kind", "_file"):
                continue
            yield from strings(v, k)


def units(spec):
    """The paragraphs of a page: the pieces that must not repeat on another page."""
    out = []

    def blocks(bs):
        for b in bs or []:
            if "p" in b:
                out.append(b["p"])
            elif "note" in b:
                out.append(b["note"])
            elif "ul" in b:
                out.extend(b["ul"])
            elif "ol" in b:
                out.extend(b["ol"])
            elif "table" in b:
                for row in b["table"]["rows"]:
                    out.extend(c for c in row[1:])

    for k in ("lead", "answer", "live", "card"):
        if spec.get(k):
            out.append(spec[k])
    for k in ("business", "needed", "built", "after"):
        blocks(spec.get(k))
    for sec in spec.get("sections", []):
        blocks(sec.get("body"))
        blocks(sec.get("after"))
        if sec.get("intro"):
            out.append(sec["intro"])
        for c in sec.get("cards", []):
            out.append(c["p"])
        for s in sec.get("steps", []):
            out.append(s["p"])
        for it in sec.get("items", []):
            blocks(it.get("body"))
    for g in spec.get("groups", []):
        if g.get("intro"):
            out.append(g["intro"])
        for it in g["items"]:
            out.append(it["line"])
    for f in spec.get("faqs", []):
        out.append(f["a"])
    if spec.get("cta"):
        out.append(spec["cta"]["lead"])
    return [B.plain(u) for u in out]


def source_blocks(node):
    """Every {"source": {...}} block of a spec."""
    if isinstance(node, list):
        for x in node:
            yield from source_blocks(x)
    elif isinstance(node, dict):
        if isinstance(node.get("source"), dict):
            yield node["source"]
        for k, v in node.items():
            if k != "source":
                yield from source_blocks(v)


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower().replace("’", "")).strip()


def shingles(t, n=4):
    w = norm(t).split()
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def main_text(page_html):
    m = re.search(r"<main[^>]*>(.*?)</main>", page_html, re.S)
    t = m.group(1) if m else page_html
    t = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", t, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def word_count(page_html):
    """Words of the page itself; the related-page buttons are navigation and do not count."""
    return len(main_text(re.sub(r'<nav class="related".*?</nav>', " ", page_html, flags=re.S)).split())


def render(spec):
    """Build one page in memory and return its HTML."""
    got = {}
    keep = B.write_page
    B.write_page = lambda rel, out: got.__setitem__(rel, out)
    try:
        B.SPECS.setdefault(spec["path"], spec)
        B.BUILDERS[spec["type"]](spec)
    finally:
        B.write_page = keep
    return next(iter(got.values()))


def check_spec(spec, name):
    err, warn = [], []
    kind = spec.get("type")
    if kind not in REQUIRED:
        return [f"{name}: unknown type {kind!r}"], [], None
    interim = bool(spec.get("interim"))   # a page waiting for its rewrite: lengths are not judged yet
    for k in REQUIRED[kind]:
        if k not in spec or (spec[k] in ("", [], None) and not interim):
            err.append(f"{name}: missing {k}")
    if err:
        return err, warn, None
    if kind == "case":
        if spec["slug"] not in B.CLIENT_BY_SLUG:
            return [f"{name}: unknown client slug {spec['slug']}"], warn, None
        spec["path"] = f"/work/{spec['slug']}/"
    path = spec["path"]

    title, desc = B.plain(spec["title"]), B.plain(spec["description"])
    if len(title) >= 60:
        err.append(f"{name}: title is {len(title)} characters, must be under 60")
    if len(title) < 25:
        warn.append(f"{name}: title is short ({len(title)} characters)")
    if len(desc) >= 155:
        err.append(f"{name}: description is {len(desc)} characters, must be under 155")
    if len(desc) < 90:
        warn.append(f"{name}: description is short ({len(desc)} characters)")

    for key, text in strings(spec):
        if "—" in text or "–" in text:
            err.append(f"{name}: dash character in {key}: {text[:70]!r}")
        if "  " in text:
            warn.append(f"{name}: double space in {key}: {text[:60]!r}")
        for tag in ANY_TAG.findall(text):
            if not ALLOWED_TAG.fullmatch(tag):
                err.append(f"{name}: tag {tag} is not allowed in {key}")
            if tag.lower().startswith(("<br", "<em", "</em")) and key not in ("h1", "title", "h2"):
                err.append(f"{name}: {tag} is only for headings (found in {key})")
        for m in re.finditer(r'<a href="([^"]*)"', text):
            href = m.group(1)
            if href.startswith("/"):
                base = href.split("#")[0]
                if base not in PLANNED:
                    err.append(f"{name}: link to {href}, which is not a page of the site")
                if base == path:
                    err.append(f"{name}: the page links to itself ({href})")
            elif href.startswith("http"):
                if kind not in ("guide", "cost"):
                    err.append(f"{name}: outside link {href} (only guides link out, with a source entry)")
                elif href not in {s["url"] for s in spec.get("sources", [])}:
                    err.append(f"{name}: outside link {href} is not in the sources list")
            else:
                err.append(f"{name}: odd link {href}")
        if re.search(r"<a (?!href=\")", text):
            err.append(f"{name}: links must be written <a href=\"…\"> in {key}")
        plain = B.plain(text)
        for rx in BANNED_RE:
            m = rx.search(plain)
            if m:
                err.append(f"{name}: banned wording “{m.group(0)}” in {key}: …{plain[max(0, m.start() - 40):m.end() + 30]}…")
        for rx, why in RISKY_RE:
            for m in rx.finditer(plain):
                warn.append(f"{name}: {why}: …{plain[max(0, m.start() - 45):m.end() + 35]}…")

    listed = {x.get("url") for x in spec.get("sources", [])}
    for src in source_blocks(spec):
        if not (src.get("name") and str(src.get("url", "")).startswith("https://") and re.fullmatch(r"\d{4}-\d\d-\d\d", str(src.get("checked", "")))):
            err.append(f"{name}: a source block needs name, https url and checked date: {src}")
        elif kind in ("guide", "cost") and src["url"] not in listed:
            err.append(f"{name}: source block {src['url']} is not in the sources list")
    if kind in FAQS:
        lo, hi = FAQS[kind]
        n = len(spec["faqs"])
        if not lo <= n <= hi and not interim:
            err.append(f"{name}: {n} questions, needs {lo} to {hi}")
        for f in spec["faqs"]:
            if not f["q"].strip().endswith("?"):
                warn.append(f"{name}: question without a question mark: {f['q']!r}")
    if kind in ("industry", "location"):
        shown = [it["slug"] for s in spec["sections"] if s["kind"] == "clients" for it in s["items"]]
        for slug in CLIENTS_FOR.get(path, []):
            if slug not in shown:
                err.append(f"{name}: client example {slug} is missing")
        for slug in shown:
            if slug not in B.CLIENT_BY_SLUG:
                err.append(f"{name}: unknown client {slug}")
        text = " ".join(units(spec))
        if "$500 AUD" not in text:
            err.append(f"{name}: the offer wording ($500 AUD in general) is missing")
        if not any(s["kind"] == "steps" for s in spec["sections"]):
            warn.append(f"{name}: no steps section for how the build and payment work")
    if kind in ("guide", "cost"):
        for s in spec["sources"]:
            if not (s.get("name") and s.get("url", "").startswith("https://") and re.fullmatch(r"\d{4}-\d\d-\d\d", s.get("checked", ""))):
                err.append(f"{name}: source needs name, https url and checked date: {s}")
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", spec["published"]):
            err.append(f"{name}: published must be YYYY-MM-DD")
        ids = [s["id"] for s in spec["sections"]]
        if len(ids) != len(set(ids)) or any(not re.fullmatch(r"[a-z0-9-]+", i) for i in ids):
            err.append(f"{name}: section ids must be unique, lower case with hyphens")
        linked = {m.group(1).split("#")[0] for _, t in strings(spec) for m in re.finditer(r'<a href="(/[^"]*)"', t)}
        if kind == "guide" and len(linked & SERVICE_PAGES) < 2:
            err.append(f"{name}: a guide links to two or three service, industry or location pages in its text (found {sorted(linked & SERVICE_PAGES)})")
        first = B.plain(spec["answer"])
        if len(re.findall(r"[.!?](\s|$)", first)) > 3:
            warn.append(f"{name}: the answer should be about two sentences")

    page_html = None
    if not err:
        page_html = render(spec)
        n = word_count(page_html)
        if kind in WORDS:
            lo, hi = WORDS[kind]
            if not lo <= n <= hi and not interim:
                err.append(f"{name}: {n} words on the page, needs {lo} to {hi}")
        if len(re.findall(r"<h1[\s>]", page_html)) != 1:
            err.append(f"{name}: needs exactly one h1")
        if '"' in re.sub(r"<[^>]+>", "", main_text(page_html)):
            warn.append(f"{name}: a straight double quote is left in the text")
        sents = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(units(spec))) if s]
        long_ = [s for s in sents if len(s.split()) > 34]
        if long_:
            warn.append(f"{name}: {len(long_)} long sentences (over 34 words), e.g. {long_[0][:90]!r}")
        spec["_words"] = n
    return err, warn, page_html


def h1_of(page_html):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", page_html, re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else ""


def title_of(page_html):
    return html.unescape(re.search(r"<title>(.*?)</title>", page_html, re.S).group(1))


def site_checks(specs):
    """Checks across the built site."""
    err, warn = [], []
    paths = B.site_paths()
    pages = {}
    for p in paths:
        f = ROOT / B.rel_for(p)
        if not f.is_file():
            err.append(f"{p}: file {B.rel_for(p)} is missing (run the build)")
            continue
        pages[p] = f.read_text(encoding="utf-8")
    au = {p: h for p, h in pages.items() if not p.startswith("/us/")}

    seen_t, seen_d = {}, {}
    for p, h in au.items():
        t = title_of(h)
        d = html.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))
        if len(t) >= 60:
            err.append(f"{p}: title is {len(t)} characters")
        if len(d) >= 155:
            err.append(f"{p}: description is {len(d)} characters")
        if t in seen_t:
            err.append(f"{p}: same title as {seen_t[t]}")
        if d in seen_d:
            err.append(f"{p}: same description as {seen_d[d]}")
        seen_t[t], seen_d[d] = p, p
        if len(re.findall(r"<h1[\s>]", h)) != 1:
            err.append(f"{p}: needs exactly one h1")
        canon = re.search(r'rel="canonical" href="([^"]*)"', h)
        if not canon or canon.group(1) != B.SITE + p:
            err.append(f"{p}: canonical is {canon.group(1) if canon else None}")
        og = re.search(r'property="og:url" content="([^"]*)"', h)
        if not og or og.group(1) != B.SITE + p:
            err.append(f"{p}: og:url is {og.group(1) if og else None}")
        for need in ('property="og:title"', 'property="og:description"', 'property="og:image"'):
            if need not in h:
                err.append(f"{p}: missing {need}")
        lds = []
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                lds.append(json.loads(raw))
            except json.JSONDecodeError as exc:
                err.append(f"{p}: invalid JSON-LD ({exc})")
        types = [x.get("@type") for x in lds if isinstance(x, dict)]
        if p != "/" and "BreadcrumbList" not in types:
            err.append(f"{p}: no BreadcrumbList")
        if p != "/" and 'class="crumbs"' not in h:
            err.append(f"{p}: no visible breadcrumb")
        text = re.sub(r"\s+", " ", main_text(h))
        for x in lds:
            if isinstance(x, dict) and x.get("@type") == "FAQPage":
                for q in x["mainEntity"]:
                    if re.sub(r"\s+", " ", q["name"]) not in text:
                        err.append(f"{p}: FAQ in structured data is not on the page: {q['name'][:60]}")
                    if re.sub(r"\s+", " ", q["acceptedAnswer"]["text"])[:80] not in text:
                        err.append(f"{p}: FAQ answer in structured data differs from the page: {q['name'][:60]}")
            if isinstance(x, dict) and x.get("@type") == "Article" and x["headline"] != h1_of(h):
                err.append(f"{p}: Article headline differs from the h1")
        for href in re.findall(r'href="(/[^"#?]*)', h):
            if re.fullmatch(r"/work/[a-z0-9-]+", href):
                err.append(f"{p}: link to {href} redirects; use {href}/")
            if href in ("/guides", "/industries/", "/locations/"):
                err.append(f"{p}: link to {href} is not the final address")
            if not (ROOT / B.rel_for(href)).is_file() and not (ROOT / href.lstrip("/")).is_file():
                err.append(f"{p}: broken link {href}")

    # sitemap
    tree = ET.parse(ROOT / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in tree.findall("sm:url/sm:loc", ns)]
    if sorted(locs) != sorted(B.SITE + p for p in paths):
        err.append("sitemap.xml does not list exactly the site's pages")
    if B.SITE + "/us/privacy" in locs:
        err.append("sitemap.xml lists /us/privacy, which is noindex")
    for p in paths:
        f = ROOT / B.rel_for(p)
        if f.is_file() and re.search(r'<meta name="robots" content="[^"]*noindex', f.read_text(encoding="utf-8")):
            err.append(f"sitemap.xml lists noindex page {p}")
    for d in [el.text for el in tree.findall("sm:url/sm:lastmod", ns)]:
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", d or "") or d > B.TODAY:
            err.append(f"sitemap.xml: bad lastmod {d}")

    # no paragraph on two pages; nothing spun
    owner = {}
    sh = {}
    for p, spec in specs.items():
        for u in units(spec):
            if len(u.split()) < 6:
                continue
            key = norm(u)
            if key in owner and owner[key] != p:
                err.append(f"{p}: same paragraph as {owner[key]}: {u[:90]!r}")
            owner.setdefault(key, p)
            if len(u.split()) >= 12:
                sh[(p, u)] = shingles(u)
    for p, h in au.items():   # pages written by hand
        if p in specs:
            continue
        m = re.search(r"<main[^>]*>(.*?)</main>", h, re.S)
        for raw in re.findall(r"<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>", m.group(1) if m else "", re.S):
            u = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip()
            if len(u.split()) < 8:
                continue
            key = norm(u)
            if key in owner and owner[key] != p:
                err.append(f"{p}: same paragraph as {owner[key]}: {u[:90]!r}")
            owner.setdefault(key, p)
            if len(u.split()) >= 12:
                sh[(p, u)] = shingles(u)
    index = defaultdict(list)
    for k, s in sh.items():
        for g in s:
            index[g].append(k)
    pairs = defaultdict(int)
    for g, ks in index.items():
        if len(ks) > 1:
            for i in range(len(ks)):
                for j in range(i + 1, len(ks)):
                    if ks[i][0] != ks[j][0]:
                        pairs[(ks[i], ks[j])] += 1
    for (a, b), shared in pairs.items():
        if norm(a[1]) == norm(b[1]):
            continue
        jac = shared / len(sh[a] | sh[b])
        if jac >= 0.45:
            err.append(f"near-duplicate paragraphs ({jac:.0%}): {a[0]} and {b[0]}: {a[1][:80]!r}")
        elif jac >= 0.28:
            warn.append(f"similar paragraphs ({jac:.0%}): {a[0]} and {b[0]}: {a[1][:70]!r}")

    # every content page is linked from at least three other pages (links inside <main>)
    inbound = defaultdict(set)
    for p, h in au.items():
        m = re.search(r"<main[^>]*>(.*?)</main>", h, re.S)
        for href in set(re.findall(r'href="(/[^"#?]*)', m.group(1) if m else "")):
            if href != p:
                inbound[href].add(p)
    for p, spec in specs.items():
        if spec["type"] == "case":
            continue
        if len(inbound[p]) < 3:
            err.append(f"{p}: linked from only {len(inbound[p])} other pages: {sorted(inbound[p])}")
    return err, warn, pages


def report(specs, pages):
    rows = []
    for p in B.site_paths():
        if p not in pages or p.startswith("/us/"):
            continue
        h = pages[p]
        rows.append((p, title_of(h), h1_of(h), word_count(h)))
    print("| Address | Title | H1 | Words |\n|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    errors, warnings = [], []
    if args:
        B.load_content()
        for a in args:
            f = Path(a)
            spec = json.loads(f.read_text(encoding="utf-8"))
            e, w, _ = check_spec(spec, f.name)
            errors += e
            warnings += w
            if "_words" in spec:
                print(f"{f.name}: {spec['_words']} words")
    else:
        specs = B.load_content()
        for p, spec in specs.items():
            e, w, _ = check_spec(spec, spec["_file"])
            errors += e
            warnings += w
        B.load_content()
        e, w, pages = site_checks(B.SPECS)
        errors += e
        warnings += w
        if "--report" in sys.argv:
            report(B.SPECS, pages)
    if warnings and "--quiet" not in sys.argv:
        print(f"\n{len(warnings)} warnings:")
        print("\n".join("  " + w for w in warnings))
    if errors:
        print(f"\n{len(errors)} errors:")
        print("\n".join("  " + e for e in errors))
        sys.exit(1)
    print("\nPASS" + (f" ({len(warnings)} warnings to read)" if warnings else ""))


if __name__ == "__main__":
    main()
