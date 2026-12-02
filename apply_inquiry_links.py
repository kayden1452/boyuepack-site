#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A-batch: pass product context through every inquiry path.
1) product CTA links -> contact.html?p=<slug> + p -> inquiry notice
2) WhatsApp -> wa.me/<phone>?text=...
3) mailto -> subject + short body
4) CSS: .btn.sm >= 44px on mobile
"""
import glob
import re
from urllib.parse import quote

PHONE = "8615318723890"

NAMES = {
 "index": "Flexible Packaging",
 "products": "Custom Flexible Packaging Bags",
 "coffee-bags": "Custom Coffee Bags",
 "stand-up-pouches": "Stand Up Pouches",
 "spout-pouches": "Spout Pouches",
 "pet-food-bags": "Pet Food Bags",
 "retort-pouches": "Retort Pouches",
 "8-side-seal-bags": "Eight Side Seal Bags",
 "printed-roll-film": "Printed Roll Film",
 "flat-bottom-bags": "Flat Bottom Bags",
 "side-gusset-bags": "Side Gusset Bags",
 "baby-food-pouches": "Baby Food Pouches",
 "paper-plastic-bags": "Paper Plastic Bags",
 "custom-printed-packaging-bags": "Custom Printed Packaging Bags",
 "digital-printing-packaging": "Digital Printing Packaging",
 "gravure-printing-packaging": "Gravure Printing Packaging",
 "low-moq-custom-coffee-bags": "Low MOQ Coffee Bags",
 "short-run-flexible-packaging": "Short Run Flexible Packaging",
 "custom-printed-spout-pouches": "Printed Spout Pouches",
 "bakery-packaging": "Bakery Packaging Bags",
 "sauce-packaging": "Sauce Pouches",
 "snack-packaging": "Snack Packaging Bags",
 "tea-packaging": "Tea Packaging Bags",
 "nuts-dried-fruit-packaging": "Nut and Dried Fruit Packaging",
 "personal-care-packaging": "Personal Care Packaging",
 "coffee-bag-material-guide": "Coffee Bag Materials",
 "pouch-type-selection-guide": "Pouch Type Selection",
 "stand-up-vs-flat-bottom": "Stand Up vs Flat Bottom",
 "pet-food-packaging-barrier-guide": "Pet Food Barrier Guide",
 "retort-pouch-structure-guide": "Retort Pouch Structure",
 "custom-packaging-cost": "Packaging Cost",
 "manufacturing": "Manufacturing Capabilities",
 "about": "About BOYUE",
 "company-profile": "Company Profile",
 "quality": "Quality Control",
 "contact": "General Inquiry",
 "404": "Website",
}

wa_text = lambda name, slug: (
    "https://wa.me/%s?text=%s" % (PHONE, quote(
        "Hi, I'm interested in %s. Page: https://boyuepackaging.com/%s.html" % (name, slug), safe=""))
)

mailto = lambda name, slug: "mailto:manager@boyuepackaging.com?subject=%s&body=%s" % (
    quote("Inquiry: %s" % name, safe=""),
    quote("Hi,\n\nI'd like a quote for %s.\nPage: https://boyuepackaging.com/%s.html\n\n"
          "Size / fill weight:\nQuantity:\nMaterial preference:\nDestination country:\n\n"
          "Thanks." % (name, slug), safe=""))

changed = {}
for f in sorted(glob.glob("*.html")):
    slug = f[:-5]
    if slug not in NAMES:
        continue
    name = NAMES[slug]
    h = open(f, encoding="utf-8").read()
    orig = h

    # 1) CTA links to contact page carry the slug
    h = re.sub(r'href="contact\.html"', 'href="contact.html?p=%s"' % slug, h)
    h = re.sub(r'href="contact\.html#form"', 'href="contact.html?p=%s#form"' % slug, h)

    # 2) WhatsApp prefilled text (skip monitor/404)
    if f not in ("monitor.html", "404.html"):
        h = h.replace('https://wa.me/%s"' % PHONE, wa_text(name, slug) + '"')
        h = h.replace('https://wa.me/%s"' % PHONE, wa_text(name, slug) + '"')

    # 3) mailto with subject + body
    if f not in ("monitor.html",):
        h = re.sub(r'href="mailto:manager@boyuepackaging\.com(?![?])[^"]*"',
                   'href="%s"' % mailto(name, slug), h)
        h = re.sub(r'href="mailto:manager@boyuepackaging\.com\?subject=[^"]*"',
                   'href="%s"' % mailto(name, slug), h)

    if h != orig:
        open(f, "w", encoding="utf-8").write(h)
        changed[f] = True

print("pages changed:", len(changed))
