---
name: seo-performance
description: Use when a change touches page titles, headings, the FAQ, page structure, new pages or sections, images/video, scripts or widgets; when the owner asks about Google, ranking, search, visitors, speed, "how is my website doing", ads, Facebook/WhatsApp sharing, getting more enquiries or students, or a custom domain. Covers on-page SEO, structured data, Core Web Vitals, and honest, low-cost ways to reach more people.
---

# SEO, speed and reach

Goal: when a working Malaysian searches for an MBA they can do without a degree, while working, online, paid monthly or with EPF, **this page shows up, loads fast on a phone, and makes the WhatsApp step obvious.** No tricks: Google rewards pages that answer the searcher's question clearly and load fast.

## What's already in place (don't break it)
- Two indexable pages from one source: `/` (BM, default) and `/en/` (EN), built by `tools/build.py`. Each gets a **self-canonical**, **hreflang** ms/en/x-default, `og:url`/`og:locale`, and is listed in the generated **`/sitemap.xml`**. `/robots.txt` points to it. The domain is set once in `tools/build.py` (`SITE_URL`).
- Structured data in `<head>` of `site/index.html`: `EducationalOrganization` + `Course` (provider Universiti Geomatika Malaysia, MQF Level 7, online, RM16,000 MYR). **FAQPage is generated automatically from the `<details>` FAQ**, so just edit the FAQ.
- Self-hosted font (`/fonts/`, preloaded), no third-party scripts, video loads only when tapped, images lazy-loaded with fixed sizes. Lighthouse: Accessibility/Best Practices/SEO 100.
- Enquiry source tracking without trackers: links with `?src=…` (or `utm_source`) are saved with each enquiry in Netlify Forms (field `source`).
- `python3 tools/check.py` enforces most of the rules below automatically.

For a full SEO audit, also read `.claude/vendor/marketingskills/seo-audit/SKILL.md` (and only the reference you need: `title-tags.md`, `international-seo.md` for hreflang, `on-page-and-content.md`, `technical-seo.md`). Report findings in plain words.

## Per-change gate (check whenever you touch these)
**Titles & descriptions** (`<title lang>` / `<meta lang name="description">`, one per language)
- Title 30–65 characters, the main search phrase near the front, brand last: `MBA Online 12 Bulan, Diiktiraf MQA | Modular MBA`.
- Description 70–160 characters: what it is + who it's for + one concrete fact. Honest, and written for humans (it's the snippet people read in Google).
- BM and EN versions say the same thing, each in natural wording for that language.

**Headings:** exactly one `<h1>` (the hero promise). Sections use `<h2>`, sub-items `<h3>`. Don't pick a heading level for its size; use CSS for that. Section headings should contain words people search for where it's natural ("Yuran", "Syarat kemasukan", "Soalan lazim").

**FAQ:** the best place to answer real search questions ("Boleh guna KWSP untuk MBA?", "Boleh buat master tanpa ijazah?"). One question per `<details>`, answer in 1–3 plain sentences, with the conditions. The FAQ structured data updates itself.

**Keywords** (see `keywords.md`): use the searcher's words naturally, once or twice, in headings, the first sentence of a section, the FAQ and alt text. **Never stuff** keywords, add hidden text, or copy text from other sites.

**Images:** photos ≤150 KB (portraits 640×800), never >300 KB; documents/screenshots as WebP (`cwebp -q 80`). Always `width`/`height`, `loading="lazy"` (except anything at the very top of the page), root-absolute paths `/…`. `alt` text: describe what matters ("Peter Boon at convocation holding his Best Student Award"). Leave `alt=""` only when the name/caption is right next to the image, as in the graduate cards.

**Speed budget** (most visitors are on mobile data):
- No new third-party scripts, fonts, widgets, embeds (YouTube/Instagram/Facebook/chat bubbles), sliders or popups without an approved "Big change" plan. Each one costs ~0.3–1 s on mobile and may need a PDPA cookie notice. Prefer a plain link instead.
- Video: keep `preload="none"` + poster; vertical MP4 ≤10 MB. For a YouTube video, use a poster image that links to YouTube, not an embed.
- Keep CSS/JS inline and small. First-load weight budget is 500 KB (checker warns).
- Nothing should shift the layout while loading: fixed media sizes, no injected banners above content.

**Structured data must match the visible page.** Price, provider, duration and FAQ in the JSON-LD must be what visitors can see. The checker errors if the Course price isn't shown on the page. Don't add review stars, ratings, or `Review` markup; Google treats self-made reviews as spam.

**New page** (e.g. an "APEL T7 guide" article): create `site/<short-slug>/index.html` by copying the home page's `<head>` pattern (both `<title lang>`, both descriptions, OG tags), one `<h1>`, the same header/footer, both languages. The build creates `/<slug>/` + `/en/<slug>/`, adds both to the sitemap, and wires the language switch. Link to it from the home page (FAQ or a relevant section) with descriptive link text. One page = one search topic; don't create near-duplicate pages.

## "How is my website doing?"
Claude can't log into Google or Netlify, so ask him for:
1. **Google Search Console** → *Performance* → last 3 months: a screenshot of the chart **and** the *Queries* table (or "Export").
2. **Netlify** → *Forms* → `mba-enquiry`: how many enquiries this month, and the `source` column if he's using tracked links.

Then explain in plain words: how many times the site appeared in Google (impressions), how many people clicked, the top searches, and where enquiries came from. Suggest **1–3 concrete next actions**, e.g. "people search 'MBA KWSP' but we only mention EPF once; shall I add an FAQ about using KWSP?", "the English page gets no clicks; let's improve its title". Never invent numbers. If he can't get the data, say what to look for and stop there.

## Reach playbook (honest, low-cost)
- **Tracked links for posts and ads:** give him links like `https://mbaservices.netlify.app/?src=facebook-jan` (BM) or `…/en/?src=linkedin` (EN). Use short lowercase names, one per channel/campaign. Each enquiry then shows where it came from in Netlify Forms. No tracking pixels needed.
- **Share preview:** WhatsApp/Facebook use the `og:` tags and `/preview.jpg` (1200×630). After changing them, test with the Facebook Sharing Debugger (https://developers.facebook.com/tools/debug/) and press "Scrape again". WhatsApp caches previews for a while.
- **Google Business Profile:** only if there's a real address where students can visit or meet (e.g. the learning centre). It must match reality. A profile for a "service area" business without a storefront is allowed if he serves customers in person.
- **Content that earns visits:** a few genuinely helpful pages beat many thin ones. Good candidates, each answering one real question with specifics: "APEL T7: syarat, proses dan tempoh", "Guna KWSP untuk sambung MBA", "MBA tanpa ijazah: laluan yang sah". Propose these as "Big change" plans; build them with `writing-style`.
- **Backlinks, the honest way:** graduates' LinkedIn profiles, alumni posts, and the university's partner listings linking to the site. Never buy links or use link farms or PBNs.
- **Ads:** if he runs Facebook/Google ads, use tracked links first. Adding the Meta Pixel or Google Ads tag is a "Big change": it slows the page and needs a PDPA consent notice. Discuss it before building.

## Custom domain (when he gets one)
1. Fadzil/he adds the domain in Netlify → *Domain management* (Netlify handles HTTPS). Keep `mbaservices.netlify.app` working; Netlify redirects it to the primary domain.
2. Change `SITE_URL` in `tools/build.py` → preview → deploy.
3. In Search Console, add the new domain property, submit `https://<domain>/sitemap.xml`, and use *Change of address* from the old property.
4. Update tracked links and any printed materials or bios.

## Measuring speed yourself
- PageSpeed Insights: `https://pagespeed.web.dev/analysis?url=https://mbaservices.netlify.app/` (send him this link if he asks, or fetch the API if your network allows: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=…&strategy=mobile`).
- Targets (mobile): LCP < 2.5 s, CLS < 0.1, INP < 200 ms; Lighthouse SEO/Accessibility/Best Practices 100.
