# Page content

Each JSON file in this folder is one page of nextdigitalevel.com. The words live here; the layout lives in
`scripts/build-au-pages.py`, which renders every file with the site's own components.

    python3 scripts/build-au-pages.py     # rebuild all pages, sitemap.xml and llms.txt
    python3 scripts/seo-check.py          # check every page (lengths, word counts, duplicates, links)
    python3 scripts/seo-check.py FILE     # check one content file, also a draft outside this folder

## Text rules

- Inline HTML allowed in text: `<a href="/internal-address">words</a>` and `<strong>`. Headings (`h1`, `cta.title`) may
  also use `<br>` and `<em>`. Nothing else.
- Internal links use the final address of the page: `/tradie-websites`, `/work/greenedge-fencing/`, `/guides/`,
  `/guides/wix-vs-custom-website`. A link to a page that is not built yet is shown as plain words until it is.
- Outside links belong to guides only, and each one must also be listed in that guide's `sources` with the date checked.
- Straight quotes and apostrophes are fine; the build turns them into typographic ones.

## Blocks

A `body` is a list of blocks:

    {"p": "A paragraph."}
    {"h3": "A small heading"}
    {"ul": ["point", "point"]}          {"ol": ["step", "step"]}
    {"note": "A short boxed note."}
    {"table": {"caption": "…", "head": ["Option", "Price"], "rows": [["DIY builder", "…"]], "note": "optional line under the table"}}
    {"source": {"name": "auDA: .au Licensing Rules", "url": "https://…", "checked": "2026-12-23"}}

## Industry and location pages

    {
      "type": "industry",                      // or "location"
      "path": "/tradie-websites",
      "title": "under 60 characters",
      "description": "under 155 characters",
      "eyebrow": "/ Tradie websites",
      "crumb": "Tradie websites",
      "h1": "Line one.<br><em>Line two.</em>",
      "lead": "One or two sentences under the heading.",
      "areas": ["Werribee", "Hoppers Crossing"],        // location pages only
      "sections": [
        {"kind": "text",    "eyebrow": "/ …", "h2": "…", "body": [BLOCKS]},
        {"kind": "cards",   "eyebrow": "/ …", "h2": "…", "intro": "optional", "cards": [{"h": "…", "p": "…"}]},
        {"kind": "clients", "eyebrow": "/ …", "h2": "…", "intro": "optional", "items": [{"slug": "greenedge-fencing", "body": [BLOCKS]}]},
        {"kind": "steps",   "eyebrow": "/ …", "h2": "…", "steps": [{"h": "…", "p": "…"}], "after": [BLOCKS]}
      ],
      "faq_heading": "…",
      "faqs": [{"q": "…", "a": "…"}],
      "cta": {"title": "Line one.<br><em>Line two.</em>", "lead": "One sentence."}
    }

Sections alternate background automatically. `cards` works best with 3 or 6 cards, `steps` with 3 or 4.

## Case studies (`work/<slug>.json`)

    {
      "type": "case", "slug": "greenedge-fencing",
      "title": "…", "description": "…",
      "lead": "One sentence under the client's name.",
      "business": [BLOCKS], "needed": [BLOCKS], "built": [BLOCKS],
      "after": [BLOCKS],                        // only when there is a verified fact; otherwise leave the key out
      "live": "One sentence beside the button that opens the live site.",
      "cta": {"title": "…", "lead": "…"}
    }

The client's name, industry, location, screenshot and links come from `CLIENTS` in the build script.

## Guides (`guides/<slug>.json`) and the cost guide

    {
      "type": "guide",                          // the cost guide uses "cost"
      "path": "/guides/do-tradies-need-a-website",
      "title": "…", "description": "…",
      "crumb": "Short name for the breadcrumb",
      "h1": "The question",
      "answer": "The direct answer, two sentences.",
      "published": "2026-12-23",
      "card": "One line for the guides index.",
      "sections": [{"id": "short-anchor", "h2": "…", "toc": "optional shorter label", "body": [BLOCKS]}],
      "faq_heading": "…", "faqs": [{"q": "…", "a": "…"}],
      "sources": [{"name": "…", "url": "https://…", "checked": "2026-12-23"}],
      "cta": {"title": "…", "lead": "…"}
    }

## Hubs (`/industries`, `/locations`, `/guides/`)

    {
      "type": "hub", "path": "/locations",
      "title": "…", "description": "…", "eyebrow": "/ Locations", "crumb": "Locations",
      "h1": "…", "lead": "…",
      "groups": [{"eyebrow": "/ …", "h2": "…", "intro": "optional",
                  "items": [{"href": "/web-design-melbourne", "label": "Melbourne", "line": "One honest line.", "meta": "optional small label", "go": "optional link words"}]}],
      "sections": [],                            // optional, same kinds as above
      "faqs": [],                                // optional
      "cta": {"title": "…", "lead": "…"}
    }

The related-page pills at the foot of each page come from `RELATED` and `CASE_LINKS` in the build script.
