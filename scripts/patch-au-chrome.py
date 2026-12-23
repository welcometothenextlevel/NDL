#!/usr/bin/env python3
"""Keep the header, menu and footer of the hand-edited pages (index, reviews, privacy, 404)
in step with the generator. Run after scripts/build-au-pages.py."""
from pathlib import Path
import importlib.util
import re

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_au_pages", ROOT / "scripts" / "build-au-pages.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

PAGES = ["index.html", "reviews.html", "privacy.html", "404.html"]


def patch(name: str) -> None:
    path = ROOT / name
    s = path.read_text(encoding="utf-8")
    before = s
    s, n1 = re.subn(
        r'<div class="nav__links">.*?</div>',
        lambda m: f'<div class="nav__links">{mod.nav_links_html()}\n</div>',
        s, count=1, flags=re.S,
    )
    s, n2 = re.subn(
        r'(<div class="drawer" id="drawer" inert="">).*?(<div class="drawer__foot">)',
        lambda m: m.group(1) + "\n" + mod.drawer_links_html() + "\n" + m.group(2),
        s, count=1, flags=re.S,
    )
    s, n3 = re.subn(
        r'<footer class="site-footer">.*?</footer>\s*<div class="mobile-contact".*?</div>',
        lambda m: mod.chrome_footer(),
        s, count=1, flags=re.S,
    )
    if not (n1 and n2 and n3):
        raise SystemExit(f"{name}: header, menu or footer not found ({n1}, {n2}, {n3})")
    # case studies are served at /work/<slug>/ (the address without the slash redirects)
    s = re.sub(r'href="(/work/[a-z0-9-]+)"', r'href="\1/"', s)
    if s != before:
        path.write_text(s, encoding="utf-8")
        print("patched", name)
    else:
        print("unchanged", name)


if __name__ == "__main__":
    mod.load_content()
    for page in PAGES:
        patch(page)
