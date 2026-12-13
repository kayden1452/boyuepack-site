#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Case Studies section (hub + 5 project pages).

Every claim on these pages comes from the five project scopes supplied by the
client. Client names, order volumes, prices and dates are deliberately not
published, and no technical figures are invented.
"""
import json
import os

SITE = "https://boyuepackaging.com"
EMAIL = "manager@boyuepackaging.com"
WA_NUM = "+86 15318723890"
WA_LINK = "https://wa.me/8615318723890"
GA4 = "G-9BLTFH1L7F"


def jld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, indent=2, ensure_ascii=False)
            + '\n</script>')


def org():
    return {
        "@type": "Organization",
        "name": "Qingdao Boyue Trading Co., Ltd.",
        "alternateName": "BOYUE PACK",
        "url": SITE + "/",
        "logo": SITE + "/images/favicon-128.png",
        "email": EMAIL,
        "telephone": "+8615318723890",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Qingdao",
            "addressRegion": "Shandong",
            "addressCountry": "CN",
        },
    }


def breadcrumb(items):
    out = []
    for i, (name, url) in enumerate(items, 1):
        it = {"@type": "ListItem", "position": i, "name": name}
        if url:
            it["item"] = url
        out.append(it)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}


def topbar(P, subject, url_abs):
    body = ("Hi%2C%0A%0AI%27d%20like%20a%20quote%20or%20advice%20on%20a%20similar%20project."
            "%0APage%3A%20" + url_abs.replace(":", "%3A").replace("/", "%2F") +
            "%0A%0AProduct%20%2F%20application%3A%0ABag%20type%3A%0ASize%20%2F%20fill%20weight%3A"
            "%0AQuantity%3A%0ADestination%20country%3A%0A%0AThanks.")
    subj = subject.replace(" ", "%20")
    return f'''  <div class="topbar">
    <div class="container">
      <div class="tb-left">Flexible Packaging Supplier · Qingdao, Shandong, China</div>
      <div class="tb-right">
        <a href="mailto:{EMAIL}?subject=Inquiry%3A%20{subj}&amp;body={body}">{EMAIL}</a>
        <a href="{WA_LINK}?text=Hi%2C%20I%27m%20interested%20in%20your%20packaging.%20Page%3A%20{url_abs.replace(":", "%3A").replace("/", "%2F")}">WhatsApp {WA_NUM}</a>
      </div>
    </div>
  </div>
'''


def header(P, active, cparam):
    def cls(name):
        return ' class="active"' if name == active else ''
    return f'''  <header>
    <div class="container nav">
      <a class="logo" href="/">BOYUE<span>PACK</span></a>
      <button class="burger" aria-label="Toggle menu">☰</button>
      <nav class="nav-links">
        <a href="/"{cls("home")}>Home</a>
        <a href="{P}products.html"{cls("products")}>Products</a>
        <a href="{P}manufacturing.html"{cls("manufacturing")}>Manufacturing</a>
        <a href="{P}about.html"{cls("about")}>About Us</a>
        <a href="{P}quality.html"{cls("quality")}>Quality</a>
        <a href="{P}case-studies.html"{cls("cases")}>Case Studies</a>
        <a href="{P}contact.html?p={cparam}"{cls("contact")}>Contact</a>
        <a class="btn orange sm nav-cta" href="{P}contact.html?p={cparam}">Get a Quote</a>
      </nav>
    </div>
  </header>
'''


def footer(P, cparam, subject):
    subj = subject.replace(" ", "%20")
    url = SITE + "/contact.html"
    mail = (f"mailto:{EMAIL}?subject=Inquiry%3A%20{subj}")
    return f'''  <footer>
    <div class="container">
      <div class="footer-grid">
        <div>
          <div class="logo">BOYUE<span>PACK</span></div>
          <p style="margin-top:12px">Qingdao Boyue Trading Co., Ltd. — a flexible packaging supplier based in Qingdao, China, working with selected manufacturing partners to serve brands, distributors and importers worldwide.</p>
        </div>
        <div>
          <h4>Quick Links</h4>
          <p><a href="/">Home</a></p>
          <p><a href="{P}products.html">Products</a></p>
          <p><a href="{P}manufacturing.html">Manufacturing</a></p>
          <p><a href="{P}about.html">About Us</a></p>
          <p><a href="{P}quality.html">Quality</a></p>
          <p><a href="{P}case-studies.html">Case Studies</a></p>
          <p><a href="{P}contact.html?p={cparam}">Contact</a></p>
          <p><a href="{P}products.html#guides">Buying Guides</a></p>
        </div>
        <div>
          <h4>Products</h4>
          <p><a href="{P}products.html">All Products</a></p>
          <p><a href="{P}stand-up-pouches.html">Stand-up Pouches</a></p>
          <p><a href="{P}coffee-bags.html">Coffee Bags</a></p>
          <p><a href="{P}pet-food-bags.html">Pet Food Bags</a></p>
          <p><a href="{P}spout-pouches.html">Spout Pouches</a></p>
          <p><a href="{P}retort-pouches.html">Retort Pouches</a></p>
          <p><a href="{P}8-side-seal-bags.html">8 Side Seal Bags</a></p>
          <p><a href="{P}printed-roll-film.html">Printed Roll Film</a></p>
          <p><a href="{P}flat-bottom-bags.html">Flat Bottom Bags</a></p>
          <p><a href="{P}side-gusset-bags.html">Side Gusset Bags</a></p>
          <p><a href="{P}baby-food-pouches.html">Baby Food Pouches</a></p>
          <p><a href="{P}paper-plastic-bags.html">Paper Plastic Bags</a></p>
          <p><a href="{P}custom-printed-packaging-bags.html">Custom Printed Bags</a></p>
          <p><a href="{P}digital-printing-packaging.html">Digital Printing</a></p>
          <p><a href="{P}gravure-printing-packaging.html">Gravure Printing</a></p>
        </div>
        <div>
          <h4>Contact</h4>
          <p><a href="{mail}">{EMAIL}</a></p>
          <p><a href="{WA_LINK}?text=Hi%2C%20I%27m%20interested%20in%20your%20packaging.%20Page%3A%20{url}">WhatsApp: {WA_NUM}</a></p>
          <p>Licang District, Qingdao, Shandong, China</p>
        </div>
      </div>
      <p style="font-size:12px;color:var(--muted);margin:14px 0 0;line-height:1.6">Sample packaging on this site is shown for format and structure reference only. Brand names, logos and artwork on sample pouches belong to their respective owners; BOYUE PACK produces custom packaging to your own designs. Case study photos show production, materials or standard formats, not a specific client&#39;s finished artwork unless stated.</p>
      <div class="mic-badge">
        <a href="https://bypackagingbag.en.made-in-china.com" target="_blank" rel="nofollow noopener">
          <img src="{P}images/mic-diamond-member.gif" alt="Made-in-China Diamond Member badge — Qingdao Boyue Trading Co., Ltd. showroom" width="468" height="60" loading="lazy">
        </a>
      </div>
      <div class="copyright">© 2026 Qingdao Boyue Trading Co., Ltd. All rights reserved.</div>
    </div>
  </footer>

  <a class="wa-float" href="{WA_LINK}" aria-label="Chat on WhatsApp" target="_blank" rel="noopener">
    <svg viewBox="0 0 32 32"><path d="M16 3C9.4 3 4 8.3 4 14.9c0 2.6.9 5 2.5 7L5.5 29l7.3-1.9c1.6.9 3.4 1.3 5.2 1.3 6.6 0 12-5.3 12-11.9C30 8.3 22.6 3 16 3zm0 21.8c-1.7 0-3.3-.4-4.7-1.3l-.3-.2-4.3 1.1 1.1-4.2-.3-.3c-1.4-1.7-2.2-3.8-2.2-6C5.3 9.5 10.1 5 16 5c5.9 0 10.7 4.5 10.7 10.2S21.9 24.8 16 24.8zm5.9-7.2c-.3-.1-1.9-.9-2.2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.4-.5-2.6-1.6-.9-.8-1.6-1.8-1.8-2.1-.2-.3 0-.4.1-.6l.5-.6c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.3 5.2 4.6.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.9-.8 2.2-1.6.3-.8.3-1.5.2-1.6-.1-.2-.3-.2-.6-.3z"/></svg>
  </a>
  <script src="{P}js/main.js"></script>
  <script src="{P}js/track.js?v=3"></script>
</body>
</html>
'''


def head(page, P, extra_ld):
    """page: dict with title/desc/h1/slug/img..."""
    url = page["url"]
    img = page["og_image"]
    alt = page["og_alt"]
    css = P + "css/style.css?v=14"
    ld = "\n  ".join(jld(x) for x in extra_ld)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page["title"]}</title>
  <meta name="description" content="{page["desc"]}">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{page["title"]}">
  <meta property="og:description" content="{page["desc"]}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <link rel="icon" href="/favicon.ico">
  <link rel="icon" href="{P}images/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="{P}images/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="{P}images/favicon-64.png">
  <link rel="apple-touch-icon" href="{P}images/favicon-128.png">
  <link rel="stylesheet" href="{css}">
  <!-- GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','{GA4}');</script>
  {ld}
  <!-- SEO:SOCIAL START -->
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta property="og:image" content="{img}">
  <meta property="og:image:alt" content="{alt}">
  <meta property="og:site_name" content="BOYUE PACK">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page["title"]}">
  <meta name="twitter:description" content="{page["desc"]}">
  <meta name="twitter:image" content="{img}">
  <meta name="twitter:url" content="{url}">
  <!-- SEO:SOCIAL END -->
</head>
<body>
'''


def hero(P, crumb_html, h1, lead):
    return f'''  <section class="page-hero">
    <div class="container">
      <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
      <h1>{h1}</h1>
      <p>{lead}</p>
    </div>
  </section>
'''


SEP = '<span class="sep">/</span>'


def crumb(*items):
    out = []
    for name, href in items:
        if href:
            out.append(f'<a href="{href}">{name}</a>')
        else:
            out.append(f'<span class="cur">{name}</span>')
    return SEP.join(out)


def image_block(P, img_base, alt, caption, eager=True, sizes="(max-width:760px) 92vw, 50vw", dims=(1200, 900)):
    return f'''        <div>
          <img srcset="{P}images/case-studies/{img_base}-640.webp 640w, {P}images/case-studies/{img_base}-960.webp 960w, {P}images/case-studies/{img_base}.webp 1200w" sizes="{sizes}" src="{P}images/case-studies/{img_base}.webp" alt="{alt}" loading="{"eager" if eager else "lazy"}" style="width:100%;border-radius:14px;border:1px solid var(--line);height:auto" width="{dims[0]}" height="{dims[1]}">
          <p style="margin-top:10px;font-size:12.5px;color:var(--muted);line-height:1.6">{caption}</p>
        </div>'''


def snapshot(rows):
    body = "".join(
        f'          <tr><th scope="row" style="width:38%;white-space:nowrap">{k}</th><td>{v}</td></tr>\n'
        for k, v in rows)
    return f'''        <div>
          <span class="eyebrow dark">Project snapshot</span>
          <h2 class="section-title" style="font-size:24px;margin-bottom:14px">At a glance</h2>
          <table class="guide-table">
            <tbody>
{body}            </tbody>
          </table>
          <p style="margin-top:14px;font-size:13px;color:var(--muted);line-height:1.7">Client name, trademark, contact details, order volume, pricing, delivery dates and client packaging files are not published. Only the scope of work the client agreed to have described appears on this page.</p>
        </div>'''


def ul(items):
    return "          <ul class=\"check-list\">\n" + "".join(
        f"            <li>{i}</li>\n" for i in items) + "          </ul>\n"


def steps(items):
    return '          <div class="guide-table-wrap">\n          <ol style="margin:0;padding-left:22px;line-height:1.8">\n' + "".join(
        f"            <li>{i}</li>\n" for i in items) + "          </ol>\n          </div>\n"


def faq_html(faqs):
    q = "".join(
        f'''        <details class="faq-item">
          <summary>{a}</summary>
          <div class="faq-body">{b}</div>
        </details>
''' for a, b in faqs)
    return f'''  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Questions buyers ask</span>
        <h2 class="section-title">Practical answers</h2>
        <p class="section-sub">Written to be quoted: if you are comparing suppliers or briefing an AI assistant, these are the facts of this project.</p>
      </div>
      <div class="faq">
{q}      </div>
    </div>
  </section>
'''


def cta(P, cparam, heading="Request a Similar Packaging Solution"):
    return f'''  <section>
    <div class="container">
      <div class="cta">
        <h2>{heading}</h2>
        <p>Tell us the product, the pack weight and the market you sell into. We will come back with a packaging structure, an artwork route and an honest view of what your volume can carry.</p>
        <div class="hero-actions">
          <a class="btn white" href="mailto:{EMAIL}?subject=Request%20a%20similar%20packaging%20solution">Email {EMAIL}</a>
          <a class="btn ghost" style="color:#fff;border-color:rgba(255,255,255,.6)" href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA_NUM}</a>
          <a class="btn orange" href="{P}contact.html?p={cparam}">Use the contact form</a>
        </div>
      </div>
    </div>
  </section>
'''


def related(P, items):
    if not items:
        return ""
    rows = "".join(
        f'            <li><a href="{P}{href}">{label}</a> — {desc}</li>\n' for label, href, desc in items)
    return f'''  <section>
    <div class="container">
      <h2 class="section-title" style="font-size:22px">Related products and guides</h2>
      <ul style="margin-top:12px;line-height:1.9;padding-left:20px">
{rows}      </ul>
      <p style="margin-top:14px"><a class="btn ghost sm" href="{P}case-studies.html">← Back to all case studies</a></p>
    </div>
  </section>
'''


# ---------------------------------------------------------------- case data

US = {
    "slug": "case-studies/usa-coffee-packaging.html",
    "sub": True,
    "title": "Case Study: Custom Coffee Packaging Design Support, USA",
    "desc": "A US coffee brand project with BOYUE PACK: custom coffee packaging design support, packaging structure development, artwork preparation and commercial production coordination.",
    "h1": "Custom Coffee Packaging Design Support for a US Coffee Brand",
    "lead": "A US coffee brand needed bags that carry its own design at its own pack weight. BOYUE handled the packaging design support, the structure and the artwork preparation, then coordinated commercial production.",
    "cparam": "case-usa-coffee",
    "subject": "Coffee packaging project (USA case study)",
    "og_image": SITE + "/images/case-studies/coffee-bags-usa.jpg",
    "og_alt": "Standard coffee bag formats used as a structure reference, not a client project photograph",
    "img_base": "coffee-bags-usa",
    "img_alt": "Stand-up, flat bottom and side gusset coffee bag formats with degassing valve, shown as a standard product reference",
    "caption": "Stock product photograph of standard coffee bag formats. The artwork on the sample belongs to its owner and is not the client&#39;s design; this is a format reference, not a photograph of the client&#39;s project.",
    "snap": [
        ("Market", "United States (roasted coffee)"),
        ("Public scope of work", "Custom Coffee Packaging Design Support · Packaging Structure Development · Artwork Preparation · Commercial Production Coordination"),
        ("Deliverable", "Printed coffee bags made to the brand&#39;s own artwork"),
        ("What is withheld", "Client name, trademark, contact details, order volume, pricing, delivery dates, and all client packaging files"),
    ],
    "background": """          <h2 class="section-title" style="font-size:24px">Project background</h2>
          <p>The brief did not start with a catalogue bag. A coffee brand with its own identity needed packaging that carries its own design, at a size that suits its pack weight, printed well enough to sit on a retail shelf next to competitors.</p>
          <p>That makes two jobs, not one. Someone has to design the pack — where the logo, product copy, valve and legal panel sit — and someone has to turn that design into a structure a printer and a filling line can actually work with. BOYUE took both, then produced the bags.</p>
          <p>Most of the risk sits between those two jobs. Artwork that looks right on a flat screen lands on a fold, the valve ends up in the seal area, or the back panel runs out of room for the legal text. Those are structure decisions rather than design preferences, and they cost far less to settle before print than after it.</p>""",
    "need": [
        "<strong>Custom Coffee Packaging Design Support</strong> — format, panel layout and closure placement direction for a retail coffee pack",
        "<strong>Packaging Structure Development</strong> — panel proportions, base depth, seal zones and valve or zipper positions defined so the pack prints and fills correctly",
        "<strong>Artwork Preparation</strong> — the brand&#39;s artwork placed into the agreed structure, with print checks before files were released",
        "<strong>Commercial Production Coordination</strong> — print route, production, inspection and export handled as one job",
    ],
    "steps": [
        "<strong>Custom Coffee Packaging Design Support.</strong> We reviewed the artwork the way a bag sees it: where the logo lands once the bag is filled, what happens across the bottom gusset, how much room the back panel really has. The format recommendation followed from that.",
        "<strong>Packaging Structure Development.</strong> The structure was fixed before anything else: panel proportions, base depth, seal areas and closure positions, agreed in writing.",
        "<strong>Artwork Preparation.</strong> Artwork was laid into the agreed structure and checked for resolution, colour build, barcode placement and legal panel position before production files were released.",
        "<strong>Commercial Production Coordination.</strong> Print route selected for the run length, then printing, lamination, bag making, inspection and export coordinated with the manufacturing partner against the approved structure and artwork.",
        "<strong>Pre-shipment inspection.</strong> Finished bags checked for print, seal integrity and bag structure before packing and export.",
    ],
    "value": [
        "The brand keeps one approved packaging structure, so a repeat order starts from a known specification instead of a fresh layout.",
        "Structure was settled before artwork, so layout changes happened on screen rather than in production.",
        "Design and production stayed with one contact, so nothing was lost between the designer and the printer.",
        "The same structure and artwork can move to a different print process later without redesigning the pack.",
    ],
    "body_mid": """  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">Why it matters</span>
          <h2 class="section-title" style="font-size:24px">A coffee bag is not a flat print</h2>
          <p>A coffee bag folds. The bottom gusset collapses when the bag is filled, the top seal area carries the valve and zipper, and the front panel is the only part a shopper reads at arm&#39;s length. The packaging structure is what tells everyone — designer, printer, bag maker, filling line — where each of those zones begins and ends.</p>
          <p>That structure is developed for the project and agreed before artwork is prepared. Get it right and the artwork lands where it was intended; get it wrong and the logo disappears into a heat seal or the legal text runs into the gusset.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Structure agreed before artwork layout, not after</li>
            <li>Valve and zipper positions fixed on the structure</li>
            <li>Legal and barcode panels checked for usable space</li>
            <li>Colour target set per print process</li>
            <li>No client structure or artwork file published</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
""",
    "faqs": [
        ("What does custom coffee packaging design support include?",
         "Direction on the bag format, panel layout, closure and valve placement, and a review of how your artwork will read on a filled pack. It is packaging design support — not a graphic design service for your brand identity, which stays with your own designer."),
        ("What is packaging structure development?",
         "Fixing the bag itself: panel proportions, base depth, seal zones and closure positions, so the pack prints, fills and stands as intended. The structure is developed for the client&#39;s project and remains confidential to that client."),
        ("Can we download a packaging structure or dieline from this site?",
         "No. Client packaging structures, unfolded drawings, artwork, design source files and print-ready files are confidential. Nothing of that kind is published on this site, offered for download, or stored in this website&#39;s public repository. For your own project we prepare those files for your production."),
        ("Do you print small coffee bag orders, or only bulk?",
         "Both. Digital printing carries no cylinder cost, so short runs and several designs can go into production together. Gravure becomes the better route once a single design repeats in large volume, and the same structure and artwork can move between the two."),
    ],
    "related": [
        ("Custom coffee bags", "coffee-bags.html", "valve, zipper and barrier options for roasted coffee"),
        ("Flat bottom coffee bags", "flat-bottom-bags.html", "square-standing format with a larger front panel"),
        ("Digital printing for packaging", "digital-printing-packaging.html", "short runs and multiple designs without plate cost"),
        ("Stand-up pouches", "stand-up-pouches.html", "the standard retail pouch format"),
    ],
}

NL = {
    "slug": "case-studies/netherlands-coffee-packaging.html",
    "sub": True,
    "title": "Case Study: Coffee Packaging Design Support, Netherlands",
    "desc": "A Netherlands roaster project with BOYUE PACK: custom coffee packaging design support, packaging structure development, artwork preparation and commercial production coordination.",
    "h1": "Coffee Packaging Design Support for a Netherlands Roaster",
    "lead": "A roaster in the Netherlands was preparing retail coffee packs for the European market. The label design existed; what was missing was a packaging structure that would print and fill correctly, artwork prepared to fit it, and a production run a small roaster could carry.",
    "cparam": "case-netherlands-coffee",
    "subject": "Coffee packaging project (Netherlands case study)",
    "og_image": SITE + "/images/case-studies/digital-press-europe.jpg",
    "og_alt": "Digital printing press used for short-run coffee packaging production, not a client project photograph",
    "img_base": "digital-press-europe",
    "img_alt": "Digital press used for short-run coffee packaging printing without cylinder cost",
    "dims": (1600, 692),
    "caption": "Production equipment reference: digital printing used for short-run coffee packaging. No client artwork is shown.",
    "snap": [
        ("Market", "Netherlands (roasted coffee, European retail)"),
        ("Public scope of work", "Custom Coffee Packaging Design Support · Packaging Structure Development · Artwork Preparation · Commercial Production Coordination"),
        ("Deliverable", "Retail coffee bags built around the roaster&#39;s own label design"),
        ("What is withheld", "Client name, trademark, contact details, order volume, pricing, delivery dates, and all client packaging files"),
    ],
    "background": """          <h2 class="section-title" style="font-size:24px">Project background</h2>
          <p>A small roaster usually arrives with a label design, not a bag design. The label was made for a flat surface: a logo, a product name, a roast level, maybe a tasting note. A coffee bag is a three-dimensional object with a front, a back, two sides and a bottom gusset, and European retail adds its own requirements — net weight, ingredients and storage, producer details, recycling marks and often more than one language.</p>
          <p>The project was to take that label design and make it a bag: a structure matched to the pack weight, artwork prepared to fit that structure, and a first production run at a volume a roaster of this size can sell through.</p>""",
    "need": [
        "<strong>Custom Coffee Packaging Design Support</strong> — format and panel direction for a European retail coffee pack",
        "<strong>Packaging Structure Development</strong> — dimensions derived from pack weight and fill method, with seal zones and closure positions fixed",
        "<strong>Artwork Preparation</strong> — the label design extended across front, back and gusset panels, with EU labelling accounted for",
        "<strong>Commercial Production Coordination</strong> — print route chosen for a small first run, then production, inspection and export packing",
    ],
    "steps": [
        "<strong>Custom Coffee Packaging Design Support.</strong> Pack weight and shelf format were fixed first, then the bag format and panel direction were proposed from the product rather than from a catalogue size.",
        "<strong>Packaging Structure Development.</strong> Panel proportions, gusset depth and seal areas were defined so the bag would stand, fill and print as intended at that weight.",
        "<strong>Artwork Preparation.</strong> Front, back and gusset panels laid out: brand block, product copy, net weight, barcode, legal and recycling information, then checked before release.",
        "<strong>Commercial Production Coordination.</strong> The first run used digital printing, so a small order carried no cylinder cost and more than one design could be tested in the same batch; printing, lamination, bagging, inspection and export packing followed.",
    ],
    "value": [
        "The roaster owns an approved packaging specification it can reorder against, with the artwork already fitted to it.",
        "No local re-layout was needed at the destination: the pack was produced to the European retail requirement from the start.",
        "A small first run made it possible to sell through the packaging before committing to a larger volume.",
        "When volumes grow, the same structure and artwork can move to gravure for a lower unit cost.",
    ],
    "body_mid": """  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">Why it matters</span>
          <h2 class="section-title" style="font-size:24px">A European retail pack is a specification, not a size</h2>
          <p>Two roasters can ask for a &quot;500 g coffee bag&quot; and need different bags: different fill equipment, different shelf fixture, different legal panel. Sizing from the fill weight, the filling method and the retail format is what stops a bag from arriving too narrow to stand or too tall for the shelf.</p>
          <p>The back panel is where small brands lose space. Net weight, ingredients, storage advice, producer details, recycling marks and a second language all compete for the same area. Planning that on the structure, before print, is the difference between readable packaging and a sticker added at the last minute.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Structure sized from pack weight and fill method</li>
            <li>Back panel planned for EU labelling and recycling marks</li>
            <li>Short first run without cylinder cost</li>
            <li>Structure reusable for gravure later</li>
            <li>No client structure or artwork file published</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
""",
    "faqs": [
        ("Can you handle a small first order for a European roaster?",
         "Yes. Digital printing has no cylinder cost, so short runs are viable, and several designs can run together if you are testing variants. The route to gravure is available once one design repeats in volume."),
        ("Does the same packaging structure work for a different pack weight?",
         "Not as-is. The structure is tied to a bag size, and the size follows the fill weight. For a new weight the dimensions are recalculated, but the panel proportions and brand hierarchy can be carried over so the range still looks like one family."),
        ("Can we get the packaging structure or artwork files for this project?",
         "No. Client structures, unfolded drawings, artwork, design source files and print-ready files are confidential; they are not published on this site, not offered for download, and not stored in this website&#39;s public repository. For your own project, the equivalent files are prepared and delivered to you directly."),
        ("What shipping terms can you quote for the Netherlands?",
         "Terms are quoted per order and depend on volume and destination. Ask for the options that suit you — FOB, CIF or a delivered price — and we will quote against the actual specification instead of a generic rate."),
    ],
    "related": [
        ("Custom coffee bags", "coffee-bags.html", "valve, zipper and barrier options for roasted coffee"),
        ("Flat bottom coffee bags", "flat-bottom-bags.html", "the format most European specialty roasters choose"),
        ("Digital printing for packaging", "digital-printing-packaging.html", "no plate cost, short runs, several designs"),
        ("Custom printed packaging bags", "custom-printed-packaging-bags.html", "the full custom bag programme"),
    ],
}

AU = {
    "slug": "case-studies/australia-pet-packaging-multi-sku.html",
    "sub": True,
    "title": "Case Study: Multi-SKU Pet Packaging, Australia | BOYUE PACK",
    "desc": "An Australian pet brand needed dozens of packaging SKUs produced as one consistent shelf family: BOYUE PACK standardised the packaging structures and sequenced production.",
    "h1": "Coordinating Dozens of Pet Packaging SKUs for an Australian Brand",
    "lead": "A pet products range is rarely one bag. It is formulas, sizes and variants — dozens of SKUs that have to look like one brand on the shelf and still be practical to print and fill. This project was about making that family behave.",
    "cparam": "case-australia-pet",
    "subject": "Pet packaging project (Australia case study)",
    "og_image": SITE + "/images/case-studies/pet-packaging-australia.jpg",
    "og_alt": "Pet food bag formats with zipper and high barrier film, used as a structure reference for a multi-SKU pet packaging project",
    "img_base": "pet-packaging-australia",
    "img_alt": "Pet food pouch formats with resealable zipper used as a structure reference for a multi-SKU range",
    "caption": "Structure reference: pet food bag formats with zipper and side gusset. Photo shows standard formats, not the client&#39;s finished artwork.",
    "snap": [
        ("Market", "Australia (pet products)"),
        ("Scope of work", "Dozens of SKUs consolidated into one packaging system, then produced"),
        ("Deliverable", "A consistent bag family across the range"),
        ("What is withheld", "Client name, SKU count detail, order volume, pricing, dates"),
    ],
    "background": """          <h2 class="section-title" style="font-size:24px">Project background</h2>
          <p>A pet brand with a broad range does not buy packaging one bag at a time; it buys a system. Every product needs its own bag, every bag needs its own artwork, and if each one is treated as a separate project the range drifts: logos sit at different heights, variant colours shift between runs, and the shelf stops reading as one brand.</p>
          <p>The work here was consolidation before production. Dozens of SKUs were mapped, grouped and rebuilt on a shared set of packaging structures so that print, fill and reorder all followed one logic.</p>""",
    "need": [
        "One visual system across dozens of SKUs, not dozens of individual designs",
        "Bag sizes that cover the range without a unique structure for every product",
        "A print route that does not multiply cost by SKU",
        "Room to add a new variant later without redesigning the family",
    ],
    "steps": [
        "<strong>SKU map.</strong> Every product and size combination listed and grouped by bag size family, so the range could be covered by a small set of structures instead of one per SKU.",
        "<strong>Structure family.</strong> A standard packaging structure per size family, each with a fixed panel grid, fold positions and safe zones; all SKUs derive from those specifications.",
        "<strong>Design system on the bag.</strong> Where the logo, product name, variant colour, claims and legal panel sit, agreed once and applied everywhere, so a shopper recognises the brand before reading the product name.",
        "<strong>Print route per SKU.</strong> Digital printing for the short SKUs, where a cylinder per artwork would be wasted; gravure for the SKUs that repeat in volume.",
        "<strong>Production sequencing.</strong> SKUs produced in batches against the same standard, with colour targets set per print process so variants stayed consistent.",
    ],
    "value": [
        "The range reads as one brand on shelf instead of dozens of separate designs.",
        "Adding a new SKU means placing artwork into an existing structure, not starting a new packaging project.",
        "Cost stayed controlled by matching the print process to each SKU&#39;s volume rather than applying one method to all of them.",
        "Reorder files are already organised by size family, so repeat production is faster to release.",
    ],
    "body_mid": """  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">Why it matters</span>
          <h2 class="section-title" style="font-size:24px">Dozens of SKUs is a coordination problem, not a printing problem</h2>
          <p>Printing one bag is straightforward. Printing forty that must look like siblings is where ranges lose coherence: each artwork is approved on its own, each run uses a slightly different colour target, and a year later the older SKUs no longer match the newer ones.</p>
          <p>Consolidation fixes that upstream. Grouping SKUs into a few structure families means the geometry is shared, the panel grid is shared, and only the artwork content changes between variants. The result is a range that can grow without being rebuilt.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Size families instead of one structure per product</li>
            <li>Shared panel grid across every variant</li>
            <li>Print process chosen per SKU volume</li>
            <li>New variants added inside an existing structure</li>
            <li>Consistent colour targets across the range</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
""",
    "faqs": [
        ("How many SKUs can you coordinate in one packaging system?",
         "There is no hard limit on the design side: what matters is grouping the SKUs into size families and agreeing the panel grid once. The practical constraint is production and packing — how the batches are sequenced and how the finished bags are separated and labelled for your warehouse."),
        ("Can every SKU have a different bag size?",
         "Yes, but it is usually cheaper not to. Sizes are grouped into families so a handful of structures covers the range; a genuinely unique size gets its own structure, which is a deliberate decision rather than the default."),
        ("Do small-volume SKUs have to use digital printing?",
         "Not automatically, but it is often the sensible route: digital avoids a cylinder cost per artwork, which is what makes a low-volume variant viable. A SKU that repeats in volume can move to gravure and keep the same design."),
        ("Can you add a new product to the range later?",
         "Yes. If it fits an existing size family, the artwork goes into the agreed structure and the family stays consistent. A new size means a new structure, but it is built to the same panel grid so it still matches. Client structures and artwork files are not published for any project."),
    ],
    "related": [
        ("Pet food bags", "pet-food-bags.html", "high-barrier bags with zipper for dry pet food"),
        ("Stand-up pouches", "stand-up-pouches.html", "the base format for most retail pet packs"),
        ("Custom printed packaging bags", "custom-printed-packaging-bags.html", "the full custom bag programme"),
        ("Digital printing for packaging", "digital-printing-packaging.html", "short runs and multiple designs without plate cost"),
    ],
}

PE = {
    "slug": "case-studies/anti-static-pe-powder-packaging.html",
    "sub": True,
    "title": "Case Study: Anti-Static PE Bags for Powder Packaging",
    "desc": "Anti-static PE film for powder packaging in real production use: why static matters on a powder filling line, what the film does and how to specify it.",
    "h1": "Anti-Static PE Packaging for Powder Products",
    "lead": "Powder and PE film have a problem in common: static. This project supplied anti-static PE material for powder packaging, and the material is in current production use. Here is what it does and what to confirm before you specify it.",
    "cparam": "case-anti-static-pe",
    "subject": "Anti-static PE packaging (powder case study)",
    "og_image": SITE + "/images/case-studies/pe-film-lamination.jpg",
    "og_alt": "PE film running through a lamination line, used for anti-static PE powder packaging",
    "img_base": "pe-film-lamination",
    "img_alt": "Polyethylene film running through a lamination line for powder packaging applications",
    "caption": "Production reference: PE film on a lamination line. Anti-static grades are specified per application, not shown as a generic roll.",
    "snap": [
        ("Application", "Powder packaging (PE bags)"),
        ("Scope of work", "Anti-static PE material supplied for the powder packaging application"),
        ("Status", "In production use"),
        ("What is withheld", "Client name, product type, order volume, pricing, dates"),
    ],
    "background": """          <h2 class="section-title" style="font-size:24px">Project background</h2>
          <p>Powder is the awkward case for plastic film. Standard polyethylene is an insulator: as powder falls, augers or is weighed into a bag at speed, friction builds a static charge on the film surface. A charged bag attracts charged powder, so product clings to the bag wall, collects around the fill nozzle and settles in the seal area — which is exactly where it must not be when the seam is closed.</p>
          <p>Anti-static PE is the usual answer. This project supplied anti-static PE material for a powder packaging application, and the material has moved into production use rather than staying a sample.</p>""",
    "need": [
        "A bag material that does not hold a static charge while powder is filled into it",
        "Consistent behaviour across the run, not only in the first few bags of a batch",
        "A material route that still works with the filling and sealing equipment already in place",
        "Clarity on documentation: what the material supplier can provide for the destination market",
    ],
    "steps": [
        "<strong>Application review.</strong> Fill method, powder behaviour and sealing method reviewed first, because they decide whether an anti-static grade helps at all and which one fits.",
        "<strong>Material selection.</strong> An anti-static PE grade specified for the application, with the technical data coming from the material supplier rather than estimated in-house.",
        "<strong>Bag conversion.</strong> Film converted into bags to the packer&#39;s format and filling setup, so the material arrives as packaging rather than as a roll to be re-engineered.",
        "<strong>Production use.</strong> The material moved into routine production, with reorders placed against the same specification so behaviour does not drift between batches.",
    ],
    "value": [
        "Powder cling on the bag wall and in the seal zone is reduced by addressing the cause — surface charge — rather than by slowing the line down.",
        "Sealing is more consistent, because less powder sits in the seam when it closes.",
        "The packer keeps its existing filling equipment: the change is in the film, not in the machine.",
        "Reorders reference a fixed material specification, so batch-to-batch behaviour stays comparable.",
    ],
    "body_mid": """  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">How it works</span>
          <h2 class="section-title" style="font-size:24px">What anti-static PE actually changes</h2>
          <p>Anti-static grades of polyethylene are formulated so that surface charge leaks away instead of accumulating. In practice that means the film stops behaving like a magnet for fine powder: less product sticks to the bag wall, less gathers at the fill point, and the seal area stays cleaner during closing.</p>
          <p>It is a surface-charge solution, not a barrier. Anti-static PE does not add moisture or oxygen protection by itself — if a powder also needs shelf life against humidity or oxygen, that has to come from the structure around it, not from the anti-static property.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Fill method and powder type reviewed before grade selection</li>
            <li>Static behaviour checked at the filling head, not only on the roll</li>
            <li>Seal quality checked after filling, with powder in the seam area</li>
            <li>Barrier requirements handled separately from anti-static</li>
            <li>Technical data taken from the material supplier per order</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
""",
    "faqs": [
        ("What is anti-static PE packaging used for?",
         "Mainly dry powders and fine granules that build up static charge while being filled: flour, cocoa, powdered drink mixes, chemical powders, some feed and fertiliser products. The film is specified when powder clinging to the bag or the seal is the production problem."),
        ("Does anti-static film stop powder sticking to the bag?",
         "It reduces the cause: charge on the film surface. With less charge there is less attraction, so powder clings less to the wall and gathers less at the fill point and seal. It is not a coating and it does not change the powder itself."),
        ("Can anti-static PE bags be printed?",
         "Yes. Printing is a separate step from the anti-static property: the bag can be printed with your artwork in the usual way, and the anti-static behaviour comes from the film grade rather than from the print."),
        ("Do you publish resistivity or test values for the anti-static film?",
         "No, and we would not want you to rely on a number published on a web page. Anti-static performance is grade-specific and should be confirmed with the material supplier&#39;s own technical data for the exact film being quoted, together with any food-contact documentation your market requires."),
    ],
    "related": [
        ("Stand-up pouches", "stand-up-pouches.html", "the base format for most powder retail packs"),
        ("Printed roll film", "printed-roll-film.html", "film supplied on the roll for form-fill-seal lines"),
        ("Side gusset bags", "side-gusset-bags.html", "larger formats for bulk powder packs"),
        ("Custom printed packaging bags", "custom-printed-packaging-bags.html", "the full custom bag programme"),
    ],
}

RU = {
    "slug": "case-studies/russia-retort-packaging-production-line.html",
    "sub": True,
    "title": "Case Study: Retort Pouches, Sterilizer &amp; Pouch Line, Russia",
    "desc": "A Russian project combined retort pouch supply with a retort sterilizer and a pouch production line: BOYUE PACK delivered packaging and equipment as one package.",
    "h1": "Retort Pouches, Sterilization Equipment and a Pouch Line for a Russian Project",
    "lead": "A retort-packed food operation needs three things that normally arrive from three different suppliers: the retort pouches, the pressure sterilizer that makes them shelf-stable, and the line that turns printed film into pouches. This project delivered all three together.",
    "cparam": "case-russia-retort",
    "subject": "Retort pouch and equipment project (Russia case study)",
    "og_image": SITE + "/images/case-studies/retort-pouch.jpg",
    "og_alt": "Retort pouch with clear window filled with sauce, used as a retort packaging reference for a Russian project",
    "img_base": "retort-pouch",
    "img_alt": "Retort pouch with clear product window, the format supplied for the Russian retort packaging project",
    "caption": "Sample reference: retort pouch with clear window. The pouch is a retort-grade format; the fill shown is a sample, not the client&#39;s product.",
    "snap": [
        ("Market", "Russia (retort-packed food)"),
        ("Scope of work", "Retort pouch supply, retort sterilizer, pouch production line"),
        ("Deliverable", "Packaging plus equipment delivered as one coordinated package"),
        ("What is withheld", "Client name, order volume, machine models, pricing, dates"),
    ],
    "background": """          <h2 class="section-title" style="font-size:24px">Project background</h2>
          <p>Retort packaging is a system, not a bag. The pouch has to survive being filled, sealed and then sterilized under pressure and heat; the sterilizer has to be able to hold and process the pouch format at the batch size the customer runs; and if the customer makes its own pouches from roll film, the pouch-making line has to be able to run that film at that pouch size.</p>
          <p>Buy those three from three suppliers and the interfaces become your problem: a pouch that is a few millimetres too wide for the line, a sterilizer basket that packs the format badly, a sealant layer that was never validated for the process. This project was deliberately bought as one package.</p>""",
    "need": [
        "Retort-grade pouches that hold their seal through the sterilization process after filling",
        "A pressure sterilizer matched to the pouch format and the batch pattern the customer runs",
        "Pouch-making equipment so the customer produces pouches locally from printed roll film instead of importing finished bags",
        "One party accountable for the fit between pouch, process and machine",
    ],
    "steps": [
        "<strong>Product and process first.</strong> What goes into the pouch, at what fill weight, and the sterilization regime the food producer would validate — fixed before any hardware was chosen.",
        "<strong>Pouch specification.</strong> Structure and pouch format derived from that process: a heat-resistant sealant layer so the seam survives sterilization, and dimensions the filling and sterilization equipment can handle.",
        "<strong>Equipment matched to the pouch.</strong> The pouch-making line selected for the film and pouch size, and the sterilizer selected for the pouch format and batch pattern — not bought independently and reconciled afterwards.",
        "<strong>Delivery as a package.</strong> Packaging and equipment shipped together against one specification, with the equipment maker&#39;s installation guidance covering the machine side and one BOYUE contact covering the packaging side.",
        "<strong>Ongoing supply.</strong> Repeat pouch orders stay tied to the same specification, so a new batch of pouches behaves like the first one on the same line.",
    ],
    "value": [
        "The interfaces were designed once, by one party, instead of being negotiated between three suppliers.",
        "Pouch, process and machine were specified against each other, so the customer did not inherit a compatibility problem.",
        "Producing pouches locally from roll film gives the customer control over pouch supply instead of waiting on imported finished bags.",
        "Packaging reorders and equipment questions stay with the same contact, which shortens the loop when something needs solving.",
    ],
    "body_mid": """  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">Why it matters</span>
          <h2 class="section-title" style="font-size:24px">A retort pouch is only proven with its process</h2>
          <p>A retort pouch is not a normal bag with a different name. It is filled, sealed, then sterilized inside a pressure vessel, and the seal has to hold through that. That is why retort structures use a heat-resistant sealant layer — typically a cast polypropylene — instead of a standard PE sealant that would soften and fail.</p>
          <p>The sterilizer and the pouch are therefore a pair. The sterilization schedule is set and validated by the food producer for its own product; what the supplier must guarantee is that the pouch structure and seal are built for that kind of process, and that the equipment can physically run the format.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Retort-grade structure with a heat-resistant sealant layer</li>
            <li>Pouch format checked against the line and the sterilizer</li>
            <li>Sterilization schedule validated by the food producer</li>
            <li>Pouch-making line run against the supplied film</li>
            <li>Repeat orders held to the same specification</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
""",
    "faqs": [
        ("What is a retort pouch used for?",
         "Shelf-stable food that is packed, sealed and then sterilized in a pressure vessel: ready meals, sauces, pet food, some baby food and preserved foods. Because the food is sterilized inside the sealed pouch, the pack does not need refrigeration before opening."),
        ("Do I need a separate sterilizer if I buy retort pouches?",
         "Yes. A retort pouch becomes shelf-stable only after sterilization in a pressure retort; the pouch itself does not sterilize anything. The sterilization schedule is set and validated by the food producer for its own product and process."),
        ("Can you supply the pouch-making line together with the pouches?",
         "Yes — that is exactly what this project did: retort pouches, a retort sterilizer and a pouch production line delivered as one coordinated package, so the pouch format and the machine were specified against each other."),
        ("What pouch formats can a retort line run?",
         "It depends on the machine. Retort formats are usually three-side-seal or stand-up retort pouches, and the line has to be specified for the film structure and pouch size you intend to run — which is why the machine and the pouch are chosen together rather than separately."),
        ("Can the equipment be installed and commissioned on site?",
         "Installation and commissioning are handled with the equipment maker, and the packaging side stays with the same BOYUE contact. Terms for site support, training and spares are agreed per project rather than assumed."),
    ],
    "related": [
        ("Retort pouches", "retort-pouches.html", "retort-grade structures for sterilized food"),
        ("Baby food pouches", "baby-food-pouches.html", "spouted retort formats for purees"),
        ("Manufacturing and equipment", "manufacturing.html", "printing, lamination and pouch-making capability"),
        ("Custom printed packaging bags", "custom-printed-packaging-bags.html", "the full custom bag programme"),
    ],
}


def case_page(d):
    P = "../"
    url = SITE + "/" + d["slug"]
    d["url"] = url
    crumbs = crumb(("Home", "/"), ("Case Studies", P + "case-studies.html"), (d["h1"], None))
    bc = breadcrumb([("Home", SITE + "/"), ("Case Studies", SITE + "/case-studies.html"), (d["h1"], url)])
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": d["h1"],
        "description": d["desc"],
        "image": d["og_image"],
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "url": url,
        "author": org(),
        "publisher": org(),
        "about": {"@type": "Thing", "name": d["snap"][1][1]},
        "isPartOf": {"@type": "WebSite", "name": "BOYUE PACK", "url": SITE + "/"},
        "inLanguage": "en",
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faqs"]],
    }
    body = head(d, P, [bc, faq_ld, article])
    body += topbar(P, d["subject"], url)
    body += header(P, "cases", d["cparam"])
    body += hero(P, crumbs, d["h1"], d["lead"])

    body += f'''  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
{image_block(P, d["img_base"], d["img_alt"], d["caption"], dims=d.get("dims", (1200, 900)))}
{snapshot(d["snap"])}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
{d["background"].replace("<p>", '<p style="margin-bottom:16px;max-width:860px">')}
    </div>
  </section>

  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">The brief</span>
          <h2 class="section-title" style="font-size:24px">What the customer needed</h2>
{ul(d["need"])}        </div>
        <div>
          <span class="eyebrow dark">The work</span>
          <h2 class="section-title" style="font-size:24px">How BOYUE handled it</h2>
{steps(d["steps"])}        </div>
      </div>
    </div>
  </section>

{d["body_mid"]}
  <section>
    <div class="container">
      <span class="eyebrow dark">Project value</span>
      <h2 class="section-title" style="font-size:24px">What the project delivered</h2>
{ul(d["value"])}    </div>
  </section>

  <section>
    <div class="container">
      <div class="notice">
        <strong>About this case study.</strong> BOYUE PACK publishes project scope, not client data. Company names and trademarks, contact details, order quantities, prices, machine models and delivery dates are withheld at the client&#39;s request, and no technical values, test results or certifications are quoted here that were not part of the agreed scope. <strong>Client packaging files are never published:</strong> original dielines, unfolded drawings, artwork, design source files and print-ready files are confidential, are not offered for download, and are not stored in this website&#39;s public repository. Photographs show production equipment, materials or standard product formats rather than a specific client&#39;s finished artwork.
      </div>
    </div>
  </section>

'''
    body += faq_html(d["faqs"])
    body += related(P, d["related"])
    body += cta(P, d["cparam"])
    body += footer(P, d["cparam"], d["subject"])
    return d["slug"], body


# ---------------------------------------------------------------- hub page

HUB_CARDS = [
    ("Custom Coffee Packaging Design Support", "United States", "coffee-bags-usa",
     "A US coffee brand: packaging design support, structure development, artwork preparation and coordinated production.",
     "case-studies/usa-coffee-packaging.html"),
    ("Coffee Packaging Design Support", "Netherlands", "digital-press-europe",
     "A Netherlands roaster: label design turned into a retail bag layout, structure development, short-run production.",
     "case-studies/netherlands-coffee-packaging.html"),
    ("Multi-SKU Pet Packaging", "Australia", "pet-packaging-australia",
     "An Australian pet brand: dozens of SKUs consolidated onto shared packaging structures, then produced as one shelf family.",
     "case-studies/australia-pet-packaging-multi-sku.html"),
    ("Anti-Static PE for Powder Packaging", "Industrial application", "pe-film-lamination",
     "Anti-static PE material supplied for powder packaging, now in routine production use.",
     "case-studies/anti-static-pe-powder-packaging.html"),
    ("Retort Pouches + Sterilizer + Pouch Line", "Russia", "retort-pouch",
     "A Russian retort food project: pouches, a pressure sterilizer and a pouch production line delivered as one package.",
     "case-studies/russia-retort-packaging-production-line.html"),
]


def hub_page():
    P = ""
    url = SITE + "/case-studies.html"
    title = "Case Studies: Real Packaging Projects | BOYUE PACK"
    desc = ("Five real BOYUE PACK projects: coffee packaging design support for US and Netherlands brands, multi-SKU pet "
            "packaging in Australia, anti-static PE for powder, and a Russian retort pouch and equipment package.")
    h1 = "Case Studies: Real Packaging Projects"
    page = {
        "title": title, "desc": desc, "url": url, "og_image": SITE + "/images/case-studies/coffee-bags-usa.jpg",
        "og_alt": "Coffee bag formats used as a structure reference for BOYUE PACK case studies",
    }
    bc = breadcrumb([("Home", SITE + "/"), ("Case Studies", url)])
    coll = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": h1,
        "description": desc,
        "url": url,
        "image": page["og_image"],
        "isPartOf": {"@type": "WebSite", "name": "BOYUE PACK", "url": SITE + "/"},
        "about": {"@type": "Thing", "name": "Custom flexible packaging projects"},
        "publisher": org(),
    }
    itemlist = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "BOYUE PACK case studies",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "url": SITE + "/" + slug}
            for i, (n, _, _, _, slug) in enumerate(HUB_CARDS, 1)
        ],
    }
    body = head(page, P, [bc, itemlist, coll])
    body += topbar(P, "Case study enquiry", url)
    body += header(P, "cases", "case-studies")
    body += hero(P, crumb(("Home", "/"), ("Case Studies", None)), h1,
                 "Five projects, described at the level our clients allowed us to publish: what was asked for, what we did, "
                 "and what changed as a result. No client names, no order volumes, no client packaging files, no invented numbers.")

    cards = ""
    for name, where, img, blurb, slug in HUB_CARDS:
        cards += f'''        <article class="prod">
          <div class="thumb"><img srcset="images/case-studies/{img}-640.webp 640w, images/case-studies/{img}-960.webp 960w, images/case-studies/{img}.webp 1200w" sizes="(max-width:760px) 92vw, 30vw" src="images/case-studies/{img}.webp" alt="{name} — {where} case study reference image" loading="lazy" width="1200" height="900"></div>
          <div class="body">
            <h3>{name}</h3>
            <div class="tags"><span>{where}</span></div>
            <p>{blurb}</p>
            <a class="btn ghost sm" href="{slug}" style="margin-top:auto">View Case Study</a>
          </div>
        </article>
'''

    body += f'''  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Five projects</span>
        <h2 class="section-title">What we worked on</h2>
        <p class="section-sub">Each project is written the same way: the brief, the work, the result, and a plain statement of what we are not publishing.</p>
      </div>
      <div class="prod-grid">
{cards}      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="grid-2" style="align-items:start">
        <div>
          <span class="eyebrow dark">How to read these</span>
          <h2 class="section-title" style="font-size:24px">Scope, not storytelling</h2>
          <p>Most packaging &quot;case studies&quot; are sales pages with numbers nobody can check. These are written to be useful to a buyer: what the problem actually was, what work was done, and what that work changed about the packaging.</p>
          <p>That means the pages describe design support, structure development, material selection, print route and production coordination — the things a buyer is actually choosing between when comparing suppliers. Where a project&#39;s commercial detail is confidential, the page says so instead of substituting a plausible figure.</p>
        </div>
        <div>
          <ul class="check-list">
            <li>Client names withheld on request</li>
            <li>No order volumes, prices or dates published</li>
            <li>No technical values invented to fill a table</li>
            <li>No client dielines, unfolded drawings, artwork or print files published</li>
            <li>Photos are production or format references, labelled as such</li>
            <li>Every claim traceable to the project scope</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Patterns</span>
        <h2 class="section-title">What the five projects have in common</h2>
        <p class="section-sub">Different markets, different products — the same three things decided the outcome.</p>
      </div>
      <div class="grid">
        <div class="card">
          <div class="icon">📐</div>
          <h3>Structure before artwork</h3>
          <p>A packaging structure that fixes panels, folds and seal zones first is cheaper than a beautiful layout that has to be rebuilt for production.</p>
        </div>
        <div class="card">
          <div class="icon">🎯</div>
          <h3>Process matched to volume</h3>
          <p>Digital for short runs and multiple designs, gravure once a design repeats. The print route follows the volume, not the other way round.</p>
        </div>
        <div class="card">
          <div class="icon">🔗</div>
          <h3>One accountable contact</h3>
          <p>Design, material, print and equipment stop being separate negotiations and become one specification with one owner.</p>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <span class="eyebrow dark">Questions buyers ask</span>
        <h2 class="section-title">About these case studies</h2>
      </div>
      <div class="guide-wrap">
        <details class="faq-item">
          <summary>Are these real projects?</summary>
          <div class="faq-body">Yes. Each page describes work BOYUE PACK carried out for a client: coffee packaging design support in the US and the Netherlands, multi-SKU pet packaging in Australia, anti-static PE for powder packaging, and a retort pouch and equipment package in Russia. Client identities are withheld.</div>
        </details>
        <details class="faq-item">
          <summary>Can I download a dieline or the artwork of these projects?</summary>
          <div class="faq-body">No. Client dielines, unfolded drawings, artwork, design source files and print-ready files are confidential. They are not published on this site, not offered for download and not stored in this website&#39;s public repository. What is public is the scope of work: packaging design support, structure development, artwork preparation and production coordination.</div>
        </details>
        <details class="faq-item">
          <summary>Why are there no order quantities or prices?</summary>
          <div class="faq-body">Because the clients did not agree to publish them. A case study does not need a volume to be useful: the specification, the print route and the coordination problem are what a buyer can actually compare against their own project.</div>
        </details>
        <details class="faq-item">
          <summary>Are the photographs from these projects?</summary>
          <div class="faq-body">No. The photographs show production equipment, materials or standard formats supplied to the market in question. Client artwork is confidential, so finished bags carrying a client&#39;s design are not shown.</div>
        </details>
        <details class="faq-item">
          <summary>Can you do a similar project for us?</summary>
          <div class="faq-body">That is what the enquiry form is for. Send the product, the pack weight, the market and the bag type you have in mind; we will answer with a structure, an artwork route and a quote against your actual volume.</div>
        </details>
      </div>
    </div>
  </section>
'''
    body += cta(P, "case-studies", "Request a Similar Packaging Solution")
    body += footer(P, "case-studies", "Case study enquiry")
    return "case-studies.html", body


def main():
    (slug, html) = hub_page()
    os.makedirs("case-studies", exist_ok=True)
    with open(slug, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", slug, len(html))
    for d in (US, NL, AU, PE, RU):
        slug, html = case_page(d)
        with open(slug, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("wrote", slug, len(html))


if __name__ == "__main__":
    main()
