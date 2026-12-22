#!/usr/bin/env python3
"""Generate Australian SEO pages for nextdigitalevel.com.

Run from the repo root: python3 scripts/build-au-pages.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://nextdigitalevel.com"
V = "20261221"

WA = (
    '<svg class="ico ico--wa" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
    '<path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm0 18.15c-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 4.54 0 8.24 3.7 8.24 8.24 0 4.55-3.7 8.24-8.24 8.24Zm4.52-6.16c-.25-.12-1.47-.72-1.7-.81-.23-.08-.39-.12-.56.13-.17.24-.64.8-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>'
)
ARROW = (
    '<svg class="ico" viewBox="0 0 16 16" width="14" height="14" fill="none" aria-hidden="true">'
    '<path d="M4 12 12 4M6 4h6v6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
)
BRAND = """<a class="brand" href="/" aria-label="Next Digital Level — home">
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
        "overview": "Greenedge Fencing is a Melbourne fencing and landscaping business based in Tarneit and Epping. The live site presents Colorbond, timber paling, slat fencing, retaining walls, synthetic grass, concrete driveways and landscaping, with a quote path for homeowners across Melbourne.",
        "built": "A custom trade website with service pages, recent job photos, service-area copy for Melbourne suburbs, and one-tap call and quote actions. Built for phones first, with the search basics in place so local clients can find the business.",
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
        "overview": "Immaculate Pool Services is run from Cobbitty in Greater Sydney. Kyle supplies, installs and repairs pool equipment, heat pumps and pipework across Sydney, Wollongong, the Central Coast, Canberra and surrounding areas.",
        "built": "A trade website that puts pool equipment, heating and plumbing first, with service areas, job photos, customer reviews from the business, and a quote request that can open WhatsApp. Designed so a pool owner on a phone can call or ask for a quote quickly.",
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
        "overview": "Bluetech Sanitaire is a plumbing business in Prilly, Switzerland. It is one of the live client sites shown on the Next Digital Level homepage.",
        "built": "A custom plumbing website with a strong visual presentation, service information and a clear path to get in touch. The homepage showcase can load the live site so visitors can try it.",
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
        "overview": "Noosa Food & Coffee Co is a Queensland hospitality business in Noosa, roasting coffee and selling raw honey. The live site is featured on the Next Digital Level homepage and in the work showcase.",
        "built": "A hospitality website that presents the brand, the coffee and honey offer, and a simple way for visitors to get in touch or buy. Built to look right on a phone, which is how most café and producer sites are first opened.",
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
        "overview": "Care United Group is a registered NDIS provider based in Auburn, supporting people with disability across Sydney. The live site explains registration, core supports, the wheelchair-accessible van, and how participants, families and support coordinators can get in touch.",
        "built": "An NDIS provider website with plain-English service pages, registration details, opening hours, quote and phone actions, and copy written for participants, families and coordinators. Structured so the important facts are easy to find on a phone.",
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
        "overview": "My Massage Guy is a remedial massage clinic in Albury, NSW. The live site is featured in the Next Digital Level homepage showcase.",
        "built": "A clinic website that presents remedial massage, the Albury location and a clear booking or contact path. Built for phones first so local clients can call or enquire in one tap.",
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
        "overview": "Char’s Beauty Room is a boutique skin and beauty studio in Altona Meadows, Melbourne, run by Charmayne Grech. The live site presents skin treatments, SHR hair removal, client results and a one-on-one studio experience. Charmayne left a five-star Google review of the website work.",
        "built": "A beauty studio website with treatment pages, before-and-after results, Charmayne’s story, client comments and contact details. Designed so a client can understand the treatments and get in touch from a phone.",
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
        "overview": "Jolly Nail Printing is a press-on nail printing business in Hoppers Crossing, Victoria. The live site is part of the Next Digital Level Australian portfolio.",
        "built": "A beauty retail website that shows the nail printing offer, the Hoppers Crossing location and a simple path to order or enquire. Built to look clear on a phone.",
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
        "overview": "Trident Cross Marine Services is a fully mobile boat detailing, antifouling and restoration business on the Gold Coast. The live site lists wash, detailing, cut and polish, gelcoat, paint, antifouling, ceramic protection and metal restoration, with quote and call actions.",
        "built": "A marine trade website with service explanations, job photos and video, Gold Coast service-area copy, and one-tap call and quote actions. Built so a boat owner can see the work and get in touch from a phone.",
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
        "overview": "Talofa Support Services is an NDIS and support services provider in Melbourne. The live site is part of the Next Digital Level Australian portfolio and is named on the homepage work strip.",
        "built": "A support-services website that presents the provider, the Melbourne location and a clear contact path for participants and families. Built so the essential information is easy to read on a phone.",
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
        "overview": "E&J Carpet Cleaning provides carpet, rug, upholstery, window, tile and grout cleaning across Liverpool, Fairfield and nearby suburbs. The live site lists service areas, residential and commercial work, and call or WhatsApp contact.",
        "built": "A cleaning-business website with service pages, before-and-after style results, a long suburb list for Liverpool and Fairfield, and one-tap call and WhatsApp actions. Built for local search and for phones.",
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
        "overview": "Mama Africa Beauty is a braids and hair care studio in Payerne, Switzerland. It is shown on the Next Digital Level homepage alongside the Australian beauty clients.",
        "built": "A beauty studio website presenting braids and hair care, with a clear path to get in touch. Included here because it is a live client site in the same portfolio.",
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
        "overview": "GS Service Gotsevski is a painting and renovation business in Puidoux, Switzerland, shown in the Next Digital Level portfolio.",
        "built": "A trade website presenting painting, façades and renovation, with a clear contact path. Included because it is a live client site in the homepage work strip.",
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
        "overview": "Just Quality Lawn Care is a Melbourne lawn and garden business. The live site is part of the Next Digital Level portfolio and was listed on the earlier Australian landing page.",
        "built": "A trade website presenting lawn and garden services for Melbourne clients, with a clear contact path and a layout that works on a phone.",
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
        "overview": "All In 1 Party World is a party supplies and event hire business in Truganina, Victoria. The live site was checked and listed on the earlier Australian portfolio.",
        "built": "A hire-business website presenting party supplies and event hire, with a clear path to enquire. Built to be easy to browse on a phone.",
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
        "overview": "Christus Jewelry is a jewellery shop with a live website in the Next Digital Level portfolio. The homepage lists it as an online shop.",
        "built": "A retail website presenting the jewellery range and a path to browse or enquire. Built to look clear on a phone.",
    },
    {
        "slug": "the-visa-centre",
        "name": "The Visa Centre",
        "full": "The Visa Centre",
        "img": "thevisacentre",
        "url": "https://welcometothenextlevel.github.io/thevisacentre/",
        "industry": "Migration agency",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
        "overview": "The Visa Centre is a migration agency with a live website in the Next Digital Level portfolio. It was listed on the earlier Australian landing page.",
        "built": "A professional-services website presenting migration services and a clear contact path. Built so visitors can understand the offer and get in touch from a phone.",
    },
    {
        "slug": "ortensia-wedding",
        "name": "Ortensia Wedding",
        "full": "Ortensia Wedding",
        "img": "ortensia",
        "url": "https://welcometothenextlevel.github.io/ortensiawedding/",
        "industry": "Wedding planning",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
        "overview": "Ortensia Wedding is a wedding planning business with a live website in the Next Digital Level homepage portfolio.",
        "built": "A wedding-planning website presenting the service and a clear enquiry path, designed to look considered on a phone.",
    },
    {
        "slug": "citiport",
        "name": "Citiport",
        "full": "Citiport",
        "img": "citiport",
        "url": "https://welcometothenextlevel.github.io/citiport/",
        "industry": "Transport and booking",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
        "overview": "Citiport is a transport and booking business with a live website in the Next Digital Level homepage portfolio.",
        "built": "A transport website presenting the service and a booking or contact path, built for phones first.",
    },
    {
        "slug": "everest-badminton",
        "name": "Everest Badminton",
        "full": "Everest Badminton",
        "img": "everest",
        "url": "https://welcometothenextlevel.github.io/badminton/",
        "industry": "Sports club",
        "location": "Australia",
        "city": None,
        "sector": None,
        "au": True,
        "overview": "Everest Badminton is a sports club with a live website in the Next Digital Level homepage portfolio.",
        "built": "A club website presenting the sport, the club and a clear contact path, designed to work on a phone.",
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
            f'<a class="work-tile" href="/work/{c["slug"]}">'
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


def chrome_header():
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
<nav class="nav" aria-label="Main navigation">
{BRAND}<span class="nav__sep" aria-hidden="true"></span>
<div class="nav__links"><a class="nav__link" href="/website-design">Website design</a><a class="nav__link" href="/#work">Our work</a><a class="nav__link" href="/website-cost-australia">Pricing</a><a class="nav__link" href="/reviews">Reviews</a><a class="nav__link" href="/about">About</a><a class="nav__link" href="/#faq">FAQ</a>
</div>
<div class="nav__tools">{THEME_BTN}</div><a class="nav__phone" href="tel:+61488894068">+61 488 894 068</a><a class="btn btn--primary nav__cta" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">See my site for free {ARROW}</a><button class="nav__burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
</nav>
</header>
<div class="drawer" id="drawer" inert="">
<a class="drawer__link" href="/website-design"><span>01</span> Website design</a><a class="drawer__link" href="/#work"><span>02</span> Our work</a><a class="drawer__link" href="/website-cost-australia"><span>03</span> Pricing</a><a class="drawer__link" href="/reviews"><span>04</span> Reviews</a><a class="drawer__link" href="/about"><span>05</span> About</a><a class="drawer__link" href="/tradie-websites"><span>06</span> Tradies</a><a class="drawer__link" href="/web-design-melbourne"><span>07</span> Melbourne</a><a class="drawer__link" href="/#faq"><span>08</span> FAQ</a>
<div class="drawer__foot">
<a class="btn btn--primary btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer" data-magnetic="">{WA}See my site for free</a><a class="btn btn--ghost btn--lg" href="tel:+61488894068">Call +61 488 894 068{ARROW}</a><a class="tlink" href="mailto:contact@nextdigitalevel.com">contact@nextdigitalevel.com</a>
<div class="drawer__tools">{THEME_BTN}</div>
</div>
</div>"""


def chrome_footer():
    return f"""<footer class="site-footer">
<div class="container">
<div class="footer__grid">
<div class="footer__brand">
{BRAND}<p class="t-body-sm">A Swiss web studio founded by Amin Hamdi. Websites for small businesses in Australia, built before you pay.</p><span class="pill pill--accent">Available 7 days a week</span>
<p class="footer__swiss"><svg viewBox="0 0 32 32" width="18" height="18" aria-hidden="true"><rect width="32" height="32" rx="4" fill="#d52b1e"></rect><path d="M16 7v18M7 16h18" stroke="#fff" stroke-width="6"></path></svg><span>Designed and coded in Switzerland</span></p>
<div class="footer__social">
<a href="https://www.instagram.com/nextdigitalevel/" target="_blank" rel="noopener noreferrer" aria-label="Instagram — Next Digital Level"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" stroke="currentColor" stroke-width="1.6"></rect><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.6"></circle><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"></circle></svg><span>Instagram</span></a>
<a href="https://www.facebook.com/profile.php?id=61591099700363" target="_blank" rel="noopener noreferrer" aria-label="Facebook — Next Digital Level"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" aria-hidden="true"><path d="M14 8.5V6.8c0-.9.4-1.3 1.3-1.3H17V2h-2.6C11.6 2 10.5 3.6 10.5 6.3v2.2H8V12h2.5v10H14V12h2.7l.4-3.5H14z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"></path></svg><span>Facebook</span></a>
</div>
</div>
<div class="footer__col">
<p class="footer__h">Services</p>
<ul>
<li><a href="/website-design">Website design</a></li>
<li><a href="/website-cost-australia">Website cost in Australia</a></li>
<li><a href="/about">About</a></li>
<li><a href="/reviews">Google reviews</a></li>
<li><a href="/#work">Our work</a></li>
<li><a href="/#faq">FAQ</a></li>
</ul>
</div>
<div class="footer__col">
<p class="footer__h">Industries</p>
<ul>
<li><a href="/tradie-websites">Tradie websites</a></li>
<li><a href="/beauty-salon-websites">Beauty salon websites</a></li>
<li><a href="/ndis-provider-websites">NDIS provider websites</a></li>
<li><a href="/cafe-hospitality-websites">Café and hospitality</a></li>
<li><a href="/cleaning-business-websites">Cleaning businesses</a></li>
</ul>
</div>
<div class="footer__col">
<p class="footer__h">Cities</p>
<ul>
<li><a href="/web-design-melbourne">Melbourne</a></li>
<li><a href="/web-design-sydney">Sydney</a></li>
<li><a href="/web-design-gold-coast">Gold Coast</a></li>
<li><a href="/work/chars-beauty-room">Char’s Beauty Room</a></li>
<li><a href="/work/care-united-group">Care United Group</a></li>
<li><a href="/work/greenedge-fencing">Greenedge Fencing</a></li>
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
<script>(function(){{try{{var z=Intl.DateTimeFormat().resolvedOptions().timeZone||"";if(/^(America|US|Canada)\\/|^Pacific\\/Honolulu$/.test(z)&&!/bot|crawl|spider|slurp|lighthouse|pagespeed|preview/i.test(navigator.userAgent))location.replace("/us/")}}catch(e){{}}}})()</script>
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
        "I design your new website first, with your photos, your services and your colours. You only pay if you love it: one payment, no monthly fees.",
        [("/", "Home"), (None, "Website design")],
    )
    body += f"""<section class="section"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ What’s included</span><h2 class="t-display-lg">A site built to be found,<br><em>and to be called.</em></h2></div>
<div class="grid grid--3 stagger">
<article class="card"><span class="card__num">01</span><h3 class="t-display-sm">Custom design</h3><p class="t-body">Drawn for your business, in your colours, with your photos and your words. No ready-made template.</p></article>
<article class="card"><span class="card__num">02</span><h3 class="t-display-sm">Built for phones first</h3><p class="t-body">Most of your clients find you on their phone. One tap to call, message or get directions.</p></article>
<article class="card"><span class="card__num">03</span><h3 class="t-display-sm">Google search basics</h3><p class="t-body">Titles, descriptions, speed and page structure, plus your Google Business Profile linked to the site.</p></article>
</div>
<p class="t-body" style="margin-top:28px">Read how the cost works on the <a href="/website-cost-australia">Australian website cost guide</a>, or see live work for <a href="/tradie-websites">tradies</a>, <a href="/beauty-salon-websites">beauty studios</a> and <a href="/ndis-provider-websites">NDIS providers</a>.</p>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ Recent work</span><h2 class="t-display-lg">Live Australian websites.</h2></div>
{work_tiles([c for c in CLIENTS if c["au"]][:6])}
</div></section>
<section class="section"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">Website design, answered simply.</h2></div>
{faq_html(faqs)}
</div></div></section>
{cta_band("Your new website.<br><em>Before you pay a cent.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
    schemas = [
        BUSINESS,
        crumbs_ld([("/", "Home"), ("/website-design", "Website design")], "/website-design"),
        service_schema("Website design for Australian small businesses",
                       "Custom websites for Australian small businesses, built before you pay.", AU, "/website-design"),
        faq_ld(faqs),
    ]
    write_page("website-design.html", page(
        "/website-design",
        "Website design for Australian small businesses | Next Digital Level",
        "Custom website design for Australian small businesses. I build your site first and you only pay if you love it: one payment, no monthly fees.",
        "", body, schemas, "Website design for Australian small businesses"))

    # cost guide
    cost_faqs = [
        ("How much does a small business website cost in Australia?",
         "A custom small-business website from Next Digital Level is $500 AUD in general. The site is built before you pay. You see your preview live, then pay once only if you love it. There are no monthly or yearly website fees."),
        ("Do I pay a deposit before I see the site?",
         "No. The preview is built first. If you do not love the site, you pay nothing and owe nothing."),
        ("Are there monthly fees?",
         "No. You pay once. There are no monthly or yearly website fees. Hosting and security are included."),
        ("What changes the cost of a website?",
         "The general price for a custom small-business website is $500 AUD. Scope can still vary with the number of pages, whether copy needs to be written, extra features such as booking or a catalogue, and how much of the photography and content you already have."),
        ("Is a cheap template website a better deal?",
         "A template can look fine on day one, then cost more in monthly platform fees, plugins and a site that does not match the business. A custom site built before you pay lets you judge the real thing first."),
    ]
    body = hero(
        "/ Website cost in Australia",
        "What a small business website<br><em>costs in Australia.</em>",
        "A custom small-business website is $500 AUD in general. I build your website first, you look at it, and you only pay if you love it.",
        [("/", "Home"), (None, "Website cost in Australia")],
    )
    body += f"""<section class="section"><div class="container prose reveal">
<h2 class="t-display-md">The general price</h2>
<p>A custom small-business website from Next Digital Level is <strong>$500 AUD in general</strong>. That is the general price under the built-before-you-pay model: I build your site first, you see it live, and you pay once only if you love it. There are no monthly or yearly website fees.</p>
<h2 class="t-display-md">Built before you pay</h2>
<p>Most agencies ask for a deposit, then lock you into monthly fees before you have seen a single page. I do it the other way round. I build your site, you look at it on your phone, and you only pay if you love it. One payment. No monthly fees.</p>
<h2 class="t-display-md">What’s included</h2>
<ul>
<li>Custom design, no template</li>
<li>Built for phones first</li>
<li>Google search basics: titles, descriptions, speed and page structure</li>
<li>Google Business Profile linked to the site</li>
<li>Hosting and security</li>
<li>Changes after launch by WhatsApp or email</li>
</ul>
<h2 class="t-display-md">What usually changes the cost</h2>
<p>The general price is $500 AUD. Australian small businesses rarely need the same site. A tradie who wants quote requests, a beauty studio that needs treatment pages, and an NDIS provider that must explain supports clearly will not land on the same scope. The usual scope factors are:</p>
<ul>
<li>How many pages the site needs</li>
<li>How much copy has to be written</li>
<li>Whether you already have photos of the work, the studio or the team</li>
<li>Extra features, such as a catalogue, bookings or a longer service-area section</li>
<li>Whether the site must replace an old domain and keep the same address</li>
</ul>
<h2 class="t-display-md">Comparing the usual options</h2>
<div class="tbl-wrap"><table class="tbl">
<caption>Typical website options for Australian small businesses</caption>
<thead><tr><th>Option</th><th>What you see first</th><th>How you pay</th></tr></thead>
<tbody>
<tr><th>DIY builder</th><td>A template you fill in yourself</td><td>Usually a monthly platform fee, plus your own time</td></tr>
<tr><th>Typical agency</th><td>A proposal and a deposit</td><td>Deposit upfront, then often monthly fees</td></tr>
<tr><th>Next Digital Level</th><td>Your finished preview, built first</td><td>$500 AUD in general. One payment, only if you love it. No monthly fees</td></tr>
</tbody></table></div>
<p class="t-body-sm">Swipe sideways to see the full comparison on a small screen.</p>
<p>The general price for a custom small-business website is $500 AUD. I still build the site first, so you can see it before you pay. Read the <a href="/website-design">website design service</a> for what is included, or look at <a href="/#work">live client sites</a>.</p>
</div></section>
<section class="section section--soft"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">Cost questions, answered simply.</h2></div>
{faq_html(cost_faqs)}
</div></div></section>
{cta_band("See the site first.<br><em>Then decide.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
    schemas = [
        BUSINESS,
        crumbs_ld([("/", "Home"), ("/website-cost-australia", "Website cost in Australia")], "/website-cost-australia"),
        service_schema("Website cost guide for Australian small businesses",
                       "A custom small-business website is $500 AUD in general, with a built-before-you-pay preview, one payment, and no monthly fees.",
                       AU, "/website-cost-australia"),
        faq_ld(cost_faqs),
    ]
    write_page("website-cost-australia.html", page(
        "/website-cost-australia",
        "Website cost in Australia for small businesses | Next Digital Level",
        "A custom small-business website in Australia is $500 AUD in general. Built before you pay, one payment, no monthly fees. Cost factors, options and FAQs.",
        "", body, schemas, "Website cost in Australia"))

    # about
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
<p class="t-body-lg">For 5 years Amin has been building websites that bring clients to small businesses, in Australia and in Switzerland: trades, beauty studios, care services, shops.</p>
<p class="t-body">No salesperson, no middleman. Everything happens by phone, WhatsApp or video call, at a time that suits you. The Australian number is +61 488 894 068.</p>
<div class="founder">
<span class="founder__mono founder__mono--photo" aria-hidden="true"><img class="founder__img" src="/images/amin.jpg" alt="" width="160" height="160" loading="lazy" decoding="async" onerror="this.remove()">AH</span>
<div class="founder__id"><b>Amin Hamdi</b><span>Founder · Switzerland</span></div>
<div class="founder__stat"><b>5.0 ★</b><span>Google rating</span></div>
</div>
</div>
<div class="studio__tenets stagger">
<figure class="studio__portrait reveal"><img src="/images/amin.jpg" alt="Amin Hamdi, founder of Next Digital Level" width="500" height="500" loading="lazy" decoding="async" onerror="this.closest('figure').remove()"><figcaption><b>Amin Hamdi</b><span>Founder · the person you talk to</span></figcaption></figure>
<div class="tenet"><span class="tenet__n">I</span><b>Show, don’t promise</b><p>You see your website before you pay. The work speaks before the invoice does.</p></div>
<div class="tenet"><span class="tenet__n">II</span><b>Built for Australian small businesses</b><p>Trades, beauty, NDIS, cafés, cleaners and shops. Live client sites in Melbourne, Sydney, the Gold Coast and beyond.</p></div>
<div class="tenet"><span class="tenet__n">III</span><b>One payment</b><p>No subscription and no lock-in. Your website belongs to you.</p></div>
<div class="tenet"><span class="tenet__n">IV</span><b>Genuinely available</b><p>Phone, WhatsApp, email. Seven days a week, in English or French.</p></div>
</div>
</div>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ How it works</span><h2 class="t-display-lg">Built first.<br><em>Paid only if you love it.</em></h2></div>
<div class="grid grid--3 stagger">
<article class="card"><span class="card__num">01</span><h3 class="t-display-sm">Your site, built for free</h3><p class="t-body">Send your business name and a few photos. I build the website and send you the link. You have paid nothing so far.</p></article>
<article class="card"><span class="card__num">02</span><h3 class="t-display-sm">We fine-tune it together</h3><p class="t-body">A short call to make it yours: a line to sharpen, a photo to swap, a colour to adjust.</p></article>
<article class="card"><span class="card__num">03</span><h3 class="t-display-sm">Live, and found on Google</h3><p class="t-body">The site goes live on your own domain, linked to your Google Business Profile. You pay once, only if you love it.</p></article>
</div>
<p class="t-body" style="margin-top:28px">See <a href="/reviews">Google reviews</a>, <a href="/#work">live client sites</a> and the <a href="/website-design">website design service</a>.</p>
</div></section>
{cta_band("Talk to Amin.<br><em>See your site first.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
    schemas = [
        BUSINESS,
        crumbs_ld([("/", "Home"), ("/about", "About")], "/about"),
    ]
    write_page("about.html", page(
        "/about",
        "About Next Digital Level | Websites built before you pay",
        "Next Digital Level is a Swiss web studio founded by Amin Hamdi. Custom websites for Australian small businesses, built before you pay. One person to talk to.",
        "", body, schemas, "About Next Digital Level"))


INDUSTRIES = [
    {
        "file": "tradie-websites.html",
        "path": "/tradie-websites",
        "title": "Tradie websites for Australian trades | Next Digital Level",
        "desc": "Websites for Australian tradies: fencing, pools, lawns, boat detailing and more. Built before you pay, with live client sites you can open today.",
        "eyebrow": "/ Tradie websites",
        "h1": "Your work shows.<br><em>Your clients call you.</em>",
        "lead": "Fencers, pool technicians, lawn care and marine trades: put your services, your photos and your service area front and centre, then make it easy to call.",
        "crumb": "Tradie websites",
        "sector": "tradie",
        "h2": "Built for trades that live on local jobs.",
        "cards": [
            ("Clear services", "Explain what you do, for which clients and in which suburbs. Visitors find the right service quickly."),
            ("Real projects", "Your own photos and jobs show the work. The site organises them so they are easy to browse."),
            ("Contact in one tap", "Direct calls and simple quote requests from a phone, so you never lose a client ready to get in touch."),
        ],
        "faqs": [
            ("Do you build websites for tradies in Australia?",
             "Yes. Live examples include Greenedge Fencing in Melbourne, Immaculate Pool Services in Cobbitty, Just Quality Lawn Care in Melbourne and Trident Cross Marine on the Gold Coast."),
            ("Can the site show my service area?",
             "Yes. Trade sites usually need the suburbs or regions you cover, plus a clear call or quote button on every page."),
            ("Do I pay before I see the tradie website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "beauty-salon-websites.html",
        "path": "/beauty-salon-websites",
        "title": "Beauty salon websites in Australia | Next Digital Level",
        "desc": "Websites for Australian beauty studios and salons. See live work for Char’s Beauty Room, Jolly Nail Printing and Mama Africa Beauty. Built before you pay.",
        "eyebrow": "/ Beauty salon websites",
        "h1": "The care of your salon.<br><em>From the first screen.</em>",
        "lead": "Present your treatments, your style and the practical details. Make people want to get in touch, even when the salon is closed.",
        "crumb": "Beauty salon websites",
        "sector": "beauty",
        "h2": "A salon site should feel like the studio.",
        "cards": [
            ("Your identity", "Your atmosphere and your own photos guide the design. The site stays true to the business."),
            ("Treatments, clearly", "Clients should see what you offer, who it is for, and how to book or enquire."),
            ("Phone first", "Most salon clients arrive from Instagram or Google on a phone. Contact has to be instant."),
        ],
        "faqs": [
            ("Which beauty businesses have you built sites for?",
             "Live examples include Char’s Beauty Room in Altona Meadows, Jolly Nail Printing in Hoppers Crossing, and Mama Africa Beauty in Payerne, Switzerland."),
            ("Can the site show treatment results?",
             "Yes. Char’s Beauty Room, for example, presents treatments and client results on the live site."),
            ("Do I pay before I see the salon website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "ndis-provider-websites.html",
        "path": "/ndis-provider-websites",
        "title": "NDIS provider websites in Australia | Next Digital Level",
        "desc": "Websites for Australian NDIS providers. See live work for Care United Group in Sydney and Talofa Support Services in Melbourne. Built before you pay.",
        "eyebrow": "/ NDIS provider websites",
        "h1": "Human services.<br><em>A clear presentation.</em>",
        "lead": "Work with NDIS providers in Australia has to make services and contact details easy to understand for participants, families and support coordinators.",
        "crumb": "NDIS provider websites",
        "sector": "ndis",
        "h2": "Plain English, and a clear way to enquire.",
        "cards": [
            ("Accessible language", "Services are presented simply, based on the information the provider gives us."),
            ("Who it is for", "Participants, families and coordinators often arrive with different questions. The site should answer them without jargon."),
            ("Easy contact", "Phone, quote request and location details stay visible, including on a phone."),
        ],
        "faqs": [
            ("Which NDIS providers have you built sites for?",
             "Live examples include Care United Group in Auburn, Sydney, and Talofa Support Services in Melbourne."),
            ("Can the site explain registration and supports?",
             "Yes. Care United Group’s live site, for example, explains registration, core supports and how to get in touch."),
            ("Do I pay before I see the NDIS website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "cafe-hospitality-websites.html",
        "path": "/cafe-hospitality-websites",
        "title": "Café and hospitality websites in Australia | Next Digital Level",
        "desc": "Websites for Australian cafés and hospitality businesses. See the live Noosa Food & Coffee Co site. Built before you pay, one payment, no monthly fees.",
        "eyebrow": "/ Café and hospitality websites",
        "h1": "Your café, your coffee,<br><em>easy to find.</em>",
        "lead": "Hospitality sites have to show the product, the place and a simple next step, whether that is a visit, an order or a message.",
        "crumb": "Café and hospitality websites",
        "sector": "hospitality",
        "h2": "Made for people deciding on a phone.",
        "cards": [
            ("The product first", "Coffee, honey, a menu or a venue: visitors should see what you offer before they scroll."),
            ("Place and hours", "Hospitality clients want to know where you are and how to reach you."),
            ("A clear next step", "Visit, order, call or message. One obvious action beats a crowded page."),
        ],
        "faqs": [
            ("Have you built a hospitality website in Australia?",
             "Yes. Noosa Food & Coffee Co in Noosa, Queensland, is a live client site for roasted coffee and raw honey."),
            ("Can a producer or café site sell or take enquiries?",
             "The site is built around the next step that suits the business: visit, order, call or message."),
            ("Do I pay before I see the hospitality website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "cleaning-business-websites.html",
        "path": "/cleaning-business-websites",
        "title": "Cleaning business websites in Australia | Next Digital Level",
        "desc": "Websites for Australian cleaning businesses. See the live E&J Carpet Cleaning site for Liverpool and Fairfield. Built before you pay.",
        "eyebrow": "/ Cleaning business websites",
        "h1": "Show the clean.<br><em>Make booking simple.</em>",
        "lead": "Cleaning businesses win work when the services, the suburbs and the contact details are obvious on a phone.",
        "crumb": "Cleaning business websites",
        "sector": "cleaning",
        "h2": "Local cleaning sites need suburbs and a call button.",
        "cards": [
            ("Services listed clearly", "Carpet, upholstery, windows, tiles: visitors should see the jobs you take."),
            ("Suburbs you cover", "A cleaning site often lives or dies on whether the visitor’s suburb is named."),
            ("Call or WhatsApp", "Most cleaning enquiries start on a phone. The contact action should be one tap away."),
        ],
        "faqs": [
            ("Have you built a cleaning business website in Australia?",
             "Yes. E&J Carpet Cleaning serves Liverpool, Fairfield and nearby suburbs, and the live site is in the portfolio."),
            ("Can the site list the suburbs we cover?",
             "Yes. E&J Carpet Cleaning’s live site lists Liverpool and Fairfield service areas so local clients can check coverage."),
            ("Do I pay before I see the cleaning website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
]


def build_industries():
    for spec in INDUSTRIES:
        clients = [c for c in CLIENTS if c["sector"] == spec["sector"]]
        cards = "".join(
            f'<article class="card"><span class="card__num">0{i}</span><h3 class="t-display-sm">{t}</h3><p class="t-body">{p}</p></article>'
            for i, (t, p) in enumerate(spec["cards"], 1)
        )
        body = hero(spec["eyebrow"], spec["h1"], spec["lead"], [("/", "Home"), (None, spec["crumb"])])
        body += f"""<section class="section"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ The essentials</span><h2 class="t-display-lg">{spec["h2"]}</h2></div>
<div class="grid grid--3 stagger">{cards}</div>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ Live work</span><h2 class="t-display-lg">Client sites you can open.</h2></div>
{work_tiles(clients)}
<p class="t-body" style="margin-top:24px">See the <a href="/website-design">website design service</a> and the <a href="/website-cost-australia">Australian website cost guide</a>.</p>
</div></section>
<section class="section"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">Asked often.</h2></div>
{faq_html(spec["faqs"])}
</div></div></section>
{cta_band("Your new website.<br><em>Before you pay a cent.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
        schemas = [
            BUSINESS,
            crumbs_ld([("/", "Home"), (spec["path"], spec["crumb"])], spec["path"]),
            service_schema(spec["crumb"], spec["desc"], AU, spec["path"]),
            faq_ld(spec["faqs"]),
        ]
        write_page(spec["file"], page(spec["path"], spec["title"], spec["desc"], "", body, schemas, spec["crumb"]))


CITIES = [
    {
        "file": "web-design-melbourne.html",
        "path": "/web-design-melbourne",
        "title": "Web design Melbourne for small businesses | Next Digital Level",
        "desc": "Web design in Melbourne for small businesses. Live client sites include Char’s Beauty Room in Altona Meadows, Greenedge Fencing in Tarneit and Epping, and more.",
        "h1": "Web design in Melbourne.<br><em>Built before you pay.</em>",
        "lead": "Custom websites for Melbourne small businesses, from Altona Meadows and Hoppers Crossing to Tarneit, Epping and the rest of the city. You see the site before you pay.",
        "crumb": "Web design Melbourne",
        "city": "melbourne",
        "place": {"@type": "City", "name": "Melbourne"},
        "copy": "Melbourne clients in the portfolio include Char’s Beauty Room in Altona Meadows, Jolly Nail Printing in Hoppers Crossing, Greenedge Fencing based in Tarneit and Epping, Talofa Support Services, Just Quality Lawn Care and All In 1 Party World in Truganina. Each site is live, and each has a case study on this domain.",
        "faqs": [
            ("Do you design websites for Melbourne businesses?",
             "Yes. Live Melbourne-area work includes Char’s Beauty Room in Altona Meadows, Greenedge Fencing in Tarneit and Epping, Jolly Nail Printing in Hoppers Crossing and Talofa Support Services."),
            ("Do I need to meet in person in Melbourne?",
             "No. Most of the work happens by phone, WhatsApp or video call. You review the preview on your own phone."),
            ("Do I pay before I see the Melbourne website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "web-design-sydney.html",
        "path": "/web-design-sydney",
        "title": "Web design Sydney for small businesses | Next Digital Level",
        "desc": "Web design in Sydney for small businesses. Live client sites include Care United Group in Auburn, E&J Carpet Cleaning in Liverpool and Fairfield, and Immaculate Pool Services in Cobbitty.",
        "h1": "Web design in Sydney.<br><em>Built before you pay.</em>",
        "lead": "Custom websites for Sydney small businesses, including Auburn, Liverpool, Fairfield and Cobbitty. You see the site before you pay.",
        "crumb": "Web design Sydney",
        "city": "sydney",
        "place": {"@type": "City", "name": "Sydney"},
        "copy": "Sydney-area clients in the portfolio include Care United Group in Auburn, E&J Carpet Cleaning across Liverpool and Fairfield, and Immaculate Pool Services in Cobbitty. Each site is live, with a case study on this domain.",
        "faqs": [
            ("Do you design websites for Sydney businesses?",
             "Yes. Live Sydney-area work includes Care United Group in Auburn, E&J Carpet Cleaning in Liverpool and Fairfield, and Immaculate Pool Services in Cobbitty."),
            ("Can a Sydney trade or NDIS site show service areas?",
             "Yes. Local sites usually name the suburbs or regions the business covers, with a clear call or enquiry action."),
            ("Do I pay before I see the Sydney website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
    {
        "file": "web-design-gold-coast.html",
        "path": "/web-design-gold-coast",
        "title": "Web design Gold Coast for small businesses | Next Digital Level",
        "desc": "Web design on the Gold Coast and in Queensland for small businesses. Live client sites include Trident Cross Marine on the Gold Coast and Noosa Food & Coffee Co.",
        "h1": "Web design on the Gold Coast.<br><em>Built before you pay.</em>",
        "lead": "Custom websites for Gold Coast and Queensland small businesses. You see the site before you pay: one payment, no monthly fees.",
        "crumb": "Web design Gold Coast",
        "city": "gold-coast",
        "place": {"@type": "City", "name": "Gold Coast"},
        "copy": "Queensland proof in the portfolio includes Trident Cross Marine Services, a mobile boat detailing business on the Gold Coast, and Noosa Food & Coffee Co in Noosa. Both sites are live, with case studies on this domain.",
        "faqs": [
            ("Do you design websites for Gold Coast businesses?",
             "Yes. Trident Cross Marine Services is a live Gold Coast client site for mobile boat detailing, antifouling and restoration."),
            ("Have you built a Queensland hospitality website?",
             "Yes. Noosa Food & Coffee Co in Noosa is a live client site for roasted coffee and raw honey."),
            ("Do I pay before I see the Gold Coast website?",
             "No. I build the site first. A custom small-business website is $500 AUD in general. You only pay if you love it."),
        ],
    },
]


def build_cities():
    for spec in CITIES:
        clients = [c for c in CLIENTS if c["city"] == spec["city"]]
        body = hero("/ " + spec["crumb"], spec["h1"], spec["lead"], [("/", "Home"), (None, spec["crumb"])])
        body += f"""<section class="section"><div class="container prose reveal">
<h2 class="t-display-md">Local client proof</h2>
<p>{spec["copy"]}</p>
<p>The work sits on the same offer as the rest of Australia: a custom small-business website is $500 AUD in general. I build the website first, you look at it, and you only pay if you love it. See <a href="/website-design">website design</a> and <a href="/website-cost-australia">website cost in Australia</a>.</p>
</div></section>
<section class="section section--soft"><div class="container">
<div class="sec-head reveal"><span class="eyebrow">/ Live work</span><h2 class="t-display-lg">Client sites from this city.</h2></div>
{work_tiles(clients)}
</div></section>
<section class="section"><div class="container"><div class="faq-layout">
<div class="sec-head reveal"><span class="eyebrow">/ Questions</span><h2 class="t-display-lg">Asked often.</h2></div>
{faq_html(spec["faqs"])}
</div></div></section>
{cta_band("Your new website.<br><em>Before you pay a cent.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
        schemas = [
            BUSINESS,
            crumbs_ld([("/", "Home"), (spec["path"], spec["crumb"])], spec["path"]),
            service_schema(spec["crumb"], spec["desc"], spec["place"], spec["path"]),
            faq_ld(spec["faqs"]),
        ]
        write_page(spec["file"], page(spec["path"], spec["title"], spec["desc"], "", body, schemas, spec["crumb"]))


def related_links(c):
    links = [f'<a href="/website-design">Website design</a>']
    if c["sector"] and c["sector"] in SECTOR_HREF:
        links.append(f'<a href="{SECTOR_HREF[c["sector"]]}">{c["industry"]} websites</a>')
    if c["city"] and c["city"] in CITY_HREF:
        label = {"melbourne": "Web design Melbourne", "sydney": "Web design Sydney", "gold-coast": "Web design Gold Coast"}[c["city"]]
        links.append(f'<a href="{CITY_HREF[c["city"]]}">{label}</a>')
    links.append('<a href="/#work">All our work</a>')
    return '<div class="related">' + "".join(links) + "</div>"


def build_cases():
    for c in CLIENTS:
        path = f"/work/{c['slug']}"
        title = f"{c['full']} website case study | Next Digital Level"
        desc = f"Case study: the {c['full']} website, {c['industry']} in {c['location']}. See the live site and what Next Digital Level built."
        crumbs = [("/", "Home"), ("/#work", "Our work"), (None, c["full"])]
        body = f"""<section class="hero inner-hero page-hero">
<div class="hero__aura" aria-hidden="true"></div>
<div class="container hero__inner">
{crumbs_html(crumbs)}
<span class="eyebrow">/ Case study</span>
<h1 class="t-display-xl hero__title">{c["full"]}</h1>
<p class="t-body-lg hero__lead">{c["industry"]} · {c["location"]}</p>
<div class="hero__actions"><a class="btn btn--primary btn--lg" href="{c["url"]}" target="_blank" rel="noopener noreferrer">Visit the live site{ARROW}</a><a class="btn btn--ghost btn--lg" href="https://wa.me/61488894068" target="_blank" rel="noopener noreferrer">{WA}See my site for free</a></div>
</div>
</section>
<section class="section"><div class="container">
<figure class="case-shot reveal"><img src="/assets/work/{c["img"]}.webp" srcset="/assets/work/{c["img"]}-sm.webp 720w, /assets/work/{c["img"]}.webp 1280w" sizes="(max-width: 900px) 92vw, 1100px" width="1280" height="889" alt="Home page of the {c["full"]} website, built by Next Digital Level" decoding="async"></figure>
<div class="case-meta" style="margin-top:22px">
<div><span>Industry</span><b>{c["industry"]}</b></div>
<div><span>Location</span><b>{c["location"]}</b></div>
<div><span>Live site</span><b><a href="{c["url"]}" target="_blank" rel="noopener noreferrer">{c["url"].replace("https://","").rstrip("/")}</a></b></div>
</div>
</div></section>
<section class="section section--soft"><div class="container prose reveal">
<h2 class="t-display-md">Project overview</h2>
<p>{c["overview"]}</p>
<h2 class="t-display-md">What was built</h2>
<p>{c["built"]}</p>
<p>The screenshot above is the home page of the live site, captured for the Next Digital Level portfolio. Open the live website to see the current version.</p>
<h2 class="t-display-md">Related pages</h2>
{related_links(c)}
</div></section>
{cta_band("Want a site like this?<br><em>See yours before you pay.</em>", "Send me your business name. I build your site and show it to you, with no obligation.")}"""
        creative = {
            "@context": "https://schema.org",
            "@type": "CreativeWork",
            "name": f"{c['full']} website",
            "url": SITE + path,
            "image": f"{SITE}/assets/work/{c['img']}.webp",
            "description": c["overview"],
            "creator": {"@id": f"{SITE}/#business"},
            "about": c["industry"],
            "locationCreated": c["location"],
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
        write_page(f"work/{c['slug']}/index.html", page(path, title, desc, "", body, schemas, f"{c['full']} case study"))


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


def write_sitemap():
    urls = [
        "/",
        "/reviews",
        "/privacy",
        "/about",
        "/website-design",
        "/website-cost-australia",
        "/tradie-websites",
        "/beauty-salon-websites",
        "/ndis-provider-websites",
        "/cafe-hospitality-websites",
        "/cleaning-business-websites",
        "/web-design-melbourne",
        "/web-design-sydney",
        "/web-design-gold-coast",
        "/us/",
        "/us/privacy",
    ]
    urls += [f"/work/{c['slug']}" for c in CLIENTS]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lines.append(f"<url><loc>{SITE}{u}</loc><lastmod>2026-12-22</lastmod></url>")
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
    pages = [
        ("Home", "/"),
        ("Website design", "/website-design"),
        ("Website cost in Australia / pricing", "/website-cost-australia"),
        ("About", "/about"),
        ("Google reviews", "/reviews"),
        ("Privacy policy", "/privacy"),
    ]
    industries = [
        ("Tradie websites", "/tradie-websites"),
        ("Beauty salon websites", "/beauty-salon-websites"),
        ("NDIS provider websites", "/ndis-provider-websites"),
        ("Café and hospitality websites", "/cafe-hospitality-websites"),
        ("Cleaning business websites", "/cleaning-business-websites"),
    ]
    cities = [
        ("Web design Melbourne", "/web-design-melbourne"),
        ("Web design Sydney", "/web-design-sydney"),
        ("Web design Gold Coast", "/web-design-gold-coast"),
    ]
    work = [(c["full"], f"/work/{c['slug']}") for c in CLIENTS]
    missing = [
        path
        for _, path in pages + industries + cities + work
        if not local_page_exists(path)
    ]
    if missing:
        raise SystemExit("llms.txt links missing from the repo: " + ", ".join(missing))

    def links(items):
        return "\n".join(f"- [{label}]({SITE}{path})" for label, path in items)

    text = f"""# Next Digital Level

> Custom websites for Australian small businesses — built before you pay. Clients see their custom site live before paying. The general price is $500 AUD.

Next Digital Level ({SITE}/) builds custom websites for Australian small businesses. The site is built first; the client sees it live before paying.

## Facts

- Name: Next Digital Level
- Website: {SITE}/
- What we do: Custom websites for Australian small businesses — built before you pay (clients see their custom site live before paying).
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

## Cities

{links(cities)}

## Work

{links(work)}

## Optional

- [Sitemap]({SITE}/sitemap.xml)
"""
    (ROOT / "llms.txt").write_text(text, encoding="utf-8")
    print("wrote llms.txt")


if __name__ == "__main__":
    build_core()
    build_industries()
    build_cities()
    build_cases()
    write_redirects()
    write_sitemap()
    write_llms()
