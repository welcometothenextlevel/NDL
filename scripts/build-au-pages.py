#!/usr/bin/env python3
"""Generate Australian SEO pages for nextdigitalevel.com.

Run from the repo root: python3 scripts/build-au-pages.py
"""
from __future__ import annotations

import datetime
import html as _html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://nextdigitalevel.com"
V = "20261223p"

WA = (
    '<svg class="ico ico--wa" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
    '<path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm0 18.15c-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 4.54 0 8.24 3.7 8.24 8.24 0 4.55-3.7 8.24-8.24 8.24Zm4.52-6.16c-.25-.12-1.47-.72-1.7-.81-.23-.08-.39-.12-.56.13-.17.24-.64.8-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>'
)
ARROW = (
    '<svg class="ico" viewBox="0 0 16 16" width="14" height="14" fill="none" aria-hidden="true">'
    '<path d="M4 12 12 4M6 4h6v6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
)
BRAND = """<a class="brand" href="/" aria-label="Next Digital Level, home">
      <svg class="brand__mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">
        <rect width="32" height="32" rx="7.5" fill="#0b6e4f"></rect>
        <path d="M8 21.5 13.6 15.4 17.6 19.4 24 11" stroke="#f7f4ee" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"></path>
        <path d="M24 11h-4.7M24 11v4.7" stroke="#c9a227" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"></path>
      </svg>
      <span class="brand__word">Next Digital <i>Level</i></span>
    </a>"""
THEME_BTN = """<button class="tog tog--theme" type="button" data-theme-toggle="" aria-label="Change theme"><svg class="tog__sun" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.6"></circle><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"></path></svg><svg class="tog__moon" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"></path></svg></button>"""
FONTS = """<style>@font-face{font-family:'Fraunces';font-style:normal;font-weight:100 900;font-display:swap;src:url(/assets/fonts/fraunces.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Fraunces';font-style:italic;font-weight:100 900;font-display:swap;src:url(/assets/fonts/fraunces-italic.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Geist';font-style:normal;font-weight:100 900;font-display:swap;src:url(/assets/fonts/geist.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Geist Mono';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/geist-mono-400.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Geist Mono';font-style:normal;font-weight:500;font-display:swap;src:url(/assets/fonts/geist-mono-500.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}</style>"""
BUSINESS = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": f"{SITE}/#business",
    "name": "Next Digital Level",
    "url": f"{SITE}/",
    "logo": f"{SITE}/assets/logo-mark-512.png",
    "image": f"{SITE}/assets/social-preview.png",
    "description": "Custom websites for Australian small businesses. Built before you pay. General price $500 AUD. One payment, no monthly fees.",
    "telephone": "+61 488 894 068",
    "email": "contact@nextdigitalevel.com",
    "founder": {"@type": "Person", "name": "Amin Hamdi"},
    "areaServed": {"@type": "Country", "name": "Australia"},
    "priceRange": "$500 AUD",
    "knowsLanguage": ["en", "fr"],
    "sameAs": [
        "https://www.instagram.com/nextdigitalevel/",
        "https://www.facebook.com/profile.php?id=61591099700363",
    ],
}

CLIENTS = [
    {
        "slug": "genesis-beauty-lounge",
        "name": "Genesis Beauty Lounge",
        "full": "Genesis Beauty Lounge",
        "img": "genesisbeautylounge",
        "url": "https://genesisbeautylounge.com.au/",
        "industry": "Beauty salon",
        "location": "Collingwood, Melbourne",
        "city": "melbourne",
        "sector": "beauty",
        "au": True,
    },
    {
        "slug": "greenedge-fencing",
        "name": "Greenedge Fencing",
        "full": "Greenedge Fencing & Landscaping",
        "img": "greenedge",
        "url": "https://greenedgefencing.com.au/",
        "industry": "Fencing and landscaping",
        "location": "Tarneit and Epping, Melbourne",
        "city": "melbourne",
        "sector": "tradie",
        "au": True,
    },
    {
        "slug": "immaculate-pool-services",
        "name": "Immaculate Pool Services",
        "full": "Immaculate Pool Services",
        "img": "immaculatepool",
        "url": "https://immaculatepoolservices.com.au/",
        "industry": "Pool heating and equipment",
        "location": "Cobbitty, NSW",
        "city": "sydney",
        "sector": "tradie",
        "au": True,
    },
    {
        "slug": "bluetech-sanitaire",
        "name": "Bluetech Sanitaire",
        "full": "Bluetech Sanitaire",
        "img": "bluetech",
        "url": "https://bluetech-sarl.com/",
        "industry": "Plumbing",
        "location": "Prilly, Switzerland",
        "city": None,
        "sector": "tradie",
        "au": False,
    },
    {
        "slug": "noosa-food-and-coffee",
        "name": "Noosa Food & Coffee Co",
        "full": "Noosa Food & Coffee Co",
        "img": "noosa",
        "url": "https://noosafoodandcoffeeco.com.au/",
        "industry": "Coffee roasting and raw honey",
        "location": "Noosa, Queensland",
        "city": "gold-coast",
        "sector": "hospitality",
        "au": True,
    },
    {
        "slug": "care-united-group",
        "name": "Care United Group",
        "full": "Care United Group",
        "img": "careunited",
        "url": "https://www.cugndis.com.au/",
        "industry": "NDIS provider",
        "location": "Auburn, Sydney",
        "city": "sydney",
        "sector": "ndis",
        "au": True,
    },
    {
        "slug": "my-massage-guy",
        "name": "My Massage Guy",
        "full": "My Massage Guy",
        "img": "mymassageguy",
        "url": "https://mymassageguy.com.au/",
        "industry": "Remedial massage",
        "location": "Albury, NSW",
        "city": None,
        "sector": None,
        "au": True,
    },
    {
        "slug": "chars-beauty-room",
        "name": "Char’s Beauty Room",
        "full": "Char’s Beauty Room",
        "img": "charsbeautyroom",
        "url": "https://charsbeautyroom.com.au/",
        "industry": "Beauty studio",
        "location": "Altona Meadows, Melbourne",
        "city": "melbourne",
        "sector": "beauty",
        "au": True,
    },
    {
        "slug": "jolly-nail-printing",
        "name": "Jolly Nail Printing",
        "full": "Jolly Nail Printing",
        "img": "jollynail",
        "url": "https://jollynailprinting.com.au/",
        "industry": "Press-on nail printing",
        "location": "Hoppers Crossing, VIC",
        "city": "melbourne",
        "sector": "beauty",
        "au": True,
    },
    {
        "slug": "trident-cross-marine",
        "name": "Trident Cross Marine",
        "full": "Trident Cross Marine Services",
        "img": "trident",
        "url": "https://tridentcrossmarineservices.com/",
        "industry": "Mobile boat detailing",
        "location": "Gold Coast, Queensland",
        "city": "gold-coast",
        "sector": "tradie",
        "au": True,
    },
    {
        "slug": "talofa-support-services",
        "name": "Talofa Support Services",
        "full": "Talofa Support Services",
        "img": "talofa",
        "url": "https://talofasupportservices.com.au/",
        "industry": "NDIS services",
        "location": "Melbourne, VIC",
        "city": "melbourne",
        "sector": "ndis",
        "au": True,
    },
    {
        "slug": "ej-carpet-cleaning",
        "name": "E&J Carpet Cleaning",
        "full": "E&J Carpet Cleaning",
        "img": "ejcarpet",
        "url": "https://ej-carpetcleaning.com/",
        "industry": "Carpet and upholstery cleaning",
        "location": "Liverpool and Fairfield, NSW",
        "city": "sydney",
        "sector": "cleaning",
        "au": True,
    },
    {
        "slug": "mama-africa-beauty",
        "name": "Mama Africa Beauty",
        "full": "Mama Africa Beauty",
        "img": "mamaafrica",
        "url": "https://mamaafrica-beauty.ch/",
        "industry": "Braids and hair care",
        "location": "Payerne, Switzerland",
        "city": None,
        "sector": "beauty",
        "au": False,
    },
    {
        "slug": "gs-service",
        "name": "GS Service Gotsevski",
        "full": "GS Service Gotsevski",
        "img": "gsservice",
        "url": "https://welcometothenextlevel.github.io/GS-Service/",
        "industry": "Painting and renovation",
        "location": "Puidoux, Switzerland",
        "city": None,
        "sector": "tradie",
        "au": False,
    },
    {
        "slug": "just-quality-lawn-care",
        "name": "Just Quality Lawn Care",
        "full": "Just Quality Lawn Care",
        "img": "justquality",
        "url": "https://welcometothenextlevel.github.io/justqualitylawncare/",
        "industry": "Lawn and garden",
        "location": "Melbourne, VIC",
        "city": "melbourne",
        "sector": "tradie",
        "au": True,
    },
    {
        "slug": "all-in-1-party-world",
        "name": "All In 1 Party World",
        "full": "All In 1 Party World",
        "img": "allin1",
        "url": "https://welcometothenextlevel.github.io/allin1partyworld/",
        "industry": "Party hire",
        "location": "Truganina, Victoria",
        "city": "melbourne",
        "sector": None,
        "au": True,
    },
    {
        "slug": "christus-jewelry",
        "name": "Christus Jewelry",
        "full": "Christus Jewelry",
        "img": "christusjewelry",
        "url": "https://christusjewelry.com/",
        "industry": "Jewellery",
        "location": "Online shop",
        "city": None,
        "sector": None,
        "au": True,
    },
    {
        "slug": "the-visa-centre",
        "name": "The Visa Centre",
        "full": "The Visa Centre",
        "img": "thevisacentre",
        "url": "https://welcometothenextlevel.github.io/thevisacentre/",
        "industry": "Migration consultancy",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
    },
    {
        "slug": "ortensia-wedding",
        "name": "Ortensia Wedding",
        "full": "Ortensia Wedding",
        "img": "ortensia",
        "url": "https://welcometothenextlevel.github.io/ortensiawedding/",
        "industry": "Marriage celebrant",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
    },
    {
        "slug": "citiport",
        "name": "Citiport",
        "full": "Citiport",
        "img": "citiport",
        "url": "https://welcometothenextlevel.github.io/citiport/",
        "industry": "Transport and booking",
        "location": "Sydney, NSW",
        "city": None,
        "sector": None,
        "au": True,
    },
    {
        "slug": "everest-badminton",
        "name": "Everest Badminton",
        "full": "Everest Badminton",
        "img": "everest",
        "url": "https://everestbadmintoncentre.com.au/",
        "industry": "Badminton centre",
        "location": "Campbellfield, Melbourne",
        "city": None,
        "sector": None,
        "au": True,
    },
]

CITY_HREF = {
    "melbourne": "/web-design-melbourne",
    "sydney": "/web-design-sydney",
    "gold-coast": "/web-design-gold-coast",
}
SECTOR_HREF = {
    "tradie": "/tradie-websites",
    "beauty": "/beauty-salon-websites",
    "ndis": "/ndis-provider-websites",
    "hospitality": "/cafe-hospitality-websites",
    "cleaning": "/cleaning-business-websites",
}


def dumps(data) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def crumbs_html(items):
    bits = []
    for i, (href, label) in enumerate(items):
        if i:
            bits.append("<span aria-hidden='true'>/</span>")
        if href:
            bits.append(f'<a href="{href}">{label}</a>')
        else:
            bits.append(f"<span>{label}</span>")
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(bits) + "</nav>"


def crumbs_ld(items, current_path):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": label,
                "item": SITE + (href if href else current_path),
            }
            for i, (href, label) in enumerate(items)
        ],
    }


def faq_html(pairs):
    blocks = []
    for q, a in pairs:
        blocks.append(
            f'<details class="faq-detail"><summary>{q}<span aria-hidden="true">+</span></summary>'
            f'<p class="t-body">{a}</p></details>'
        )
    return '<div class="faq reveal">' + "".join(blocks) + "</div>"


def faq_ld(pairs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


def work_tiles(clients):
    tiles = []
    for c in clients:
        tiles.append(
            f'<a class="work-tile" href="/work/{c["slug"]}/">'
            f'<img src="/assets/work/{c["img"]}-sm.webp" srcset="/assets/work/{c["img"]}-sm.webp 720w, /assets/work/{c["img"]}.webp 1280w" '
            f'sizes="(max-width: 720px) 92vw, 360px" width="720" height="500" loading="lazy" decoding="async" '
            f'alt="Home page of the {c["full"]} website, built by Next Digital Level">'
            f'<span class="work-tile__body"><b>{c["full"]}</b><span>{c["industry"]} · {c["location"]}</span>'
            f'<span class="work-tile__go">Read the case study</span></span></a>'
        )
    return '<div class="work-grid stagger">' + "".join(tiles) + "</div>"


def cta_band(title, lead):
    return f"""<section class="cta-band" data-dots-region="">
<canvas class="dot-canvas dot-canvas--dark" data-dots="" data-dots-theme="dark" aria-hidden="true"></canvas>
<div class="container cta-band__inner reveal">
<span class="eyebrow">/ Shall we start?</span><h2 class="t-display-lg">{title}</h2><p class="t-body-lg">{lead}</p>
<div class="hero__actions"><a class="btn btn--gold btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">{WA}See my site for free</a><a class="btn btn--glass btn--lg" href="tel:+61488894068" data-magnetic="">Call +61 488 894 068{ARROW}</a></div>
</div>
</section>"""


def nav_items():
    """Main navigation. Guides appears once the guides section exists."""
    items = [("/website-design", "Website design"), ("/#work", "Our work"), ("/website-cost-australia", "Pricing")]
    if link_ok("/guides/"):
        items.append(("/guides/", "Guides"))
    return items + [("/reviews", "Reviews"), ("/about", "About"), ("/#faq", "FAQ")]


def drawer_items():
    items = [("/website-design", "Website design"), ("/#work", "Our work"), ("/website-cost-australia", "Pricing")]
    items.append(("/industries", "Industries") if link_ok("/industries") else ("/tradie-websites", "Tradies"))
    items.append(("/locations", "Locations") if link_ok("/locations") else ("/web-design-melbourne", "Melbourne"))
    if link_ok("/guides/"):
        items.append(("/guides/", "Guides"))
    return items + [("/reviews", "Reviews"), ("/about", "About"), ("/#faq", "FAQ")]


def nav_links_html():
    return "".join(f'<a class="nav__link" href="{h}">{l}</a>' for h, l in nav_items())


def drawer_links_html():
    return "".join(f'<a class="drawer__link" href="{h}"><span>{i:02d}</span> {l}</a>' for i, (h, l) in enumerate(drawer_items(), 1))


def chrome_header():
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
<nav class="nav" aria-label="Main navigation">
{BRAND}<span class="nav__sep" aria-hidden="true"></span>
<div class="nav__links">{nav_links_html()}
</div>
<div class="nav__tools">{THEME_BTN}</div><a class="nav__phone" href="tel:+61488894068">+61 488 894 068</a><a class="btn btn--primary nav__cta" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">See my site for free {ARROW}</a><button class="nav__burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
</nav>
</header>
<div class="drawer" id="drawer" inert="">
{drawer_links_html()}
<div class="drawer__foot">
<a class="btn btn--primary btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">{WA}See my site for free</a><a class="btn btn--ghost btn--lg" href="tel:+61488894068">Call +61 488 894 068{ARROW}</a><a class="tlink" href="mailto:contact@nextdigitalevel.com">contact@nextdigitalevel.com</a>
<div class="drawer__tools">{THEME_BTN}</div>
</div>
</div>"""


FOOT_SERVICES = [
    ("/website-design", "Website design"),
    ("/website-cost-australia", "Website cost in Australia"),
    ("/guides/", "Guides"),
    ("/about", "About"),
    ("/reviews", "Google reviews"),
    ("/#work", "Our work"),
    ("/#faq", "FAQ"),
]
FOOT_INDUSTRIES = [
    ("/tradie-websites", "Tradie websites"),
    ("/beauty-salon-websites", "Beauty salon websites"),
    ("/ndis-provider-websites", "NDIS provider websites"),
    ("/cafe-hospitality-websites", "Café and hospitality"),
    ("/cleaning-business-websites", "Cleaning businesses"),
    ("/industries", "All industries"),
]
FOOT_LOCATIONS = [
    ("/web-design-melbourne", "Melbourne"),
    ("/web-design-sydney", "Sydney"),
    ("/web-design-gold-coast", "Gold Coast"),
    ("/locations", "All locations"),
    ("/work/chars-beauty-room/", "Char’s Beauty Room"),
    ("/work/care-united-group/", "Care United Group"),
    ("/work/greenedge-fencing/", "Greenedge Fencing"),
]


def footer_list(items):
    """Footer links; a page that is not built yet is left out."""
    return "\n".join(f'<li><a href="{h}">{l}</a></li>' for h, l in items if link_ok(h))


def chrome_footer():
    return f"""<footer class="site-footer">
<div class="container">
<div class="footer__grid">
<div class="footer__brand">
{BRAND}<p class="t-body-sm">A Swiss web studio founded by Amin Hamdi. Websites for small businesses in Australia, built before you pay.</p><span class="pill pill--accent">Available 7 days a week</span>
<p class="footer__swiss"><svg viewBox="0 0 32 32" width="18" height="18" aria-hidden="true"><rect width="32" height="32" rx="4" fill="#d52b1e"></rect><path d="M16 7v18M7 16h18" stroke="#fff" stroke-width="6"></path></svg><span>Designed and coded in Switzerland</span></p>
<div class="footer__social">
<a href="https://www.instagram.com/nextdigitalevel/" target="_blank" rel="noopener noreferrer" aria-label="Next Digital Level on Instagram"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" stroke="currentColor" stroke-width="1.6"></rect><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.6"></circle><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"></circle></svg><span>Instagram</span></a>
<a href="https://www.facebook.com/profile.php?id=61591099700363" target="_blank" rel="noopener noreferrer" aria-label="Next Digital Level on Facebook"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" aria-hidden="true"><path d="M14 8.5V6.8c0-.9.4-1.3 1.3-1.3H17V2h-2.6C11.6 2 10.5 3.6 10.5 6.3v2.2H8V12h2.5v10H14V12h2.7l.4-3.5H14z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"></path></svg><span>Facebook</span></a>
</div>
</div>
<div class="footer__col">
<p class="footer__h">Services</p>
<ul>
{footer_list(FOOT_SERVICES)}
</ul>
</div>
<div class="footer__col">
<p class="footer__h">Industries</p>
<ul>
{footer_list(FOOT_INDUSTRIES)}
</ul>
</div>
<div class="footer__col">
<p class="footer__h">Locations</p>
<ul>
{footer_list(FOOT_LOCATIONS)}
</ul>
</div>
<div class="footer__col">
<p class="footer__h">Let’s talk</p>
<ul>
<li><a href="tel:+61488894068">+61 488 894 068</a></li>
<li><a href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer">WhatsApp</a></li>
<li><a href="mailto:contact@nextdigitalevel.com">contact@nextdigitalevel.com</a></li>
<li><a href="https://search.google.com/local/reviews?placeid=ChIJDxHjKQyWSAkRY9ludK1MBZE" target="_blank" rel="noopener noreferrer">Our Google profile</a></li>
</ul>
</div>
</div>
<div class="footer__bottom"><span>© <span data-year="">2026</span> Next Digital Level · Swiss company</span><a class="footer__legal" href="/privacy">Privacy policy</a><span>Built before you pay · One payment · No monthly fees</span></div>
</div>
</footer>
<div class="mobile-contact" aria-label="Quick contact">
<a href="tel:+61488894068">Call {ARROW}</a><a href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer">WhatsApp {ARROW}</a>
</div>"""


def page(path, title, description, h1_unused, body, schemas, og_title=None):
    canonical = SITE + path
    og_title = og_title or title
    schema_tags = "\n".join(
        f'<script type="application/ld+json">{dumps(s)}</script>' for s in schemas
    )
    html = f"""<!doctype html>
<html lang="en-AU"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{try{{if(navigator.webdriver)return;var ua=navigator.userAgent||"",z=Intl.DateTimeFormat().resolvedOptions().timeZone||"";if(/^(America|US|Canada)\\/|^Pacific\\/Honolulu$/.test(z)&&!/bot|crawl|spider|slurp|lighthouse|pagespeed|preview|inspection|headless|fetcher|archiver|facebookexternalhit|embedly|googleother|google-extended|mediapartners|apis-google|chatgpt-user|perplexity-user|claude-user|anthropic-ai|meta-external|google-read-aloud|google-safety|googleproducer|duplexweb|phantomjs|puppeteer|playwright|selenium|prerender|rendertron/i.test(ua))location.replace("/us/")}}catch(e){{}}}})()</script>
<meta name="google-site-verification" content="ZLqrqdQvCK86YAMDhUiE_56KqRLGWL5uaHsGxhaV-S4">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#f7f4ee">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="geo.region" content="AU">
<meta name="geo.placename" content="Australia">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_AU">
<meta property="og:site_name" content="Next Digital Level">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/social-preview.png">
<meta property="og:image:alt" content="Next Digital Level · Websites for Australian small businesses">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{SITE}/assets/social-preview.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/fraunces.woff2" crossorigin="">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/geist.woff2" crossorigin="">
{FONTS}
<script>try{{var p=location.pathname;if(p.slice(-11)==="/index.html"){{history.replaceState(null,"",p.slice(0,-10)+location.search+location.hash);}}else if(p.length>5&&p.slice(-5)===".html"){{var q=p==="/index.html"?"/":p.slice(0,-5);history.replaceState(null,"",q+location.search+location.hash);}}}}catch(e){{}}</script>
<script>try{{var t=localStorage.getItem("ndl-theme");if(t==="dark")document.documentElement.dataset.theme="dark";}}catch(e){{}}</script>
<link rel="stylesheet" href="/css/style.css?v={V}">
<link rel="stylesheet" href="/css/animations.css?v={V}">
<link rel="stylesheet" href="/css/motion.css?v={V}">
<link rel="stylesheet" href="/css/v4.css?v={V}">
<link rel="stylesheet" href="/css/pages.css?v={V}">
{schema_tags}
<script src="/js/i18n.js?v={V}" defer=""></script>
<script src="/js/main.js?v={V}" defer=""></script>
<script src="/js/analytics.js?v=1" defer=""></script>
<script src="/js/motion.js?v={V}" defer=""></script>
</head>
<body>
{chrome_header()}
<main id="main">
{body}
</main>
{chrome_footer()}
</body></html>
"""
    return html


def write_page(rel, html):
    dest = ROOT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print("wrote", rel)


def hero(eyebrow, h1, lead, crumbs):
    return f"""<section class="hero inner-hero page-hero">
<div class="hero__aura" aria-hidden="true"></div>
<div class="container hero__inner">
{crumbs_html(crumbs)}
<span class="eyebrow">{eyebrow}</span>
<h1 class="t-display-xl hero__title">{h1}</h1>
<p class="t-body-lg hero__lead">{lead}</p>
<div class="hero__actions"><a class="btn btn--primary btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">{WA}See my site for free</a><a class="btn btn--ghost btn--lg" href="tel:+61488894068">Call +61 488 894 068{ARROW}</a></div>
</div>
</section>"""


def service_schema(name, description, area, url):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "description": description,
        "url": SITE + url,
        "provider": {"@id": f"{SITE}/#business"},
        "areaServed": area,
        "serviceType": "Website design",
        "offers": {
            "@type": "Offer",
            "price": "500",
            "priceCurrency": "AUD",
            "description": "General price for a custom small-business website. Built before you pay; one payment if you love the site.",
        },
    }


AU = {"@type": "Country", "name": "Australia"}


def build_core():
    # website-design
    faqs = [
        ("What does a Next Digital Level website include?",
         "Custom design, a phone-first layout, Google search basics, Google Business Profile linking, hosting and security, and changes after launch. One payment covers the site. There are no monthly fees."),
        ("Do I pay before I see the website?",
         "No. I build your website first and send you the link. A custom small-business website is $500 AUD in general. You only pay if you love it. If it is not for you, you owe nothing."),
        ("How much does a website cost?",
         "A custom small-business website is $500 AUD in general. The site is built before you pay. You see the preview, then pay once only if you love it. There are no monthly fees."),
        ("Which Australian businesses do you work with?",
         "Small businesses that live on local clients: trades, beauty studios, NDIS and care providers, cafés, cleaners and shops, anywhere in Australia."),
    ]
    body = hero(
        "/ Website design",
        "Custom websites for<br><em>Australian small businesses.</em>",
        "One custom site for your business, live on your own domain and linked to your Google Business Profile. I build it first. You pay once, and only if you love it.",
        [("/", "Home"), (None, "Website design")],
    )
    body += f"""<section class="section"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ What’s included</span><h2 class="t-display-lg">A site built to be found,<br><em>and to be called.</em></h2></div>
<div class="grid grid--3 stagger">
<article class="card"><span class="card__num">01</span><h3 class="t-display-sm">Custom design</h3><p class="t-body">No template with your logo dropped in. I lay out each page around your services, your photos and the colours you already use.</p></article>
<article class="card"><span class="card__num">02</span><h3 class="t-display-sm">The phone version first</h3><p class="t-body">I design the small screen before the big one. The call, message and directions buttons sit where a thumb reaches.</p></article>
<article class="card"><span class="card__num">03</span><h3 class="t-display-sm">Readable by Google</h3><p class="t-body">Each page gets its own title and description, loads fast and is structured so Google can tell what you do and where.</p></article>
<article class="card"><span class="card__num">04</span><h3 class="t-display-sm">Google Business Profile</h3><p class="t-body">If you have a profile, I complete it and link it to the site. If you do not, I create it with you.</p></article>
<article class="card"><span class="card__num">05</span><h3 class="t-display-sm">Put live and hosted</h3><p class="t-body">I publish the site on your domain with a secure connection and look after the hosting. Nothing technical lands on your desk.</p></article>
<article class="card"><span class="card__num">06</span><h3 class="t-display-sm">Changes by message</h3><p class="t-body">A new photo, a new price, new opening hours: send it on WhatsApp or by email. What is included is agreed on the call.</p></article>
</div>
<p class="t-body lf-links" style="margin-top:28px">{inline('Read how the cost works on the <a href="/website-cost-australia">Australian website cost guide</a>, or see live work for <a href="/tradie-websites">tradies</a>, <a href="/beauty-salon-websites">beauty studios</a> and <a href="/ndis-provider-websites">NDIS providers</a>. Every <a href="/industries">industry</a> and <a href="/locations">location</a> I work in has its own page, and the <a href="/guides/">guides</a> answer the questions owners ask before they start.', "/website-design")}</p>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ Recent work</span><h2 class="t-display-lg">Live Australian websites.</h2></div>
{work_tiles([c for c in CLIENTS if c["au"]][:6])}
</div></section>
<section class="section"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">Website design, answered simply.</h2></div>
{faq_html(faqs)}
</div></div></section>
{cta_band("Your new website.<br><em>Before you pay a cent.</em>", "Tell me what you do and where you work. The first thing you get back is your own site to look at.")}"""
    schemas = [
        BUSINESS,
        crumbs_ld([("/", "Home"), ("/website-design", "Website design")], "/website-design"),
        service_schema("Website design for Australian small businesses",
                       "Custom websites for Australian small businesses, built before you pay.", AU, "/website-design"),
        faq_ld(faqs),
    ]
    write_page("website-design.html", page(
        "/website-design",
        "Website design for small businesses | Next Digital Level",
        "Custom website design for Australian small businesses. I build your site first and you only pay if you love it: one payment, no monthly fees.",
        "", body, schemas, "Website design for Australian small businesses"))

    # about
    about_faqs = [
        ("Who will I talk to?",
         "Amin Hamdi, founder of Next Digital Level. There is no salesperson and no middleman. You deal with him from the first message to launch day."),
        ("Where is the studio?",
         "The studio is Swiss. Most clients are in Australia. Everything happens by phone, WhatsApp or video call. The Australian number is +61 488 894 068."),
        ("Do I pay before I see the website?",
         "No. Amin builds the site first and sends the link. A custom small-business website is $500 AUD in general. You pay once, and only if you love it."),
        ("Who is this for?",
         "Owners who want a site that names the job and the suburb, then makes it easy to call. That includes trades, salons, care providers, cafes, cleaners and shops."),
        ("Can I see sites you have already built?",
         "Yes. Open the live client sites from the work section, or read a case study such as Greenedge Fencing in Tarneit or My Massage Guy in Albury."),
    ]
    body = hero(
        "/ About",
        "A Swiss studio.<br><em>Australian small businesses.</em>",
        "Next Digital Level is a Swiss web studio founded by Amin Hamdi. Most clients are in Australia. You talk directly to Amin, from the first message to launch day.",
        [("/", "Home"), (None, "About")],
    )
    body += f"""<section class="section"><div class="container">
<div class="studio">
<div class="studio__copy reveal">
<span class="eyebrow">/ The studio</span>
<h2 class="t-display-lg">One person to talk to.</h2>
<p class="t-body-lg">Amin has built websites for small businesses for 5 years, in Australia and in Switzerland. His clients include fencers, pool technicians, beauty studios, NDIS providers and a coffee roaster in Noosa.</p>
<p class="t-body">No salesperson, no middleman. Everything happens by phone, WhatsApp or video call, at a time that suits you. The Australian number is +61 488 894 068. Email is contact@nextdigitalevel.com. He answers in English or French, seven days a week.</p>
<div class="founder">
<span class="founder__mono founder__mono--photo" aria-hidden="true"><img class="founder__img" src="/images/amin.jpg" alt="" width="160" height="160" loading="lazy" decoding="async" onerror="this.remove()">AH</span>
<div class="founder__id"><b>Amin Hamdi</b><span>Founder · Switzerland</span></div>
<div class="founder__stat"><b>5.0 ★</b><span>Google rating</span></div>
</div>
</div>
<div class="studio__tenets stagger">
<figure class="studio__portrait reveal"><img src="/images/amin.jpg" alt="Amin Hamdi, founder of Next Digital Level" width="500" height="500" loading="lazy" decoding="async" onerror="this.closest('figure').remove()"><figcaption><b>Amin Hamdi</b><span>Founder · the person you talk to</span></figcaption></figure>
<div class="tenet"><span class="tenet__n">I</span><b>Build first</b><p>Amin would rather send you a finished site than a proposal. You judge the real thing.</p></div>
<div class="tenet"><span class="tenet__n">II</span><b>Built for Australian small businesses</b><p>Trades, beauty, NDIS, cafés, cleaners and shops. Live client sites in Melbourne, Sydney, the Gold Coast and beyond.</p></div>
<div class="tenet"><span class="tenet__n">III</span><b>One payment</b><p>No subscription and no lock-in. Your website belongs to you.</p></div>
<div class="tenet"><span class="tenet__n">IV</span><b>Easy to reach</b><p>Call, message or email, any day of the week. He answers in English or French.</p></div>
</div>
</div>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ The story</span><h2 class="t-display-lg">Why the site is built<br><em>before anyone pays.</em></h2></div>
<div class="prose">
<p class="t-body">Amin started Next Digital Level to build websites for small businesses. The public site now speaks to Australian owners: tradies, salons, NDIS providers, cafes, cleaners and shops. The studio is still Swiss. The work is remote. You do not need to sit in a meeting room to get a site.</p>
<p class="t-body">The offer is simple because the risk sits with the studio. Amin builds the website first. You open it on your phone. If you love it, you pay once. If you do not, you owe nothing. A custom small business website is $500 AUD in general. There are no monthly fees from him. Hosting and the secure connection are included. You own the domain and the code as well as the site.</p>
<p class="t-body">He writes the pages from what you send: services, suburbs, prices if you want them shown, and photos from your phone. Each page gets a title and description. The Google Business Profile is created or completed, then linked to the site. Small changes after launch, such as a new photo or price, are agreed on the call.</p>
</div>
</div></section>
<section class="section"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ How it works</span><h2 class="t-display-lg">Built first.<br><em>Paid only if you love it.</em></h2></div>
<div class="grid grid--3 stagger">
<article class="card"><span class="card__num">01</span><h3 class="t-display-sm">Your site, built first</h3><p class="t-body">Send your business name, services, suburbs and a few photos. Amin builds the website and sends you the link. You have paid nothing so far.</p></article>
<article class="card"><span class="card__num">02</span><h3 class="t-display-sm">You check it on your phone</h3><p class="t-body">Read the towns, tap the call button, and say what to change: a line, a photo, a colour. He adjusts it until you love it.</p></article>
<article class="card"><span class="card__num">03</span><h3 class="t-display-sm">Live on your domain</h3><p class="t-body">The site goes live on your own domain, linked to your Google Business Profile. You pay once, only if you love it. From first chat to live site usually takes less than 48 hours.</p></article>
</div>
<p class="t-body" style="margin-top:28px">A bigger job can change the scope: a long catalogue, bookings, or many suburb pages. Ask in the first chat. The <a href="/website-cost-australia">website cost guide</a> sets out the $500 AUD general price and what can change it. The <a href="/website-design">website design page</a> lists what is included.</p>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ Who it is for</span><h2 class="t-display-lg">Australian small businesses<br><em>that live on local clients.</em></h2></div>
<div class="prose">
<p class="t-body">The work is for owners who want a site that names the job and the suburb, then makes it easy to call. Location pages cover places where a client site is already live, including <a href="/web-design-melbourne">Melbourne</a>, <a href="/web-design-sydney">Sydney</a>, <a href="/web-design-tarneit">Tarneit and Truganina</a> and <a href="/web-design-albury">Albury and Wodonga</a>. Industry pages include <a href="/tradie-websites">tradies</a>, <a href="/landscaping-lawn-care-websites">landscaping and lawn care</a>, <a href="/beauty-salon-websites">beauty salons</a> and <a href="/ndis-provider-websites">NDIS providers</a>. The full lists are on <a href="/locations">locations</a> and <a href="/industries">industries</a>.</p>
<p class="t-body">Open the work itself before you message. <a href="/work/greenedge-fencing/">Greenedge Fencing</a> has 19 pages from bases in Tarneit and Epping. <a href="/work/my-massage-guy/">My Massage Guy</a> is a one-person practice in Glenroy, near Albury. <a href="/work/just-quality-lawn-care/">Just Quality Lawn Care</a> fits seven garden services on one page. <a href="/work/jolly-nail-printing/">Jolly Nail Printing</a> explains a self-serve nail machine in Hoppers Crossing. All twenty-one live sites are linked from <a href="/#work">the work section</a>.</p>
<p class="t-body lf-links">See <a href="/reviews">Google reviews</a>, the <a href="/website-design">website design service</a> and the <a href="/website-cost-australia">Australian website cost guide</a>. Amin also writes <a href="/guides/">plain guides</a> for owners who want to understand Google, domains and website costs before they spend anything.</p>
</div>
</div></section>
<section class="section"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">About the studio, answered simply.</h2></div>
{faq_html(about_faqs)}
</div></div></section>
{cta_band("Talk to Amin.<br><em>See your site first.</em>", "Message me on WhatsApp or call. You deal with me directly, and you see your site before you decide anything.")}"""
    schemas = [
        BUSINESS,
        crumbs_ld([("/", "Home"), ("/about", "About")], "/about"),
        faq_ld(about_faqs),
    ]
    write_page("about.html", page(
        "/about",
        "About Next Digital Level | Websites built before you pay",
        "Amin Hamdi builds custom websites for Australian small businesses. Swiss studio, $500 AUD in general, and you see the site before you pay.",
        "", body, schemas, "About Next Digital Level"))


# The industry, location, case study, guide and hub pages are built from scripts/content/*.json
# by the long-form section further down (build_content).


# ════════════════════════════════════════════════════════════════════════════
# Long-form pages: industry, location, case study, guide, cost guide and hubs.
# The words live in scripts/content/**/*.json (format: scripts/content/README.md);
# this section renders them with the site's own components.
# ════════════════════════════════════════════════════════════════════════════

CONTENT = ROOT / "scripts" / "content"
TODAY = datetime.date.today().isoformat()
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
CLIENT_BY_SLUG = {c["slug"]: c for c in CLIENTS}
SPECS = {}          # path -> spec, filled by load_content()
DROPPED_LINKS = []  # (page, href) for links whose target does not exist yet

# Short labels for the "related pages" pills.
LABELS = {
    "/website-design": "Website design",
    "/website-cost-australia": "Website cost in Australia",
    "/about": "About Amin",
    "/reviews": "Google reviews",
    "/industries": "All industries",
    "/locations": "All locations",
    "/guides/": "All guides",
    "/tradie-websites": "Tradie websites",
    "/beauty-salon-websites": "Beauty salon websites",
    "/ndis-provider-websites": "NDIS provider websites",
    "/cafe-hospitality-websites": "Café and hospitality websites",
    "/cleaning-business-websites": "Cleaning business websites",
    "/pool-service-websites": "Pool service websites",
    "/massage-therapist-websites": "Massage therapist websites",
    "/landscaping-lawn-care-websites": "Landscaping and lawn care websites",
    "/online-shop-websites": "Online shop websites",
    "/migration-agent-websites": "Migration agent websites",
    "/wedding-event-websites": "Wedding and event websites",
    "/web-design-melbourne": "Web design Melbourne",
    "/web-design-sydney": "Web design Sydney",
    "/web-design-gold-coast": "Web design Gold Coast",
    "/web-design-werribee": "Web design Werribee",
    "/web-design-tarneit": "Web design Tarneit",
    "/web-design-altona": "Web design Altona",
    "/web-design-noosa": "Web design Noosa",
    "/web-design-albury": "Web design Albury",
    "/web-design-macarthur": "Web design Macarthur",
    "/web-design-western-sydney": "Web design Western Sydney",
    "/guides/do-tradies-need-a-website": "Guide: do tradies need a website?",
    "/guides/wix-vs-custom-website": "Guide: Wix or a custom website?",
    "/guides/get-your-business-on-google-maps": "Guide: get on Google Maps",
    "/guides/how-long-to-appear-on-google": "Guide: how long to appear on Google",
    "/guides/register-com-au-domain": "Guide: register a .com.au domain",
    "/guides/ndis-provider-website-checklist": "Guide: NDIS provider website checklist",
    "/guides/google-shopping-free-listings-australia": "Guide: Google Shopping free listings",
    "/guides/questions-to-ask-a-web-designer": "Guide: questions to ask a web designer",
}

# Pills at the foot of each page. Targets that are not built yet are skipped.
RELATED = {
    "/tradie-websites": ["/landscaping-lawn-care-websites", "/pool-service-websites", "/cleaning-business-websites", "/web-design-tarneit", "/web-design-macarthur", "/web-design-gold-coast", "/guides/do-tradies-need-a-website", "/guides/get-your-business-on-google-maps", "/website-cost-australia"],
    "/beauty-salon-websites": ["/massage-therapist-websites", "/web-design-altona", "/web-design-werribee", "/guides/wix-vs-custom-website", "/guides/get-your-business-on-google-maps", "/website-cost-australia"],
    "/ndis-provider-websites": ["/guides/ndis-provider-website-checklist", "/web-design-western-sydney", "/web-design-melbourne", "/guides/questions-to-ask-a-web-designer", "/website-cost-australia"],
    "/cafe-hospitality-websites": ["/online-shop-websites", "/web-design-noosa", "/wedding-event-websites", "/guides/google-shopping-free-listings-australia", "/guides/get-your-business-on-google-maps", "/website-cost-australia"],
    "/cleaning-business-websites": ["/web-design-western-sydney", "/web-design-sydney", "/tradie-websites", "/guides/get-your-business-on-google-maps", "/guides/how-long-to-appear-on-google", "/website-cost-australia"],
    "/pool-service-websites": ["/tradie-websites", "/landscaping-lawn-care-websites", "/web-design-macarthur", "/web-design-sydney", "/guides/how-long-to-appear-on-google", "/guides/do-tradies-need-a-website"],
    "/massage-therapist-websites": ["/beauty-salon-websites", "/web-design-albury", "/guides/get-your-business-on-google-maps", "/guides/wix-vs-custom-website", "/website-cost-australia"],
    "/landscaping-lawn-care-websites": ["/tradie-websites", "/pool-service-websites", "/web-design-tarneit", "/web-design-melbourne", "/website-cost-australia", "/about", "/guides/do-tradies-need-a-website"],
    "/online-shop-websites": ["/cafe-hospitality-websites", "/web-design-noosa", "/guides/google-shopping-free-listings-australia", "/guides/wix-vs-custom-website", "/website-cost-australia"],
    "/migration-agent-websites": ["/ndis-provider-websites", "/website-design", "/guides/questions-to-ask-a-web-designer", "/guides/register-com-au-domain", "/website-cost-australia"],
    "/wedding-event-websites": ["/web-design-tarneit", "/beauty-salon-websites", "/cafe-hospitality-websites", "/guides/questions-to-ask-a-web-designer", "/guides/wix-vs-custom-website"],
    "/web-design-melbourne": ["/guides/ndis-provider-website-checklist", "/web-design-werribee", "/web-design-tarneit", "/web-design-altona", "/beauty-salon-websites", "/ndis-provider-websites", "/landscaping-lawn-care-websites", "/guides/get-your-business-on-google-maps"],
    "/web-design-sydney": ["/web-design-western-sydney", "/web-design-macarthur", "/cleaning-business-websites", "/ndis-provider-websites", "/pool-service-websites", "/guides/how-long-to-appear-on-google"],
    "/web-design-gold-coast": ["/web-design-noosa", "/tradie-websites", "/cafe-hospitality-websites", "/guides/do-tradies-need-a-website", "/guides/get-your-business-on-google-maps"],
    "/web-design-werribee": ["/web-design-tarneit", "/web-design-altona", "/web-design-melbourne", "/beauty-salon-websites", "/guides/get-your-business-on-google-maps", "/guides/how-long-to-appear-on-google"],
    "/web-design-tarneit": ["/web-design-werribee", "/web-design-melbourne", "/landscaping-lawn-care-websites", "/wedding-event-websites", "/website-cost-australia", "/about"],
    "/web-design-altona": ["/web-design-werribee", "/web-design-melbourne", "/beauty-salon-websites", "/guides/get-your-business-on-google-maps", "/guides/wix-vs-custom-website"],
    "/web-design-noosa": ["/web-design-gold-coast", "/cafe-hospitality-websites", "/online-shop-websites", "/guides/google-shopping-free-listings-australia", "/website-cost-australia"],
    "/web-design-albury": ["/massage-therapist-websites", "/web-design-melbourne", "/website-cost-australia", "/about", "/guides/get-your-business-on-google-maps", "/guides/how-long-to-appear-on-google"],
    "/web-design-macarthur": ["/web-design-sydney", "/web-design-western-sydney", "/pool-service-websites", "/tradie-websites", "/guides/how-long-to-appear-on-google"],
    "/web-design-western-sydney": ["/web-design-sydney", "/web-design-macarthur", "/cleaning-business-websites", "/ndis-provider-websites", "/guides/ndis-provider-website-checklist", "/guides/get-your-business-on-google-maps"],
    "/guides/do-tradies-need-a-website": ["/tradie-websites", "/landscaping-lawn-care-websites", "/pool-service-websites", "/website-cost-australia", "/guides/get-your-business-on-google-maps"],
    "/guides/wix-vs-custom-website": ["/website-design", "/website-cost-australia", "/online-shop-websites", "/beauty-salon-websites", "/guides/questions-to-ask-a-web-designer"],
    "/guides/get-your-business-on-google-maps": ["/web-design-melbourne", "/cleaning-business-websites", "/massage-therapist-websites", "/locations", "/guides/how-long-to-appear-on-google"],
    "/guides/how-long-to-appear-on-google": ["/pool-service-websites", "/web-design-macarthur", "/web-design-western-sydney", "/beauty-salon-websites", "/guides/get-your-business-on-google-maps"],
    "/guides/register-com-au-domain": ["/website-design", "/website-cost-australia", "/migration-agent-websites", "/guides/questions-to-ask-a-web-designer"],
    "/guides/ndis-provider-website-checklist": ["/ndis-provider-websites", "/web-design-western-sydney", "/web-design-melbourne", "/guides/questions-to-ask-a-web-designer"],
    "/guides/google-shopping-free-listings-australia": ["/online-shop-websites", "/cafe-hospitality-websites", "/web-design-noosa", "/guides/wix-vs-custom-website"],
    "/guides/questions-to-ask-a-web-designer": ["/website-design", "/website-cost-australia", "/about", "/industries", "/guides/register-com-au-domain"],
    "/website-cost-australia": ["/website-design", "/about", "/guides/wix-vs-custom-website", "/guides/do-tradies-need-a-website", "/guides/questions-to-ask-a-web-designer", "/industries", "/locations"],
    "/industries": ["/locations", "/guides/", "/website-design", "/website-cost-australia"],
    "/locations": ["/industries", "/guides/", "/website-design", "/website-cost-australia"],
    "/guides/": ["/industries", "/locations", "/website-design", "/website-cost-australia"],
}

# Industry and location pages each case study links to.
CASE_LINKS = {
    "greenedge-fencing": ["/tradie-websites", "/landscaping-lawn-care-websites", "/web-design-tarneit", "/web-design-melbourne", "/about"],
    "immaculate-pool-services": ["/pool-service-websites", "/tradie-websites", "/web-design-macarthur", "/web-design-sydney", "/about"],
    "bluetech-sanitaire": ["/tradie-websites", "/about"],
    "noosa-food-and-coffee": ["/cafe-hospitality-websites", "/online-shop-websites", "/web-design-noosa", "/about"],
    "care-united-group": ["/ndis-provider-websites", "/web-design-western-sydney", "/web-design-sydney", "/about"],
    "my-massage-guy": ["/massage-therapist-websites", "/web-design-albury", "/about"],
    "genesis-beauty-lounge": ["/beauty-salon-websites", "/web-design-melbourne", "/about"],
    "chars-beauty-room": ["/beauty-salon-websites", "/web-design-altona", "/web-design-melbourne", "/about"],
    "jolly-nail-printing": ["/beauty-salon-websites", "/web-design-werribee", "/web-design-melbourne", "/about"],
    "trident-cross-marine": ["/tradie-websites", "/web-design-gold-coast", "/about"],
    "talofa-support-services": ["/ndis-provider-websites", "/web-design-melbourne", "/about"],
    "ej-carpet-cleaning": ["/cleaning-business-websites", "/web-design-western-sydney", "/web-design-sydney", "/about"],
    "mama-africa-beauty": ["/beauty-salon-websites", "/about"],
    "gs-service": ["/tradie-websites", "/about"],
    "just-quality-lawn-care": ["/landscaping-lawn-care-websites", "/tradie-websites", "/web-design-melbourne", "/about"],
    "all-in-1-party-world": ["/wedding-event-websites", "/web-design-tarneit", "/web-design-melbourne", "/about"],
    "christus-jewelry": ["/online-shop-websites", "/about"],
    "the-visa-centre": ["/migration-agent-websites", "/about"],
    "ortensia-wedding": ["/wedding-event-websites", "/about"],
    "citiport": ["/about"],
    "everest-badminton": ["/about"],
}

_TAG = re.compile(r"(<[^>]+>)")
_A = re.compile(r'<a href="([^"]+)"([^>]*)>(.*?)</a>', re.S)


def long_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def smart(text):
    """Curly apostrophes and quotes in the words, bare ampersands escaped. Tags are left alone."""
    out = []
    for part in _TAG.split(text):
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
            continue
        part = re.sub(r"&(?!(?:[a-zA-Z]+|#\d+);)", "&amp;", part)
        part = part.replace("'", "’")
        part = re.sub(r'"([^"]*)"', "“\\1”", part)
        out.append(part)
    return "".join(out)


def plain(text):
    """The same words without tags, for structured data and the head."""
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", smart(text)))).strip()


def attr(text):
    return _html.escape(plain(text), quote=True)


def rel_for(path):
    """File a clean address is served from."""
    if path == "/":
        return "index.html"
    if path.endswith("/"):
        return path.strip("/") + "/index.html"
    return path.lstrip("/") + ".html"


def link_ok(href):
    if not href.startswith("/"):
        return True
    path = href.split("#")[0].split("?")[0]
    if path in SPECS or path == "/":
        return True
    rel = rel_for(path)
    return (ROOT / rel).is_file()


def inline(text, where=""):
    """Words as HTML. An internal link to a page that is not built yet is shown as plain words."""
    def sub(m):
        href, rest, label = m.group(1), m.group(2), m.group(3)
        if href.startswith("/"):
            if link_ok(href):
                return m.group(0)
            DROPPED_LINKS.append((where, href))
            return label
        return f'<a href="{href}" target="_blank" rel="noopener noreferrer"{rest}>{label}</a>'
    return _A.sub(sub, smart(text))


def render_table(t, where):
    head = t["head"]
    cap = f'<caption>{inline(t["caption"], where)}</caption>' if t.get("caption") else ""
    ths = "".join(f'<th scope="col">{inline(h, where)}</th>' for h in head)
    rows = []
    for row in t["rows"]:
        cells = [f'<th scope="row">{inline(row[0], where)}</th>']
        for label, cell in zip(head[1:], row[1:]):
            cells.append(f'<td data-label="{attr(label)}">{inline(cell, where)}</td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    note = f'<p class="lf-src">{inline(t["note"], where)}</p>' if t.get("note") else ""
    return (f'<div class="tbl-wrap"><table class="tbl tbl--stack">{cap}<thead><tr>{ths}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>{note}')


def render_source(src):
    return (f'<p class="lf-src">Source: <a href="{src["url"]}" target="_blank" rel="noopener noreferrer">{smart(src["name"])}</a>, '
            f'checked {long_date(src["checked"])}.</p>')


def render_blocks(blocks, where):
    out = []
    for b in blocks:
        if "p" in b:
            out.append(f'<p>{inline(b["p"], where)}</p>')
        elif "h3" in b:
            out.append(f'<h3>{inline(b["h3"], where)}</h3>')
        elif "ul" in b:
            out.append("<ul>" + "".join(f"<li>{inline(x, where)}</li>" for x in b["ul"]) + "</ul>")
        elif "ol" in b:
            out.append("<ol>" + "".join(f"<li>{inline(x, where)}</li>" for x in b["ol"]) + "</ol>")
        elif "table" in b:
            out.append(render_table(b["table"], where))
        elif "note" in b:
            out.append(f'<p class="lf-note">{inline(b["note"], where)}</p>')
        elif "source" in b:
            out.append(render_source(b["source"]))
        else:
            raise SystemExit(f"{where}: unknown block {list(b)}")
    return "\n".join(out)


def lf_head(sec, where, size="lg"):
    eye = f'<span class="eyebrow">{smart(sec["eyebrow"])}</span>' if sec.get("eyebrow") else ""
    intro = f'<p class="t-body-lg">{inline(sec["intro"], where)}</p>' if sec.get("intro") else ""
    return f'<div class="sec-head reveal">{eye}<h2 class="t-display-{size}">{smart(sec["h2"])}</h2>{intro}</div>'


def lf_section(inner, soft=False, extra=""):
    cls = "section section--lf" + (" section--soft" if soft else "") + (f" {extra}" if extra else "")
    return f'<section class="{cls}"><div class="container">\n{inner}\n</div></section>\n'


def client_row(item, where):
    c = CLIENT_BY_SLUG[item["slug"]]
    href = f'/work/{c["slug"]}/'
    host = c["url"].replace("https://", "").replace("www.", "").rstrip("/")
    return (
        f'<article class="crow">'
        f'<a class="crow__shot" href="{href}" aria-label="{attr(c["full"])} case study">'
        f'<img src="/assets/work/{c["img"]}-sm.webp" srcset="/assets/work/{c["img"]}-sm.webp 720w, /assets/work/{c["img"]}.webp 1280w" '
        f'sizes="(max-width: 820px) 92vw, 440px" width="720" height="500" loading="lazy" decoding="async" '
        f'alt="Home page of the {attr(c["full"])} website"></a>'
        f'<div class="crow__body"><p class="crow__meta">{smart(c["industry"])} · {smart(c["location"])}</p>'
        f'<h3 class="t-display-sm">{smart(c["full"])}</h3>'
        f'<div class="prose">{render_blocks(item["body"], where)}</div>'
        f'<p class="crow__links"><a class="tlink" href="{href}">Read the case study</a>'
        f'<a class="tlink" href="{c["url"]}" target="_blank" rel="noopener noreferrer">{host}</a></p></div></article>'
    )


def render_section(sec, where, soft):
    kind = sec["kind"]
    if kind == "text":
        inner = f'<div class="split">{lf_head(sec, where)}<div class="prose">\n{render_blocks(sec["body"], where)}\n</div></div>'
    elif kind == "cards":
        n = len(sec["cards"])
        cols = {2: 2, 4: 2}.get(n, 3)
        cards = "".join(
            f'<article class="card"><span class="card__num">{i:02d}</span><h3 class="t-display-sm">{smart(c["h"])}</h3>'
            f'<p class="t-body">{inline(c["p"], where)}</p></article>'
            for i, c in enumerate(sec["cards"], 1)
        )
        inner = f'{lf_head(sec, where)}<div class="grid grid--{cols} stagger">{cards}</div>'
    elif kind == "clients":
        rows = "".join(client_row(item, where) for item in sec["items"])
        inner = f'{lf_head(sec, where)}<div class="crows">{rows}</div>'
    elif kind == "steps":
        steps = "".join(
            f'<li><span class="lsteps__n">{i:02d}</span><h3 class="t-display-sm">{smart(s["h"])}</h3>'
            f'<p class="t-body">{inline(s["p"], where)}</p></li>'
            for i, s in enumerate(sec["steps"], 1)
        )
        after = f'<div class="prose lsteps__after">{render_blocks(sec["after"], where)}</div>' if sec.get("after") else ""
        inner = f'{lf_head(sec, where)}<ol class="lsteps">{steps}</ol>{after}'
    else:
        raise SystemExit(f"{where}: unknown section kind {kind}")
    return lf_section(inner, soft)


def faq_block(spec, where, soft):
    pairs = [(smart(f["q"]), inline(f["a"], where)) for f in spec["faqs"]]
    head = {"eyebrow": "/ Questions", "h2": spec.get("faq_heading", "Asked often.")}
    inner = f'<div class="faq-layout">{lf_head(head, where)}{faq_html(pairs)}</div>'
    return lf_section(inner, soft)


def faq_schema(spec):
    return faq_ld([(plain(f["q"]), plain(f["a"])) for f in spec["faqs"]])


def related_block(paths, where, extra_links=()):
    pills = []
    for p in paths:
        if link_ok(p):
            pills.append(f'<a href="{p}">{smart(LABELS[p])}</a>')
    for href, label in extra_links:
        pills.append(f'<a href="{href}">{smart(label)}</a>')
    if not pills:
        return ""
    return ('<section class="section lf-related"><div class="container">'
            '<span class="eyebrow">/ Related pages</span>'
            f'<nav class="related" aria-label="Related pages">{"".join(pills)}</nav></div></section>\n')


def lf_cta(spec):
    return cta_band(smart(spec["cta"]["title"]), smart(spec["cta"]["lead"]))


def lf_page(spec, body, schemas, og_type="website", extra_head=""):
    path = spec["path"]
    out = page(path, attr(spec["title"]), attr(spec["description"]), "", body, schemas, attr(spec.get("og_title", spec["title"])))
    if og_type != "website":
        out = out.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{og_type}">{extra_head}', 1)
    write_page(rel_for(path), out)


def hub_crumb(kind):
    hub = {"industry": ("/industries", "Industries"), "location": ("/locations", "Locations"),
           "guide": ("/guides/", "Guides"), "cost": ("/guides/", "Guides")}[kind]
    return [hub] if link_ok(hub[0]) else []


def build_service(spec):
    """Industry and location pages."""
    path = spec["path"]
    crumbs = [("/", "Home")] + hub_crumb(spec["type"]) + [(None, spec["crumb"])]
    body = hero(smart(spec["eyebrow"]), smart(spec["h1"]), inline(spec["lead"], path), crumbs)
    soft = False
    for sec in spec["sections"]:
        body += render_section(sec, path, soft)
        soft = not soft
    body += faq_block(spec, path, soft)
    body += related_block(RELATED.get(path, []), path)
    body += lf_cta(spec)
    if spec["type"] == "location":
        area = [{"@type": "Place", "name": n} for n in spec["areas"]]
    else:
        area = AU
    schemas = [
        BUSINESS,
        crumbs_ld(crumbs, path),
        service_schema(spec["crumb"], plain(spec["lead"]), area, path),
        faq_schema(spec),
    ]
    lf_page(spec, body, schemas)


CASE_PARTS = [
    ("business", "/ The business", "The business"),
    ("needed", "/ The brief", "What it needed"),
    ("built", "/ The build", "What I built"),
    ("after", "/ After launch", "What happened after launch"),
]


def build_case(spec):
    c = CLIENT_BY_SLUG[spec["slug"]]
    path = f'/work/{c["slug"]}/'
    spec["path"] = path
    host = c["url"].replace("https://", "").replace("www.", "").rstrip("/")
    crumbs = [("/", "Home"), ("/#work", "Our work"), (None, c["full"])]
    body = f"""<section class="hero inner-hero page-hero">
<div class="hero__aura" aria-hidden="true"></div>
<div class="container hero__inner">
{crumbs_html([(h, smart(l)) for h, l in crumbs])}
<span class="eyebrow">/ Case study</span>
<h1 class="t-display-xl hero__title">{smart(c["full"])}</h1>
<p class="t-body-lg hero__lead">{inline(spec["lead"], path)}</p>
<div class="hero__actions"><a class="btn btn--primary btn--lg" href="{c["url"]}" target="_blank" rel="noopener noreferrer">Visit the live site{ARROW}</a><a class="btn btn--ghost btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer">{WA}See my site for free</a></div>
</div>
</section>
<section class="section section--lf"><div class="container">
<figure class="case-shot reveal"><img src="/assets/work/{c["img"]}.webp" srcset="/assets/work/{c["img"]}-sm.webp 720w, /assets/work/{c["img"]}.webp 1280w" sizes="(max-width: 900px) 92vw, 1100px" width="1280" height="889" alt="Home page of the {attr(c["full"])} website, built by Next Digital Level" decoding="async"></figure>
<div class="case-meta" style="margin-top:22px">
<div><span>Industry</span><b>{smart(c["industry"])}</b></div>
<div><span>Location</span><b>{smart(c["location"])}</b></div>
<div><span>Live site</span><b><a href="{c["url"]}" target="_blank" rel="noopener noreferrer">{host}</a></b></div>
</div>
</div></section>
"""
    rows = []
    for key, eyebrow, h2 in CASE_PARTS:
        if spec.get(key):
            head = {"eyebrow": eyebrow, "h2": h2}
            rows.append(f'<div class="split">{lf_head(head, path, "md")}<div class="prose">\n{render_blocks(spec[key], path)}\n</div></div>')
    live = (f'<div class="case-live"><div><span class="eyebrow">/ The live site</span>'
            f'<p class="t-body-lg">{inline(spec["live"], path)}</p></div>'
            f'<a class="btn btn--primary btn--lg" href="{c["url"]}" target="_blank" rel="noopener noreferrer">Open {host}{ARROW}</a></div>')
    body += lf_section("\n".join(rows) + "\n" + live, True, "case-body")
    body += related_block(CASE_LINKS.get(c["slug"], []) + ["/website-design"], path, [("/#work", "All our work")])
    body += lf_cta(spec)
    first = next(b["p"] for b in spec["business"] if "p" in b)
    creative = {
        "@context": "https://schema.org",
        "@type": "CreativeWork",
        "name": f'{c["full"]} website',
        "url": SITE + path,
        "image": f'{SITE}/assets/work/{c["img"]}.webp',
        "description": plain(first),
        "creator": {"@id": f"{SITE}/#business"},
        "genre": c["industry"],
        "about": {"@type": "Organization", "name": c["full"], "url": c["url"]},
    }
    schemas = [
        BUSINESS,
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Our work", "item": SITE + "/#work"},
                {"@type": "ListItem", "position": 3, "name": c["full"], "item": SITE + path},
            ],
        },
        creative,
    ]
    spec.setdefault("og_title", f'{c["full"]} case study')
    lf_page(spec, body, schemas)


def byline(spec, word="Published"):
    iso = spec["published"]
    upd = spec.get("updated")
    extra = (f'<span class="byline__sep" aria-hidden="true"></span><span>Updated <time datetime="{upd}">{long_date(upd)}</time></span>'
             if upd and upd != iso else "")
    return ('<div class="byline"><img class="byline__img" src="/images/amin.jpg" alt="" width="44" height="44" decoding="async">'
            '<span>By <a href="/about">Amin Hamdi</a>, founder of Next Digital Level</span>'
            f'<span class="byline__sep" aria-hidden="true"></span><span>{word} <time datetime="{iso}">{long_date(iso)}</time></span>{extra}</div>')


def article_schema(spec, path):
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": plain(spec["h1"]),
        "description": plain(spec["description"]),
        "datePublished": spec["published"],
        "dateModified": spec.get("updated", spec["published"]),
        "inLanguage": "en-AU",
        "mainEntityOfPage": SITE + path,
        "image": f"{SITE}/assets/social-preview.png",
        "author": {"@type": "Person", "name": "Amin Hamdi", "url": f"{SITE}/about", "jobTitle": "Founder, Next Digital Level"},
        "publisher": {"@id": f"{SITE}/#business"},
    }


def build_guide(spec):
    """Guides, and the cost guide (type "cost"), share the article layout."""
    path = spec["path"]
    is_cost = spec["type"] == "cost"
    crumbs = [("/", "Home")] + hub_crumb(spec["type"]) + [(None, spec["crumb"])]
    actions = ""
    if is_cost:
        actions = (f'<div class="hero__actions"><a class="btn btn--primary btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">{WA}See my site for free</a>'
                   f'<a class="btn btn--ghost btn--lg" href="tel:+61488894068">Call +61 488 894 068{ARROW}</a></div>')
    body = f"""<section class="hero inner-hero page-hero guide-hero">
<div class="hero__aura" aria-hidden="true"></div>
<div class="container hero__inner">
{crumbs_html([(h, smart(l)) for h, l in crumbs])}
<span class="eyebrow">{smart(spec.get("eyebrow", "/ Guide"))}</span>
<h1 class="t-display-xl hero__title">{smart(spec["h1"])}</h1>
<p class="t-body-lg hero__lead">{inline(spec["answer"], path)}</p>
{byline(spec)}
{actions}
</div>
</section>
"""
    toc = "".join(f'<li><a href="#{s["id"]}">{smart(s.get("toc", s["h2"]))}</a></li>' for s in spec["sections"])
    if spec.get("faqs"):
        toc += '<li><a href="#questions">Questions and answers</a></li>'
    parts = []
    for s in spec["sections"]:
        parts.append(f'<h2 id="{s["id"]}">{smart(s["h2"])}</h2>\n{render_blocks(s["body"], path)}')
    sources = ""
    if spec.get("sources"):
        items = "".join(
            f'<li><a href="{s["url"]}" target="_blank" rel="noopener noreferrer">{smart(s["name"])}</a>, checked {long_date(s["checked"])}</li>'
            for s in spec["sources"]
        )
        sources = f'<div class="lf-sources"><span class="eyebrow">/ Sources checked</span><ol>{items}</ol></div>'
    inner = (f'<div class="guide"><aside class="guide__toc" aria-label="On this page"><span class="eyebrow">/ On this page</span><ol>{toc}</ol></aside>'
             f'<article class="guide__body prose">\n{chr(10).join(parts)}\n{sources}</article></div>')
    body += lf_section(inner)
    if spec.get("faqs"):
        body += faq_block(spec, path, True).replace('<section class="section section--lf section--soft">', '<section class="section section--lf section--soft" id="questions">', 1)
    body += related_block(RELATED.get(path, []), path)
    body += lf_cta(spec)
    schemas = [BUSINESS, crumbs_ld(crumbs, path), article_schema(spec, path)]
    if is_cost:
        schemas.append(service_schema("Custom small business website", plain(spec["answer"]), AU, path))
    if spec.get("faqs"):
        schemas.append(faq_schema(spec))
    extra = (f'\n<meta property="article:published_time" content="{spec["published"]}">'
             f'\n<meta property="article:modified_time" content="{spec.get("updated", spec["published"])}">'
             '\n<meta property="article:author" content="Amin Hamdi">')
    lf_page(spec, body, schemas, "article", extra)


def build_hub(spec):
    path = spec["path"]
    crumbs = [("/", "Home"), (None, spec["crumb"])]
    body = f"""<section class="hero inner-hero page-hero">
<div class="hero__aura" aria-hidden="true"></div>
<div class="container hero__inner">
{crumbs_html(crumbs)}
<span class="eyebrow">{smart(spec["eyebrow"])}</span>
<h1 class="t-display-xl hero__title">{smart(spec["h1"])}</h1>
<p class="t-body-lg hero__lead">{inline(spec["lead"], path)}</p>
</div>
</section>
"""
    listed = []
    soft = False
    for g in spec["groups"]:
        cards = []
        for it in g["items"]:
            if not link_ok(it["href"]):
                DROPPED_LINKS.append((path, it["href"]))
                continue
            meta = it.get("meta", "")
            target = SPECS.get(it["href"])
            if not meta and target and target.get("published"):
                meta = long_date(target["published"])
            meta_html = f'<span class="hub-card__meta">{smart(meta)}</span>' if meta else ""
            cards.append(f'<a class="hub-card" href="{it["href"]}">{meta_html}<b>{smart(it["label"])}</b>'
                         f'<span class="hub-card__line">{smart(it["line"])}</span><span class="hub-card__go">{smart(it.get("go", "Open the page"))}</span></a>')
            listed.append((it["href"], plain(it["label"])))
        if cards:
            body += lf_section(f'{lf_head(g, path)}<div class="hub-grid stagger">{"".join(cards)}</div>', soft)
            soft = not soft
    for sec in spec.get("sections", []):
        body += render_section(sec, path, soft)
        soft = not soft
    if spec.get("faqs"):
        body += faq_block(spec, path, soft)
    body += related_block(RELATED.get(path, []), path)
    body += lf_cta(spec)
    collection = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": plain(spec["h1"]),
        "description": plain(spec["lead"]),
        "url": SITE + path,
        "publisher": {"@id": f"{SITE}/#business"},
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": name, "url": SITE + href}
                for i, (href, name) in enumerate(listed, 1)
            ],
        },
    }
    schemas = [BUSINESS, crumbs_ld(crumbs, path), collection]
    if spec.get("faqs"):
        schemas.append(faq_schema(spec))
    lf_page(spec, body, schemas)


BUILDERS = {"industry": build_service, "location": build_service, "case": build_case,
            "guide": build_guide, "cost": build_guide, "hub": build_hub}
ORDER = {"hub": 0, "cost": 1, "industry": 2, "location": 3, "guide": 4, "case": 5}


def load_content():
    """Read every content file. Case studies get their address from the client slug."""
    SPECS.clear()
    for f in sorted(CONTENT.rglob("*.json")):
        spec = json.loads(f.read_text(encoding="utf-8"))
        if spec["type"] == "case":
            spec["path"] = f'/work/{spec["slug"]}/'
        spec["_file"] = str(f.relative_to(ROOT))
        if spec["path"] in SPECS:
            raise SystemExit(f'{spec["_file"]}: {spec["path"]} is already defined by {SPECS[spec["path"]]["_file"]}')
        SPECS[spec["path"]] = spec
    return SPECS


def build_content():
    load_content()
    DROPPED_LINKS.clear()
    for spec in sorted(SPECS.values(), key=lambda s: (ORDER[s["type"]], s["path"])):
        BUILDERS[spec["type"]](spec)
    if DROPPED_LINKS:
        missing = sorted({h for _, h in DROPPED_LINKS})
        print(f"note: {len(DROPPED_LINKS)} links to pages that are not built yet were left as plain text: {', '.join(missing)}")


def write_redirects():
    stub = """<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<title>Website design | Next Digital Level</title>
<link rel="canonical" href="https://nextdigitalevel.com/website-design">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=/website-design">
<script>location.replace('/website-design');</script>
</head>
<body>
<p>This page has moved: <a href="/website-design">continue to website design</a>.</p>
</body>
</html>
"""
    (ROOT / "websites.html").write_text(stub, encoding="utf-8")
    print("wrote websites.html redirect")


def git_lastmod(rel):
    """Real last-modified date of a file: today if it differs from the last commit, else that commit's date."""
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.strip()
        if not dirty:
            d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.strip()
            if d:
                return d
    except Exception:
        pass
    return TODAY


def site_paths():
    """Every indexable address, as it is finally served (no redirect)."""
    core = ["/", "/website-design", "/website-cost-australia", "/about", "/reviews", "/privacy"]
    rest = [s["path"] for s in sorted(SPECS.values(), key=lambda s: (ORDER[s["type"]], s["path"])) if s["path"] not in core]
    return core + rest + ["/us/"]


def write_sitemap():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    urls = site_paths()
    for u in urls:
        rel = rel_for(u)
        if not (ROOT / rel).is_file():
            raise SystemExit(f"sitemap: {u} has no file {rel}")
        lines.append(f"<url><loc>{SITE}{u}</loc><lastmod>{git_lastmod(rel)}</lastmod></url>")
    lines.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
    print("wrote sitemap.xml", len(urls), "urls")


def local_page_exists(url_path: str) -> bool:
    rel = url_path.lstrip("/")
    if not rel:
        return (ROOT / "index.html").exists()
    candidates = [
        ROOT / rel,
        ROOT / f"{rel}.html",
        ROOT / rel / "index.html",
    ]
    return any(path.exists() for path in candidates)


def write_llms():
    def of(kind):
        return [(s.get("crumb") or plain(s["h1"]), s["path"]) for s in sorted(SPECS.values(), key=lambda s: s["path"]) if s["type"] == kind]

    pages = [
        ("Home", "/"),
        ("Website design", "/website-design"),
        ("Website cost in Australia / pricing", "/website-cost-australia"),
        ("About", "/about"),
        ("Google reviews", "/reviews"),
        ("Privacy policy", "/privacy"),
    ] + [(label, path) for label, path in of("hub")]
    industries = of("industry")
    locations = of("location")
    guides = of("guide")
    work = [(c["full"], f"/work/{c['slug']}/") for c in CLIENTS]
    missing = [path for _, path in pages + industries + locations + guides + work if not local_page_exists(path)]
    if missing:
        raise SystemExit("llms.txt links missing from the repo: " + ", ".join(missing))

    def links(items):
        return "\n".join(f"- [{label}]({SITE}{path})" for label, path in items)

    guide_block = f"\n## Guides\n\n{links(guides)}\n" if guides else ""
    text = f"""# Next Digital Level

> Custom websites for Australian small businesses, built before you pay. Clients see their custom site live before paying. The general price is $500 AUD.

Next Digital Level ({SITE}/) builds custom websites for Australian small businesses. The site is built first; the client sees it live before paying.

## Facts

- Name: Next Digital Level
- Website: {SITE}/
- What we do: Custom websites for Australian small businesses, built before you pay (clients see their custom site live before paying).
- Pricing: $500 AUD in general for a custom small-business website under the built-before-you-pay model. One payment, no monthly or yearly fees. You pay only if you love the site.
- Industries served: Tradies, beauty salons, NDIS providers, cafes & hospitality, cleaning businesses, and local Australian service businesses.
- Locations served: Australia-wide, including Melbourne, Sydney, Gold Coast, Brisbane, Perth, Adelaide, and regional Australia. Address: 475 Spencer St, West Melbourne VIC 3003, Australia.
- Contact: contact@nextdigitalevel.com · phone +61 488 894 068 · WhatsApp https://wa.me/61488894068
- Founder: Amin Hamdi. Swiss web studio; most clients are in Australia.
- Included: custom design, mobile first, Google search basics, Google Business Profile, hosting, changes after launch.
- Reviews: 5.0 out of 5 on Google.

## Pages

{links(pages)}

## Industries

{links(industries)}

## Locations

{links(locations)}
{guide_block}
## Work

{links(work)}

## Optional

- [Sitemap]({SITE}/sitemap.xml)
"""
    (ROOT / "llms.txt").write_text(text, encoding="utf-8")
    print("wrote llms.txt")


if __name__ == "__main__":
    load_content()
    build_core()
    build_content()
    write_redirects()
    write_sitemap()
    write_llms()
