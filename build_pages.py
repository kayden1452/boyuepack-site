#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the product and topic pages the site was missing.

Built on the existing product-page skeleton (same head, nav, footer, CSS classes)
so the new pages look like the rest of the site and nothing has to be redesigned.
Every page has its own copy: no template filler with the keyword swapped.
"""
import json
import os
import re

BASE = "coffee-bags.html"
SITE = "https://boyuepackaging.com"

tpl = open(BASE, encoding="utf-8").read()
# head chunk, body-shell start (nav) and tail (footer + scripts)
HEAD_START = tpl.index("<!DOCTYPE html>")
BODY_MARK = tpl.index('<section class="page-hero">')
FOOT_MARK = tpl.index("<footer")


def ld_breadcrumb(name, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": SITE + "/products.html"},
        {"@type": "ListItem", "position": 3, "name": name, "item": url}]}


def ld_faq(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def ld_product(p, url):
    return {"@context": "https://schema.org", "@type": "Product", "name": p["ld_name"],
            "description": p["desc"], "url": url, "image": SITE + "/images/" + p["img"] + ".jpg",
            "brand": {"@type": "Brand", "name": "BOYUE PACK"}, "material": p["material"],
            "additionalProperty": [
                {"@type": "PropertyValue", "name": "Printing",
                 "value": "Digital printing (HP Indigo 200K) and gravure printing"},
                {"@type": "PropertyValue", "name": "Place of supply",
                 "value": "Qingdao, Shandong, China"}]}


def head_html(p, url):
    base_head = tpl[HEAD_START:tpl.index("</head>") + len("</head>")]
    base_head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % p["title"], base_head, flags=re.S)
    base_head = re.sub(r'<meta name="description" content=".*?">',
                       '<meta name="description" content="%s">' % p["desc"], base_head, flags=re.S)
    base_head = re.sub(r'<link rel="canonical" href=".*?">',
                       '<link rel="canonical" href="%s">' % url, base_head)
    for prop in ("og:title", "og:url", "og:description", "og:image", "og:image:alt"):
        pass
    base_head = re.sub(r'<meta property="og:title" content=".*?">',
                       '<meta property="og:title" content="%s">' % p["title"], base_head)
    base_head = re.sub(r'<meta property="og:description" content=".*?">',
                       '<meta property="og:description" content="%s">' % p["og_desc"], base_head)
    base_head = re.sub(r'<meta property="og:url" content=".*?">',
                       '<meta property="og:url" content="%s">' % url, base_head)
    base_head = re.sub(r'<meta property="og:image" content=".*?">',
                       '<meta property="og:image" content="%s/images/%s.jpg">' % (SITE, p["img"]), base_head)
    base_head = re.sub(r'<meta property="og:image:alt" content=".*?">',
                       '<meta property="og:image:alt" content="%s">' % p["title"], base_head)
    base_head = re.sub(r'<meta name="twitter:title" content=".*?">',
                       '<meta name="twitter:title" content="%s">' % p["title"], base_head)
    base_head = re.sub(r'<meta name="twitter:description" content=".*?">',
                       '<meta name="twitter:description" content="%s">' % p["desc"], base_head)
    base_head = re.sub(r'<meta name="twitter:image" content=".*?">',
                       '<meta name="twitter:image" content="%s/images/%s.jpg">' % (SITE, p["img"]), base_head)
    base_head = re.sub(r'<meta name="twitter:url" content=".*?">',
                       '<meta name="twitter:url" content="%s">' % url, base_head)
    # swap the three JSON-LD blocks of the source page for ours
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>', base_head, flags=re.S)
    lds = [ld_breadcrumb(p["crumb"], url), ld_faq(p["faq"]), ld_product(p, url)]
    for old, data in zip(blocks, lds):
        base_head = base_head.replace(old, '<script type="application/ld+json">%s</script>'
                                      % json.dumps(data, ensure_ascii=False))
    return base_head


def body_html(p, url):
    img = p["img"]
    formats = "".join("<li>%s</li>" % f for f in p["formats"])
    tags = "".join("<span>%s</span>" % t for t in p["tags"])
    intro = "".join("<p style=\"margin-top:14px\">%s</p>" % t for t in p["intro"])
    rows = "".join(
        "<tr><td style=\"font-weight:600\">%s</td><td>%s</td><td>%s</td></tr>" % r
        for r in p["structures"])
    specs = "".join(
        "<tr><td style=\"font-weight:600\">%s</td><td>%s</td></tr>" % r for r in p["specs"])
    industries = "".join("<li>%s</li>" % i for i in p["industries"])
    faq_html = "".join(
        "<details style=\"margin-bottom:10px;border:1px solid var(--line);border-radius:12px;padding:12px 16px\">"
        "<summary style=\"cursor:pointer;font-weight:600\">%s</summary>"
        "<p style=\"margin-top:10px;color:var(--muted);font-size:14px\">%s</p></details>" % (q, a)
        for q, a in p["faq"])
    related = "".join('<a class="btn sm" href="%s">%s</a> ' % (h, l) for l, h in p["related"])
    sections = "".join(p["sections"])

    return f'''<section class="page-hero">
    <div class="container">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span class="sep">/</span><a href="products.html">Products</a><span class="sep">/</span><span class="cur">{p["crumb"]}</span></nav>
      <h1>{p["h1"]}</h1>
      <p>{p["lead"]}</p>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <img srcset="images/{img}-640.webp 640w, images/{img}-960.webp 960w, images/{img}.webp 1200w" sizes="(max-width:760px) 92vw, 50vw" src="images/{img}.webp?v=2" alt="{p["imgalt"]}" loading="eager" style="width:100%;border-radius:14px;border:1px solid var(--line);height:auto" width="1200" height="900">
          <p style="margin-top:10px;font-size:12.5px;color:var(--muted);line-height:1.6">Sample shown for format reference only; any branding on the sample belongs to its respective owner. Production uses your own artwork and specifications.</p>
        </div>
        <div>
          <span class="eyebrow dark">Formats &amp; Options</span>
          <h2 class="section-title" style="font-size:24px">{p["format_title"]}</h2>
          <ul class="check-list">{formats}</ul>
          <div class="tags" style="margin:18px 0 6px">{tags}</div>
          <p style="margin-top:14px;color:var(--muted);font-size:14px">{p["format_note"]}</p>
          <p style="margin-top:18px"><a class="btn orange sm" href="contact.html">Request a Quote</a> <a class="btn sm" href="https://wa.me/8615318723890" data-ga="whatsapp_click">WhatsApp</a></p>
        </div>
      </div>
      <div style="margin-top:22px;max-width:900px">{intro}</div>
    </div>
  </section>

  <section class="stats">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Materials</span>
        <h2 class="section-title">Structures and Material Options</h2>
        <p class="section-sub">Structure follows the product, the filling method and the shelf life required. Nothing is fixed until your spec is clear.</p>
      </div>
      <div style="overflow-x:auto">
        <table style="width:100%;border-collapse:collapse;font-size:14px">
          <tr style="background:var(--panel2)"><th style="text-align:left;padding:10px 12px">Structure</th><th style="text-align:left;padding:10px 12px">Barrier</th><th style="text-align:left;padding:10px 12px">Typical use</th></tr>
          {rows}
        </table>
      </div>
      <p style="margin-top:14px;color:var(--muted);font-size:13px">Structures listed are indicative. Final laminate, thickness and additive options are confirmed against the product and the destination market rules before plates or print files are released.</p>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Specification</span>
        <h2 class="section-title">Specification Summary</h2>
        <p class="section-sub">Indicative ranges for planning. Final size, thickness and components are confirmed per order.</p>
      </div>
      <div style="overflow-x:auto">
        <table style="width:100%;border-collapse:collapse;font-size:14px">
          <tr style="background:var(--panel2)"><th style="text-align:left;padding:10px 12px">Item</th><th style="text-align:left;padding:10px 12px">Range / option</th></tr>
          {specs}
        </table>
      </div>
    </div>
  </section>

  {sections}

  <section class="stats">
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">Applications</span>
          <h2 class="section-title" style="font-size:24px">Where This Format Fits</h2>
          <ul class="check-list">{industries}</ul>
        </div>
        <div>
          <span class="eyebrow dark">Printing</span>
          <h2 class="section-title" style="font-size:24px">Digital or Gravure</h2>
          <p style="margin-top:10px;color:var(--muted);font-size:14px">{p["printing"]}</p>
          <p style="margin-top:14px;color:var(--muted);font-size:14px">Artwork is checked for bleed, dieline, colour separation and barcode placement before production. Print proofs are available on request.</p>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Process</span>
        <h2 class="section-title">How an Order Runs</h2>
        <p class="section-sub">One contact stays on the file from the first question to the shipped cartons.</p>
      </div>
      <ol style="max-width:820px;line-height:1.9;font-size:14.5px">
        <li>You send the product, pack weight, filling method and target market.</li>
        <li>We propose a structure, a size and options such as zipper, valve, spout, tear notch or hang hole.</li>
        <li>You confirm the spec; we send the dieline template for your artwork.</li>
        <li>Artwork is checked and proofed; plate or digital setup is released only after your written approval.</li>
        <li>Production, in-line inspection and packing; export documents follow your destination requirements.</li>
      </ol>
      <p style="margin-top:16px;color:var(--muted);font-size:14px">{p["moq"]}</p>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">FAQ</span>
        <h2 class="section-title">Common Questions</h2>
        <p class="section-sub">What buyers ask most before a first order.</p>
      </div>
      <div style="max-width:880px">{faq_html}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Related</span>
        <h2 class="section-title">Other Formats and Guides</h2>
      </div>
      <p>{related}</p>
    </div>
  </section>

  <section>
    <div class="container" style="text-align:center">
      <h2>{p["cta_head"]}</h2>
      <p style="margin-top:8px;color:var(--muted);max-width:640px;margin-left:auto;margin-right:auto">{p["cta_text"]}</p>
      <p style="margin-top:18px"><a class="btn orange" href="contact.html">Request a Quote</a> <a class="btn" href="https://wa.me/8615318723890" data-ga="whatsapp_click">WhatsApp +86 15318723890</a></p>
    </div>
  </section>

  '''


def write(p, slug=None):
    slug = slug or p["slug"]
    url = "%s/%s.html" % (SITE, slug)
    html = head_html(p, url) + body_html(p, url) + tpl[FOOT_MARK:]
    path = "%s.html" % slug
    open(path, "w", encoding="utf-8").write(html)
    words = len(re.sub(r"<[^>]*>", " ", html).split())
    print("wrote %-38s %5d words  title=%d" % (path, words, len(p["title"])), p["title"])
