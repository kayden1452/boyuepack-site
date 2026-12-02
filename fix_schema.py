#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-batch: schema type corrections + missing fields."""
import glob
import json
import re

SITE = "https://boyuepackaging.com/"
ORG = {"@type": "Organization", "name": "Qingdao Boyue Trading Co., Ltd.",
       "url": SITE}

GUIDES = ["low-moq-custom-coffee-bags.html", "short-run-flexible-packaging.html"]
INDUSTRY = ["bakery-packaging.html", "sauce-packaging.html", "snack-packaging.html",
            "tea-packaging.html", "nuts-dried-fruit-packaging.html",
            "personal-care-packaging.html"]


def load(f):
    h = open(f, encoding="utf-8").read()
    blocks = re.findall(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
    return h, [(m.start(), m.group(0), m.group(2)) for m in
               re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)]


def replace_block(h, old, new_obj):
    payload = old[1]
    new_payload = json.dumps(new_obj, ensure_ascii=False, indent=2)
    return h.replace(old[0], old[0].replace(payload, new_payload), 1)


report = []

# 1) guides: Product -> Article
for f in GUIDES:
    h = open(f, encoding="utf-8").read()
    blocks = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S))
    for m in blocks:
        d = json.loads(m.group(2))
        if d.get("@type") != "Product":
            continue
        art = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": d.get("name"),
            "description": d.get("description"),
            "image": d.get("image"),
            "url": d.get("url"),
            "datePublished": "2026-12-02",
            "dateModified": "2026-12-02",
            "author": dict(ORG),
            "publisher": {**ORG, "logo": {"@type": "ImageObject",
                                          "url": SITE + "images/favicon-128.png"}},
        }
        h = h.replace(m.group(2), json.dumps(art, ensure_ascii=False, indent=2), 1)
        report.append("%s: Product -> Article (%s)" % (f, art["headline"]))
    open(f, "w", encoding="utf-8").write(h)

# 2) industry pages: Product -> CollectionPage
for f in INDUSTRY:
    h = open(f, encoding="utf-8").read()
    blocks = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S))
    for m in blocks:
        d = json.loads(m.group(2))
        if d.get("@type") != "Product":
            continue
        cp = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": d.get("name"),
            "description": d.get("description"),
            "url": d.get("url"),
            "isPartOf": {"@type": "WebSite", "name": "BOYUE PACK", "url": SITE},
        }
        h = h.replace(m.group(2), json.dumps(cp, ensure_ascii=False, indent=2), 1)
        report.append("%s: Product -> CollectionPage (%s)" % (f, cp["name"]))
    open(f, "w", encoding="utf-8").write(h)

# 3) Products missing category
for f in sorted(glob.glob("*.html")):
    if f in ("monitor.html", "404.html"):
        continue
    h = open(f, encoding="utf-8").read()
    blocks = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S))
    touched = False
    for m in blocks:
        d = json.loads(m.group(2))
        if d.get("@type") == "Product" and "category" not in d:
            d["category"] = "Flexible Packaging"
            h = h.replace(m.group(2), json.dumps(d, ensure_ascii=False, indent=2), 1)
            touched = True
            report.append("%s: Product category added (%s)" % (f, d.get("name", "")[:40]))
    if touched:
        open(f, "w", encoding="utf-8").write(h)

# 4) homepage Organization: logo + sameAs
h = open("index.html", encoding="utf-8").read()
blocks = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S))
for m in blocks:
    d = json.loads(m.group(2))
    if d.get("@type") == "Organization":
        d["logo"] = {"@type": "ImageObject", "url": SITE + "images/favicon-128.png"}
        d.setdefault("sameAs", []).append("https://bypackagingbag.en.made-in-china.com")
        d.setdefault("areaServed", "Worldwide")
        h = h.replace(m.group(2), json.dumps(d, ensure_ascii=False, indent=2), 1)
        report.append("index.html: Organization + logo + sameAs + areaServed")
open("index.html", "w", encoding="utf-8").write(h)

print("\n".join(report))
print("total changes:", len(report))
