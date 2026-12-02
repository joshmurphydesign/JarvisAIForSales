#!/usr/bin/env python3
"""Expand page sources into full static HTML with a shared head/header/footer."""
import json, re, random, pathlib, sys

SRC = pathlib.Path(__file__).parent / "_src"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent
SITE = "https://www.silverlarchlaw.example"
PHONE = "(208) 555-0142"
TEL = "+12085550142"

LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="none" stroke="currentColor" stroke-opacity=".35"/><path d="M20 6 27 18h-4l6 9H11l6-9h-4z" fill="#d9a441"/><rect x="19" y="27" width="2" height="4" fill="#d9a441"/><path d="M8 33.5q3-2 6 0t6 0 6 0 6 0" stroke="currentColor" fill="none" stroke-width="1.6" stroke-linecap="round"/></svg>'''

PHONE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

NAV = [("practice", "practice-areas.html", "Practice Areas"),
       ("attorneys", "attorneys.html", "Attorneys"),
       ("insights", "insights.html", "Insights"),
       ("contact", "contact.html", "Contact")]


def trees(seed, x0, x1, base, hmin, hmax, step, color):
    rnd = random.Random(seed)
    out = []
    x = x0
    while x < x1:
        h = rnd.uniform(hmin, hmax)
        w = h * rnd.uniform(0.28, 0.36)
        tiers = 4
        pts = [f"{x:.0f},{base - h:.0f}"]
        right, left = [], []
        for t in range(1, tiers + 1):
            y = base - h + h * t / tiers * 0.92
            ww = w * (0.35 + 0.65 * t / tiers) / 2
            inner = ww * 0.45
            right += [f"{x + ww:.0f},{y:.0f}", f"{x + inner:.0f},{y - h*0.04:.0f}"]
            left = [f"{x - inner:.0f},{y - h*0.04:.0f}", f"{x - ww:.0f},{y:.0f}"] + left
        right = right[:-1] + [f"{x + 3:.0f},{base:.0f}"]
        left = [f"{x - 3:.0f},{base:.0f}"] + left[1:]
        out.append("M" + " L".join(pts + right + left) + "Z")
        x += step * rnd.uniform(0.6, 1.3)
    return f'<path fill="{color}" d="{" ".join(out)}"/>'


def hero_scene():
    rnd = random.Random(7)
    stars = "".join(f'<circle cx="{rnd.randint(0,1600)}" cy="{rnd.randint(0,420)}" r="{rnd.choice([0.8,1,1.2,1.6])}" fill="#fff"/>' for _ in range(90))
    shimmer = "".join(f'<line x1="{x}" y1="{y}" x2="{x + rnd.randint(40,160)}" y2="{y}" stroke="#cfe6ea" stroke-width="2" stroke-linecap="round"/>'
                      for x, y in ((rnd.randint(200, 1400), rnd.randint(700, 940)) for _ in range(26)))
    return f'''<div class="scene" aria-hidden="true">
<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop id="sky1" offset="0" stop-color="#0b2236"/><stop id="sky2" offset=".55" stop-color="#18405a"/><stop id="sky3" offset="1" stop-color="#5fa3bd"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d5a72"/><stop offset="1" stop-color="#06202a"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff6d8" stop-opacity=".9"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<rect width="1600" height="1000" fill="url(#sky)"/>
<g class="stars" style="opacity:0;transition:opacity 1s">{stars}</g>
<g class="layer" data-depth="0.45">
<circle cx="1180" cy="330" r="160" fill="url(#glow)" class="sun"/><circle cx="1180" cy="330" r="54" fill="#fde6b0" class="sun"/>
<g class="moon" style="opacity:0"><circle cx="1180" cy="300" r="120" fill="url(#glow)" opacity=".45"/><circle cx="1180" cy="300" r="38" fill="#f4efe0"/><circle cx="1168" cy="292" r="7" fill="#d8d2c0"/><circle cx="1192" cy="312" r="5" fill="#d8d2c0"/></g>
</g>
<g class="layer" data-depth="0.32"><path fill="#4d7d8f" opacity=".55" d="M0 560 120 470l90 50 120-120 120 100 110-70 140 90 120-140 140 110 120-70 140 90 130-100 130 70 120-50V700H0Z"/></g>
<g class="layer" data-depth="0.26"><ellipse class="mist" cx="600" cy="600" rx="700" ry="40" fill="#e8f1f2" opacity=".18" filter="url(#blur)"/></g>
<g class="layer" data-depth="0.2"><path fill="#1c4656" d="M0 630 150 530l110 60 140-100 120 110 130-70 140 80 140-100 130 90 140-60 130 70 130-80 140 60V720H0Z"/>
<ellipse class="mist two" cx="1100" cy="660" rx="650" ry="30" fill="#e8f1f2" opacity=".14" filter="url(#blur)"/></g>
<g class="layer" data-depth="0.1"><rect y="655" width="1600" height="345" fill="url(#lake)"/><g class="shimmer">{shimmer}</g>
{trees(3, 980, 1600, 668, 40, 80, 26, "#123540")}</g>
<g class="layer" data-depth="0">
{trees(11, -20, 520, 1010, 170, 330, 58, "#071a21")}
{trees(5, 1180, 1640, 1010, 150, 300, 62, "#071a21")}
<path fill="#071a21" d="M0 960Q400 930 800 975T1600 950V1000H0Z"/>
</g>
</svg></div>'''


def ridge(fill="#f7f4ee"):
    return f'<svg class="ridge" viewBox="0 0 1600 90" preserveAspectRatio="none" aria-hidden="true">{trees(21, -20, 1640, 92, 30, 70, 22, fill)}<rect y="86" width="1600" height="6" fill="{fill}"/></svg>'


def head(m):
    url = SITE + "/" + (m["path"] if m["path"] != "index.html" else "")
    robots = '<meta name="robots" content="noindex">' if m.get("noindex") else '<meta name="robots" content="index, follow, max-image-preview:large">'
    return f'''<!doctype html>
<html lang="en-US" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{m["title"]}</title>
<meta name="description" content="{m["desc"]}">
{robots}
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#08212b">
<meta name="geo.region" content="US-ID">
<meta name="geo.placename" content="Coeur d'Alene">
<meta name="geo.position" content="47.6777;-116.7805">
<meta name="ICBM" content="47.6777, -116.7805">
<meta property="og:type" content="{m.get("ogtype", "website")}">
<meta property="og:site_name" content="Silver Larch Law Group">
<meta property="og:title" content="{m["title"]}">
<meta property="og:description" content="{m["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-image.svg">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{m["root"]}assets/img/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{m["root"]}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{m["root"]}assets/css/styles.css">
<script src="{m["root"]}assets/js/main.js" defer></script>
</head>'''


def header(m):
    r = m["root"]
    items = "".join(
        f'<li><a href="{r}{href}"{" aria-current=\"page\"" if m.get("active") == key else ""}>{label}</a></li>'
        for key, href, label in NAV)
    light = " light" if m.get("light") else ""
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header{light}" data-header>
  <div class="container nav-wrap">
    <a class="brand" href="{r}index.html" aria-label="Silver Larch Law Group, home">{LOGO}<span class="brand-name">Silver Larch<small>Law Group</small></span></a>
    <nav class="primary-nav" id="primary-nav" aria-label="Primary">
      <ul>{items}</ul>
      <div class="drawer-extra"><a class="btn btn-accent" href="tel:{TEL}">{PHONE_ICON} Call {PHONE}</a><a class="btn btn-ghost" href="{r}contact.html">Free case review</a></div>
    </nav>
    <a class="nav-phone" href="tel:{TEL}">{PHONE}</a>
    <a class="btn btn-sm btn-accent nav-cta" href="{r}contact.html">Free Consultation</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>'''


def footer(m):
    r = m["root"]
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="{r}index.html">{LOGO}<span class="brand-name">Silver Larch<small>Law Group</small></span></a>
        <p>Practical, plain-spoken legal counsel for North Idaho: from the Silver Valley to the shores of Lake Pend Oreille.</p>
        <p><a href="tel:{TEL}">{PHONE}</a><br><a href="{r}contact.html">Send us a message →</a></p>
      </div>
      <div><h4>Practice</h4><ul>
        <li><a href="{r}practice-areas.html#personal-injury">Personal Injury</a></li>
        <li><a href="{r}practice-areas.html#real-estate">Real Estate &amp; Waterfront</a></li>
        <li><a href="{r}practice-areas.html#estate-planning">Estate Planning</a></li>
        <li><a href="{r}practice-areas.html#family-law">Family Law</a></li>
        <li><a href="{r}practice-areas.html#business">Business &amp; Contracts</a></li>
        <li><a href="{r}practice-areas.html#criminal-defense">Criminal Defense</a></li></ul></div>
      <div><h4>Firm</h4><ul>
        <li><a href="{r}attorneys.html">Attorneys</a></li>
        <li><a href="{r}insights.html">Insights</a></li>
        <li><a href="{r}insights.html#deadline-estimator">Deadline estimator</a></li>
        <li><a href="{r}contact.html">Contact</a></li></ul></div>
      <div><h4>Visit</h4>
        <address style="font-style:normal">Silver Larch Law Group<br>412 E. Sherman Ave., Suite 200<br>Coeur d'Alene, ID 83814</address>
        <p style="margin-top:1rem">Mon–Fri 8:00–5:30<br>Sat 9:00–12:00 (by appointment)</p>
      </div>
    </div>
    <div class="footer-bottom">
      <p class="disclaimer"><strong>Sample website.</strong> Silver Larch Law Group, its attorneys, address, reviews and figures are fictional and shown for demonstration only. Content on this site is general information, not legal advice, and reading it does not create an attorney–client relationship.</p>
      <p>© <span data-year>2026</span> Silver Larch Law Group</p>
    </div>
  </div>
</footer>
<a class="fab" href="tel:{TEL}" aria-label="Call {PHONE}">{PHONE_ICON}</a>
</body>
</html>
'''


for src in sorted(SRC.rglob("*.html")):
    text = src.read_text()
    m_match = re.match(r"<!--meta\s*(\{.*?\})\s*-->\n", text, re.S)
    m = json.loads(m_match.group(1))
    body = text[m_match.end():]
    rel = src.relative_to(SRC)
    m["path"] = str(rel)
    m["root"] = "../" * (len(rel.parts) - 1)
    body = body.replace("{{HERO_SCENE}}", hero_scene()).replace("{{RIDGE}}", ridge()).replace("{{RIDGE2}}", ridge("#efe9df"))
    body = body.replace("{{PHONE}}", PHONE).replace("{{TEL}}", TEL).replace("{{ROOT}}", m["root"]).replace("{{SITE}}", SITE)
    html = head(m) + "\n" + header(m) + "\n" + body + footer(m)
    dest = OUT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html)
    print("built", rel)
