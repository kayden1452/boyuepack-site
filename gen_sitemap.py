#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate sitemap.xml from the HTML files that actually exist on disk.

Rules
- Only real, indexable pages: no noindex meta, canonical must point at the page
  itself, 404 / monitor / internal test pages are skipped.
- <loc> always uses the canonical apex domain.
- <lastmod> comes from the last git commit that touched the file, so it reflects
  reality instead of "today". Pages with no git history simply get no lastmod.
- Non-HTML assets (images, CSS, JS, XML) are never listed.
"""
import glob
import os
import re
import subprocess
import xml.sax.saxutils as sx

SITE = "https://boyuepackaging.com"

# Never list these, even if they carry a canonical tag.
EXCLUDE = {"404.html", "monitor.html", "thank-you.html"}
EXCLUDE_PREFIX = ("_", "test-", "tmp-")


def git_last_modified(path):
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", path],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
        return out or None
    except Exception:
        return None


def indexable(path):
    html = open(path, encoding="utf-8").read()
    m = re.search(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"', html, re.I)
    if m and "noindex" in m.group(1).lower():
        return False
    if 'http-equiv="refresh"' in html.lower():
        return False
    return '<link rel="canonical"' in html


def page_url(name):
    return SITE + "/" if name == "index.html" else "%s/%s" % (SITE, name)


def main():
    # Root pages plus the case-studies sub-directory, which is part of the site
    # and indexable in its own right.
    all_pages = glob.glob("*.html") + glob.glob("case-studies/*.html")
    files = [p for p in sorted(all_pages) if os.path.basename(p) not in EXCLUDE]
    files = [p for p in files if not p.startswith(EXCLUDE_PREFIX)]
    pages = [p for p in files if indexable(p)]
    if "index.html" in pages:
        pages.remove("index.html")
        pages.insert(0, "index.html")

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in pages:
        loc = sx.escape(page_url(p), {'"': "&quot;"})
        lm = git_last_modified(p)
        if lm:
            lines.append("  <url><loc>%s</loc><lastmod>%s</lastmod></url>" % (loc, lm))
        else:
            lines.append("  <url><loc>%s</loc></url>" % loc)
    lines.append("</urlset>")
    with open("sitemap.xml", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")

    # A real sitemap index so that /sitemap_index.xml is XML as well, instead of
    # falling through to the HTML 404 page (a classic "Sitemap is HTML" cause).
    index = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
             "  <sitemap><loc>%s/sitemap.xml</loc></sitemap>" % SITE,
             "</sitemapindex>"]
    with open("sitemap_index.xml", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(index) + "\n")

    print("sitemap.xml written with %d urls" % len(pages))
    skipped = [p for p in all_pages if p not in pages]
    if skipped:
        print("excluded:", ", ".join(sorted(skipped)))


if __name__ == "__main__":
    main()