# The Moss Boss — Wix build plan

How this concept redesign maps onto a Wix site that the owner can edit themselves. The HTML in this folder is the design reference; the live build happens in the Wix Editor (Wix Studio for more layout control).

## 1. What's wrong with the current site (spokanepowerwashing.com)

Found when reviewing the live site on Dec 2, 2026:

| Problem | Why it matters | Fix in the new build |
| --- | --- | --- |
| "About" in the main menu goes to a **Not Found** page | Broken trust signal; Google sees a broken link | Real About page with the family/crew story |
| **No meta descriptions** on any page | Google writes its own snippet, often poorly | Unique title + description per page (Wix SEO panel) |
| Service pages are **one short paragraph each** | Too thin to rank for "roof moss removal Spokane" | Full service pages: what's included, FAQ, before/after, quote button |
| Stray code text (`div > div" uk-scrollspy=...`) visible on the home page | Looks broken to visitors | Clean build, no leftover code |
| Contact page title says "Siding Cleaning" | Mismatched title for Google | Correct titles |
| Contact form: name, message, image captcha only | No service, address or photos means slow back-and-forth | Quote form with service picker, property details and photo upload |
| Home page content appears twice in the code (separate copies) | Heavier page; screen readers may read things twice | Single, lean sections |
| Reviews are anonymous and buried | Social proof isn't working | Reviews section on home + reviews page + Google Reviews widget |
| No structured data | Missing rich results and local signals | LocalBusiness, Service, FAQ and Breadcrumb schema |

## 2. Site map (Wix pages)

| Page | URL slug | Wix pieces |
| --- | --- | --- |
| Home | `/` | Strips/sections, before/after slider, service cards, roof check, reviews, FAQ |
| Roof Moss Removal | `/moss-removal` | Service page layout + FAQ app + sticky quote box |
| House Washing | `/house-washing` | Same template |
| Pressure Washing | `/pressure-washing` | Same template + deck before/after |
| Gallery | `/gallery` | **Wix Pro Gallery** with categories (Roofs, Houses, Driveways, Decks) |
| Reviews | `/reviews` | Google Reviews widget (Wix App Market) + "leave a review" buttons |
| About | `/about` | Owner story, crew photo, values |
| Free Quote | `/quote` | **Wix Forms** multi-step form with file upload |

Keep the old URLs working with **301 redirects** (Wix SEO → URL Redirect Manager): `/moss_removal` → `/moss-removal`, `/house_washing` → `/house-washing`, `/pressure_washing` → `/pressure-washing`, `/contact` → `/quote`, `/testimonials` → `/reviews`.

## 3. Feature by feature

| In this concept | How it's done in Wix |
| --- | --- |
| Header with phone + "Free quote" button, mobile menu | Wix header (frozen), menu, button; mobile menu set in the mobile editor |
| Sticky "Call / Free quote" bar on phones | Mobile-only strip, pinned to the bottom (Wix "Quick Action Bar" or a pinned element) |
| Before/after sliders | "Before & After Slider" app from the Wix App Market (or Wix Studio custom element) using real job photos |
| Service cards | Repeater, or three containers linking to the service pages |
| 60-second roof check | Wix Studio custom element, or a simple Wix Form quiz that routes to the quote page |
| Reviews carousel | Slideshow/repeater now; Google Reviews widget to keep it automatic |
| FAQ | Wix FAQ app (adds FAQ structured data) |
| Quote form with photo upload | Wix Forms: checkboxes, dropdowns, file upload, phone and email fields |
| "Open now" status and hours | Business info in Wix settings + text; or Wix Studio custom element |
| Lead notifications | **Wix Automations**: on form submit, email the crew, text the owner, add the contact to Wix CRM |
| Follow-up | Automation: send a thank-you email; 3 days after the job, send a review request with the Google review link |
| Online booking (optional) | **Wix Bookings** for "free on-site estimate" appointment slots |
| AI assistant (optional) | Wix Chat on the site, or a custom AI quote assistant (Claude) embedded as a chat widget |

## 4. SEO setup in Wix

- Set each page's SEO title and meta description from this folder's pages (they're in each page's `<title>` and `<meta name="description">`).
- Wix SEO settings: connect **Google Search Console**, submit the sitemap, and verify the business on **Google Business Profile** with the same name, phone and service area.
- Add the LocalBusiness/Service structured data (Wix SEO → Structured Data Markup). The JSON-LD in each page here is ready to paste.
- Image alt text on every gallery photo, such as "Roof before and after moss removal in Spokane Valley".
- Over time, add a short blog post per month (Wix Blog) on seasonal topics: when to treat moss in Spokane, how to protect a deck before winter, and so on.

## 5. Photos and logo

- **Logo:** the only copy on the current site is a small 204×100 PNG (`assets/photos/logo-original.png`). Ask for the original artwork or a high-resolution version, and an SVG if possible.
- **The four half-cleaned roof and trim photos** (split from a collage on the current home page) look like real Moss Boss jobs. They're the most convincing images on the site; use them prominently.
- **Most other photos look like stock photography**, likely supplied and licensed through the current website provider. Confirm the license carries over before reusing them on Wix; otherwise replace them with Wix's free media library images or, better, the crew's own job photos.
- Upload originals to Wix Media; Wix serves optimized WebP automatically. Add alt text to every image.

## 6. What we need from the owner

1. Logo files (original artwork for the Moss Boss logo; the web copy is too small for print or large screens).
2. 15–30 real before/after job photos (phone photos are fine).
3. The family/crew story for the About page, plus a team photo.
4. Google Business Profile access, and the Google and Yelp review links.
5. Confirm services, add-ons (gutters, windows, decks) and service towns.
6. Who should get quote notifications, by text and by email.

## 7. Launch checklist

- [ ] Photo licenses confirmed, or stock photos replaced with the crew's own job photos
- [ ] High-resolution logo in place
- [ ] Forms connected to email/text and tested on a phone
- [ ] 301 redirects from old URLs
- [ ] Remove the "concept redesign" banner and turn indexing back on
- [ ] Google Analytics 4 + Search Console connected
- [ ] Mobile layout checked on iPhone and Android
