#!/usr/bin/env python3
"""Build the Moss Boss concept redesign: shared head/header/footer, illustrations, pages.

Run:  python3 _build.py     (writes the .html pages next to this file)
Page bodies live in _pages/*.html; each starts with a <!--meta {...}--> JSON line.
"""
import json, pathlib, random, re

ROOT = pathlib.Path(__file__).parent
SITE = "https://spokanepowerwashing.com"
PHONE, TEL, EMAIL = "(509) 262-5172", "+15092625172", "themossboss1@gmail.com"

NAV = [("moss", "moss-removal.html", "Moss Removal"), ("house", "house-washing.html", "House Washing"),
       ("pressure", "pressure-washing.html", "Pressure Washing"), ("gallery", "gallery.html", "Gallery"),
       ("reviews", "reviews.html", "Reviews"), ("about", "about.html", "About")]

LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#172019"/>'
        '<path d="M7 22 20 10l13 12" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>'
        '<path d="M11 21v10h18V21" fill="none" stroke="#fff" stroke-width="2.2"/>'
        '<circle cx="15" cy="16" r="3" fill="#57e04a"/><circle cx="19" cy="13.5" r="2.4" fill="#57e04a"/><circle cx="12" cy="19" r="2" fill="#57e04a"/>'
        '<path d="M24 26c3-1 5-4 6-8" stroke="#57e04a" stroke-width="2" fill="none" stroke-linecap="round" stroke-dasharray="2 3"/></svg>')

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

# ---------------------------------------------------------------- illustrations
def _sky(uid):
    return (f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fc3dc"/>'
            f'<stop offset="1" stop-color="#d9ecf2"/></linearGradient></defs><rect width="500" height="400" fill="url(#sky{uid})"/>'
            '<path d="M0 300 90 240l70 30 90-60 80 50 70-30 100 60v110H0z" fill="#7fa8b5" opacity=".5"/>')

def roof(clean, uid):
    rnd = random.Random(uid)
    shingles = "".join(f'<line x1="{60 + (y - 120) * 0.55:.0f}" y1="{y}" x2="{440 - (y - 120) * 0.55:.0f}" y2="{y}" stroke="{"#3d3f45" if clean else "#4d4a3f"}" stroke-width="2"/>'
                       for y in range(135, 255, 14))
    roof_fill = "#5b5f69" if clean else "#6b6a58"
    moss = ""
    if not clean:
        blobs = []
        for _ in range(70):
            y = rnd.uniform(130, 250)
            half = 190 - (y - 120) * 0.55 + 60
            x = rnd.uniform(250 - half + 70, 250 + half - 70)
            r = rnd.uniform(4, 13)
            col = rnd.choice(["#5f8f2e", "#79a83a", "#4c7a25", "#93b84a"])
            blobs.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" opacity=".9"/>')
        streaks = "".join(f'<rect x="{x}" y="132" width="6" height="{rnd.randint(60,120)}" fill="#2f2e26" opacity=".25"/>' for x in range(120, 390, 38))
        moss = streaks + "".join(blobs) + '<path d="M60 262h380" stroke="#5f8f2e" stroke-width="10" stroke-dasharray="6 9" stroke-linecap="round"/>'
    sparkle = ('<g fill="#fff"><path d="M380 150l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/><path d="M150 190l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" opacity=".8"/></g>' if clean else "")
    return (f'<svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{_sky(uid)}'
            '<rect x="85" y="255" width="330" height="145" fill="#e9e4da"/><rect x="85" y="255" width="330" height="8" fill="#cfc8b8"/>'
            '<rect x="140" y="295" width="60" height="50" fill="#9cc3d6" stroke="#fff" stroke-width="5"/><rect x="300" y="295" width="60" height="50" fill="#9cc3d6" stroke="#fff" stroke-width="5"/>'
            '<rect x="225" y="310" width="50" height="90" fill="#6d4a33"/>'
            f'<path d="M50 262 250 110l200 152z" fill="{roof_fill}"/>{shingles}{moss}{sparkle}'
            '<rect x="44" y="258" width="412" height="9" rx="3" fill="#e3e0d8"/>'
            '<path d="M0 400v-22c60-8 110-6 160 0s120 10 190 2 110-4 150 4v16z" fill="#5d8a3f"/></svg>')

def siding(clean, uid):
    rnd = random.Random(uid)
    lines = "".join(f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="{"#d3d7d9" if clean else "#b9bba9"}" stroke-width="2"/>' for y in range(20, 400, 22))
    base = "#eef1f2" if clean else "#d9d8c4"
    grime = "" if clean else (
        '<defs><linearGradient id="g' + str(uid) + '" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#6f7f3c" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#4f5f2a" stop-opacity=".75"/></linearGradient></defs><rect width="500" height="400" fill="url(#g' + str(uid) + ')"/>'
        + "".join(f'<rect x="{rnd.randint(0, 480)}" y="0" width="{rnd.randint(4, 10)}" height="{rnd.randint(90, 260)}" fill="#55602f" opacity=".18"/>' for _ in range(14)))
    return (f'<svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="500" height="400" fill="{base}"/>{lines}{grime}'
            '<rect x="170" y="90" width="160" height="150" fill="#9cc3d6" stroke="#fff" stroke-width="10"/><line x1="250" y1="90" x2="250" y2="240" stroke="#fff" stroke-width="6"/>'
            '<rect x="160" y="238" width="180" height="12" fill="#fff"/></svg>')

def concrete(clean, uid):
    rnd = random.Random(uid)
    slab = "#d6d3cc" if clean else "#8d8a80"
    stains = "" if clean else "".join(
        f'<ellipse cx="{rnd.randint(60, 440)}" cy="{rnd.randint(170, 380)}" rx="{rnd.randint(18, 60)}" ry="{rnd.randint(8, 24)}" fill="#3f3d37" opacity="{rnd.uniform(.25, .55):.2f}"/>' for _ in range(12)) + \
        "".join(f'<path d="M{x} 400 {x + rnd.randint(-30, 30)} 150" stroke="#4c7a25" stroke-width="3" opacity=".6"/>' for x in (125, 250, 375))
    return (f'<svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="500" height="150" fill="#5d8a3f"/>'
            '<rect x="60" y="20" width="380" height="110" fill="#e9e4da"/><rect x="170" y="45" width="160" height="85" fill="#b9b6ae"/>'
            f'<path d="M100 150h300l100 250H0z" fill="{slab}"/><path d="M250 150v250M75 210h350M45 285h410" stroke="#7c786f" stroke-width="3"/>{stains}</svg>')

def deck(clean, uid):
    rnd = random.Random(uid)
    wood = "#b9824f" if clean else "#7e7a6a"
    gaps = "".join(f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="{"#7d5230" if clean else "#4f4d42"}" stroke-width="3"/>' for y in range(140, 400, 26))
    grime = "" if clean else "".join(f'<ellipse cx="{rnd.randint(0, 500)}" cy="{rnd.randint(150, 390)}" rx="{rnd.randint(20, 70)}" ry="{rnd.randint(6, 14)}" fill="#4d6a2a" opacity=".35"/>' for _ in range(16))
    return (f'<svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{_sky(uid)}<rect y="130" width="500" height="270" fill="{wood}"/>{gaps}{grime}'
            f'<g fill="{"#a06d40" if clean else "#6d6a5c"}"><rect x="0" y="60" width="500" height="12"/>' +
            "".join(f'<rect x="{x}" y="60" width="9" height="75"/>' for x in range(10, 500, 34)) + '</g></svg>')

ART = {"roof": roof, "siding": siding, "concrete": concrete, "deck": deck}

def ba(kind, uid, value=50, left="Before", right="After"):
    return (f'<div class="ba" style="--split:{value}%">{ART[kind](False, uid)}'
            f'<div class="clean" style="position:absolute;inset:0">{ART[kind](True, uid)}</div>'
            f'<span class="bar"></span><span class="knob" aria-hidden="true">⇆</span>'
            f'<span class="lbl l">{left}</span><span class="lbl r">{right}</span>'
            f'<input type="range" min="0" max="100" value="{value}" aria-label="Drag to compare {kind} before and after cleaning"></div>')

# ---------------------------------------------------------------- shell
def head(m):
    path = "" if m["path"] == "index.html" else m["path"].replace(".html", "")
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{m["title"]}</title>
<meta name="description" content="{m["desc"]}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{SITE}/{path}">
<meta name="theme-color" content="#0e130f">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Moss Boss LLC">
<meta property="og:title" content="{m["title"]}">
<meta property="og:description" content="{m["desc"]}">
<meta name="geo.region" content="US-WA">
<meta name="geo.placename" content="Spokane Valley">
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('"', "'").replace("#", "%23").replace(' aria-hidden=\'true\'', " xmlns='http://www.w3.org/2000/svg'")}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/site.css">
<script src="assets/site.js" defer></script>
</head>'''

def header(m):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if m.get("active") == k else ""}>{t}</a></li>' for k, h, t in NAV)
    return f'''<body>
<div class="concept">Concept redesign by Shamrock Media for The Moss Boss LLC. This is not the live website.</div>
<header class="hdr">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="assets/photos/logo-original.png" alt="The Moss Boss LLC, home" width="106" height="52"></a>
    <nav class="nav" id="nav" aria-label="Main">
      <ul class="menu">{items}</ul>
      <a class="btn btn-lime mobile-only" href="quote.html">Get a free quote</a>
      <a class="btn btn-line mobile-only" style="color:#fff" href="tel:{TEL}">{ICON_PHONE} {PHONE}</a>
    </nav>
    <a class="hdr-phone" href="tel:{TEL}">{PHONE}</a>
    <a class="btn btn-lime" href="quote.html">Free quote</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
  </div>
</header>'''

FOOTER = f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-grid">
      <div>
        <a class="brand" href="index.html"><img src="assets/photos/logo-original.png" alt="The Moss Boss LLC" width="122" height="60"></a>
        <p>Roof moss removal, house washing and pressure washing for homes and businesses across Spokane County and Kootenai County.</p>
      </div>
      <div><h4>Services</h4><ul><li><a href="moss-removal.html">Roof moss removal</a></li><li><a href="house-washing.html">House washing</a></li><li><a href="pressure-washing.html">Pressure washing</a></li><li><a href="quote.html">Free quote</a></li></ul></div>
      <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="gallery.html">Before &amp; after</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="quote.html#contact">Contact</a></li></ul></div>
      <div><h4>Get in touch</h4><ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mon–Sat, 8 a.m.–5 p.m.</li><li>Closed Sunday</li></ul></div>
    </div>
    <div class="ftr-bottom"><span>© <span data-year>2026</span> The Moss Boss LLC · Spokane Valley, WA 99212</span><span>Concept redesign · photos and logo from the current Moss Boss website</span></div>
  </div>
</footer>
<div class="mbar"><a class="btn btn-line" style="color:#fff" href="tel:{TEL}">{ICON_PHONE} Call</a><a class="btn btn-lime" href="quote.html">Free quote</a></div>
</body>
</html>
'''

BUSINESS = {
    "@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "The Moss Boss LLC", "url": f"{SITE}/",
    "telephone": "+1-509-262-5172", "email": EMAIL,
    "address": {"@type": "PostalAddress", "addressLocality": "Spokane Valley", "addressRegion": "WA", "postalCode": "99212", "addressCountry": "US"},
    "areaServed": ["Spokane Valley, WA", "Spokane, WA", "Spokane County, WA", "Newman Lake, WA", "Kootenai County, ID"],
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "08:00", "closes": "17:00"}],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ("Roof moss removal", "House washing", "Pressure washing")],
}

def ld(*items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(items)}, indent=1) + "</script>\n"

def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"}]}

def faq_ld(pairs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pairs]}

def faq_html(pairs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pairs) + "</div>"

# ---------------------------------------------------------------- build
def main():
    for src in sorted((ROOT / "_pages").glob("*.html")):
        text = src.read_text()
        mm = re.match(r"<!--meta\s*(\{.*?\})\s*-->\n", text, re.S)
        m = json.loads(mm.group(1)); m["path"] = src.name
        body = text[mm.end():]
        env = {"PHONE": PHONE, "TEL": TEL, "EMAIL": EMAIL, "SITE": SITE}
        body = re.sub(r"\{\{(PHONE|TEL|EMAIL|SITE)\}\}", lambda x: env[x.group(1)], body)
        body = re.sub(r"\{\{BA:(\w+):(\d+)(?::(\d+))?\}\}", lambda x: ba(x.group(1), int(x.group(2)), int(x.group(3) or 50)), body)
        body = re.sub(r"\{\{IMG:([\w-]+):([^}]*)\}\}", lambda x: f'<img src="assets/photos/{x.group(1)}.webp" alt="{x.group(2)}" loading="lazy" decoding="async">', body)
        body = re.sub(r"\{\{ART:(\w+):(clean|dirty):(\d+)\}\}", lambda x: ART[x.group(1)](x.group(2) == "clean", int(x.group(3))), body)
        # optional structured data hooks
        extra = [BUSINESS]
        if m.get("crumb"): extra.append(crumbs(m["crumb"], src.name))
        if m.get("service"): extra.append({"@type": "Service", "name": m["service"], "serviceType": m["service"], "provider": {"@id": f"{SITE}/#business"}, "areaServed": "Spokane County, WA"})
        faqs = FAQS.get(src.stem)
        if faqs:
            body = body.replace("{{FAQ}}", faq_html(faqs)); extra.append(faq_ld(faqs))
        (ROOT / src.name).write_text(head(m) + "\n" + header(m) + "\n<main id=\"main\">\n" + body + "</main>\n" + ld(*extra) + FOOTER)
        print("built", src.name)

FAQS = {
    "index": [
        ("What areas do you serve?", "We're based in Spokane Valley and work throughout Spokane, Spokane County, Newman Lake and the surrounding areas, including Kootenai County in North Idaho."),
        ("How often should moss be removed from my roof?", "We recommend treating roofs on a seasonal basis. Regular treatment keeps moss from taking hold, which is far cheaper than repairing shingles it has damaged."),
        ("Is your cleaning safe for my plants and yard?", "Yes. We use eco-friendly methods, cover flower beds before we start, and clean up debris from walkways, driveways and lawns before we leave."),
        ("Do you work on businesses as well as homes?", "Yes. We clean residential and commercial properties, including storefront sidewalks, building exteriors and parking areas."),
        ("What if I'm not happy with the result?", "Every job comes with our satisfaction guarantee. If something isn't right, tell us and we'll make it right."),
    ],
    "moss-removal": [
        ("Why is moss bad for my roof?", "Moss holds moisture against the roof, which breaks down shingles over time and can shorten the life of almost any roofing material. Left alone, it spreads and can clog gutters."),
        ("Can I just scrape it off myself?", "Aggressive scraping or high pressure can tear shingles and strip their granules. We match the method to your roof so the moss comes off without damaging it."),
        ("How long does treatment last?", "It depends on shade, trees and roof type. Shaded north-facing roofs regrow fastest, which is why we recommend seasonal treatment."),
    ],
    "house-washing": [
        ("Will washing damage my siding?", "No. We adjust pressure and cleaning solutions to the surface, whether vinyl, wood, stucco or brick, so it gets clean without being damaged."),
        ("Do you clean windows and gutters too?", "We can include gutter clean-outs and exterior windows with a house wash. Mention it in your quote request."),
        ("How long does a house wash take?", "Most homes are done in a few hours. We'll give you a time estimate with your quote."),
    ],
    "pressure-washing": [
        ("What surfaces do you pressure wash?", "Driveways, sidewalks, patios, decks, fences, garage floors and commercial flatwork."),
        ("Can you get oil stains out of concrete?", "Many oil and rust stains lift with the right pre-treatment. Very old stains may lighten rather than disappear. We'll tell you what to expect before we start."),
        ("Is pressure washing safe for my wood deck?", "Yes, when it's done at the right pressure. Too much pressure can splinter wood, so we adjust for soft surfaces."),
    ],
}

if __name__ == "__main__":
    main()
