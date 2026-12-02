# Silver Larch Law Group — sample law firm website

A modern, SEO-focused website for a **fictional** law firm in Coeur d'Alene, Idaho. The firm, attorneys, address, phone number (555), reviews and figures are all made up for demonstration.

It's a plain static site: HTML, CSS and vanilla JavaScript. It needs no framework or build tooling to run, so you can open `index.html` directly or host it on GitHub Pages, Netlify, Vercel or any web server.

## Pages

| Page | What's on it |
| --- | --- |
| `index.html` | Hero with a live Lake Coeur d'Alene scene, practice areas, "find your path" quiz, stats, process, testimonials, FAQ |
| `practice-areas.html` | Six practice areas with Idaho-specific notes and a sticky sub-nav that tracks your scroll position |
| `attorneys.html` | Four attorney profiles with expandable credentials |
| `insights.html` | Idaho deadline estimator, plus filterable articles |
| `insights/*.html` | Three articles: injury deadlines, dock permits, will vs. trust |
| `contact.html` | Three-step consultation form, live office hours, map |
| `404.html` | Custom not-found page |

## Interactive features

- **Time-of-day hero.** The sky, sun, moon and stars follow the current time in Coeur d'Alene (Pacific Time), with layered parallax mountains, drifting mist and shimmering water.
- **Live office status.** The site shows "open now" or "closed" from the office hours.
- **Case path finder.** Two taps recommend a practice area, then pass that choice into the contact form.
- **Idaho deadline estimator.** Calculates general statute-of-limitations dates for common claims, with a countdown bar. It runs entirely in the browser.
- **Multi-step contact form.** Includes validation, phone formatting, a saved draft (on the visitor's device), a spam honeypot and a success state.
- **Smaller touches:** scroll reveal animations, animated counters, a testimonial carousel, a single-open FAQ, a reading progress bar on articles, a town ticker and a floating call button on mobile.
- Respects `prefers-reduced-motion`, is keyboard accessible, and has a skip link.

## SEO

- A unique `<title>`, meta description and canonical URL on every page, plus Open Graph and Twitter tags.
- Local SEO: geo meta tags, plus `LegalService`/`LocalBusiness` schema with address, coordinates, hours and areas served.
- JSON-LD structured data: `FAQPage`, `BreadcrumbList`, `Service`, `Person` (attorneys), `Article` and `WebApplication`.
- `sitemap.xml`, `robots.txt` and a web manifest.
- Semantic HTML, one `<h1>` per page, and descriptive internal links.
- Fast loading: no frameworks, inline SVG art (no image downloads), deferred JavaScript and preconnected fonts.

## Editing

The page content lives in `_src/`. The shared `<head>`, header and footer live in `_build.py`. After editing either, rebuild:

```bash
python3 _build.py
```

This rewrites the `.html` files at the project root. Styles are in `assets/css/styles.css` and scripts in `assets/js/main.js`; edit those directly.

## Before going live

1. Replace `https://www.silverlarchlaw.example` with the real domain. It appears in `_build.py`, the JSON-LD blocks in `_src/`, `sitemap.xml` and `robots.txt`.
2. Connect the contact form: add `data-endpoint="https://formspree.io/f/…"` (or your own endpoint) to the `<form data-wizard>` tag in `_src/contact.html`. Until then, the form runs in demo mode.
3. Replace the firm name, attorneys, address, phone, testimonials and figures with real, verified information. Have a licensed Idaho attorney review all legal content, and check it against the Idaho Rules of Professional Conduct on advertising.
4. Optionally add real photography and a PNG Open Graph image, which some social networks prefer over SVG.
