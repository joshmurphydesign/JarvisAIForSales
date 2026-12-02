# Shamrock Media — concept agency website

A one-page concept website for a **fictional** marketing agency that serves contractors, mining services, logging, trucking and other trade businesses in the Inland Northwest (North Idaho, Eastern Washington, Western Montana). The agency name, clients, figures, phone numbers and prices are samples.

It's a single self-contained file, `index.html`, with all styles and scripts inline and no build step. You can open it directly or host it anywhere: Netlify, Vercel, GitHub Pages or any web server.

## What's on the page

- **Hero:** a phone mockup where sample leads, job applicants and reviews arrive live.
- **Trades ticker** and **six services:** websites, Google Maps and local search, recruiting pages, AI quote assistant, ads and monthly reporting.
- **Before/after slider:** drag between a dated 2011-style contractor site and a modern one.
- **Missed-call calculator:** job value, missed calls per week and close rate add up to the yearly revenue lost.
- **AI assistant demo:** a scripted chat for a sample excavation company. It covers quote intake (with an emergency path) and job applicant screening, and ends with the lead "texted" to the owner. The real version would run on Claude through a small server function.
- **Four-step process,** three **pricing plans,** a **service-area map,** an **FAQ** and a **"shop talk" booking form.**

## SEO

- Title, meta description, canonical URL, Open Graph and geo meta tags.
- JSON-LD structured data: `ProfessionalService` (with areas served and plans) and `FAQPage`.
- `sitemap.xml` and `robots.txt`.

## Before going live

1. Replace the agency name, phone number and the placeholder domain `shamrockmedia.example`. The domain appears in `index.html`, `sitemap.xml` and `robots.txt`.
2. Connect the booking form to a form service or CRM. It currently runs in demo mode.
3. Replace sample prices, stats and client examples with real ones.
4. Build the real AI assistant: a serverless function that calls the Claude API, with the API key kept in the host's environment settings and never in the page.
