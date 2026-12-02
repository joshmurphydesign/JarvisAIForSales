# The Moss Boss — concept redesign

A from-scratch redesign of [spokanepowerwashing.com](https://spokanepowerwashing.com) (The Moss Boss LLC, Spokane Valley, WA), made by Shamrock Media as a sales mockup. It is **not** the business's live site: every page carries a "concept redesign" banner and is set to `noindex`.

Content comes from the current public site: the logo, photos, services, phone, email, hours, service area, reviews, and the site's own wording for its promises, About blurb and "Customized solutions / Honest recommendations / Quality you can see" section. The rest of the copy is new, and so is the design. Photos are resized and compressed in `assets/photos/`; the four half-cleaned roof and trim shots are split out of a collage on the current home page.

## Pages

`index.html` · `moss-removal.html` · `house-washing.html` · `pressure-washing.html` · `gallery.html` · `reviews.html` · `about.html` · `quote.html`

## Highlights

- Their own **before/after proof photos** in the hero, on the service pages and in a filterable gallery
- **60-second roof check:** tick the signs of moss to get an urgency rating
- **Quote builder:** service picker, property details, photo upload with previews and a live summary
- Live **"open now"** status from business hours (Pacific time)
- Reviews carousel, FAQ, service-area list and a sticky call/quote bar on phones
- SEO: unique titles and descriptions, LocalBusiness, Service, FAQ and Breadcrumb structured data

## Editing

Page content is in `_pages/`. The shared header, footer, illustrations and structured data are in `_build.py`. Run `python3 _build.py` to regenerate the pages. Styles are in `assets/site.css`, scripts in `assets/site.js`.

See **WIX-BUILD-PLAN.md** for the audit of the current site and how each piece would be built in Wix.
