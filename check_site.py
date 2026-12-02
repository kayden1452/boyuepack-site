#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static checks for the site: links, canonicals, JSON-LD, meta, H1."""
import glob
import json
import os
import re

files = [f for f in sorted(glob.glob("*.html")) if f not in ("monitor.html",)]
errors, warns = [], []

for f in files:
    html = open(f, encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
    canon = re.search(r'<link rel="canonical" href="(.*?)"', html)
    h1 = re.findall(r"<h1[^>]*>", html)

    if not title:
        errors.append("%s: no title" % f)
    elif len(title.group(1)) > 65:
        warns.append("%s: title %d chars" % (f, len(title.group(1))))
    if not desc:
        errors.append("%s: no meta description" % f)
    elif not (110 <= len(desc.group(1)) <= 230):
        warns.append("%s: description %d chars" % (f, len(desc.group(1))))
    if not canon:
        errors.append("%s: no canonical" % f)
    else:
        expect = "https://boyuepackaging.com/" + ("" if f == "index.html" else f)
        if canon.group(1) != expect:
            errors.append("%s: canonical %s expected %s" % (f, canon.group(1), expect))
        if "www." in canon.group(1):
            errors.append("%s: canonical uses www" % f)
    if len(h1) != 1:
        errors.append("%s: %d h1 tags" % (f, len(h1)))

    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(block)
        except Exception as exc:
            errors.append("%s: invalid JSON-LD (%s)" % (f, exc))

    # internal links resolve to real files
    for href in re.findall(r'href="([^"]+)"', html):
        if href.startswith(("http", "mailto", "tel", "#", "//")):
            continue
        target = href.split("#")[0].split("?")[0]
        if target.startswith("/"):
            target = target.lstrip("/")
        if target and not target.startswith(("css/", "js/", "images/")) and not os.path.exists(target):
            errors.append("%s: broken internal link %s" % (f, href))

    # absolute self-links must not use www
    if "http://www.boyuepackaging.com" in html:
        errors.append("%s: contains http://www self link" % f)

print("pages checked:", len(files))
print("errors: %d" % len(errors))
for e in sorted(set(errors)):
    print("  ERR", e)
print("warnings: %d" % len(warns))
for w in sorted(set(warns)):
    print("  WARN", w)
print("\nRESULT:", "PASS" if not errors else "FAIL")
