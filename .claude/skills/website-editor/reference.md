# Page map: `site/index.html`

Line numbers change after every edit, so **search for the text** instead of trusting line numbers.

## How the file is laid out
1. `<head>`: title, meta description, social preview (`og:*`), favicon, font, then **all CSS** in one `<style>` block. Colours are variables at the top (`--wine`, `--gold`, `--deep`, …).
2. `<body>`, in page order:

| Section (id) | What it is | Notes |
|---|---|---|
| `header` | Brand, menu links, EN/BM switch | Menu links point to the section ids below |
| `.hero` | Headline, fee line, main button, "next intake", 12-month planner | Planner is filled in by JS |
| `.award` | MQA accreditation line + link to the MQA register | |
| `#why` | 1-minute video + "5 reasons" list | Video `5-sebab-mba.mp4`, cover `5-sebab-cover.jpg` |
| `#graduan` | Scrolling strip of graduate cards + 2 pop-up dialogs (Peter's award, Prakash's MQA letter) | Photos in `graduan/` |
| `#fees` | Big price + EPF / payment plan / intake facts | |
| `#subjects` | 12 subjects, one per calendar month + Final Year Paper Project | Subject names are English only (official names) |
| `#routes` | 3 entry routes (degree / APEL / SPM) | "This is me" buttons pre-select the form |
| `.how` | 3 steps to start | |
| `#team` | Dr. Faizal & Dr. Syed + `team.jpg` | |
| `#lecturer` | Dr. Syed Helmy profile + `dr-syed-helmy.jpg` | |
| `#faq` | Questions as `<details>` | |
| `#ask` | Enquiry form → opens WhatsApp + saves a copy in Netlify Forms | **Don't break the form** (see below) |
| `footer`, `#bar` | Footer, sticky mobile button | |

3. `<script>` at the end: WhatsApp number, fee, intake-date logic, language switch, form → WhatsApp message (with its own EN/BM wording in `const text`).

## Repeated facts: change ALL places
Search for each of these and update every hit.

**Module fee (now RM1,250)**
- `meta name="description"` and `og:description`
- hero lead (EN + MS)
- `#fees` big `.price` and the lead under it
- FAQ "How much does it cost in total?" (EN + MS)
- JS: `FEE = 1250` (planner "fees so far")
- Recalculate the **totals** too: 12 × fee + registration fee. The totals appear in `#fees` lead and the FAQ (EN + MS). Now RM15,000 for modules + RM1,000 registration = RM16,000.

**Registration fee (now RM1,000)**: `#fees` lead, FAQ cost answer → and the totals.

**Phone / WhatsApp (now +60 10-890 0437)**
- JS `const WHATSAPP = '60108900437'` (no plus, no spaces)
- `#ask` `tel:+60108900437` link and its visible text
- footer `https://wa.me/60108900437` link and its visible text

**Intake day (second Saturday of the month)**
- hero "Next intake" fallback text (EN + MS)
- `#fees` "A new intake every month" (EN + MS)
- `.how` step 3 (EN + MS)
- JS `nextIntake()` computes the date. Only change its logic if the rule itself changes.

**Programme length (12 months)**: `<title>`, `meta description`, `og:title`, hero h1, planner heading, JS `document.title` (both languages).

**Domain**: `og:image` uses `https://mbaservices.netlify.app/preview.jpg`. Update it if a custom domain is added.

## Language pairs
- Every visible text is `<span lang="en">…</span><span lang="ms">…</span>`, **EN first, MS right after**, nothing in between. CSS hides the inactive one.
- Elements that are deliberately in one language only carry `data-one-lang` (e.g. "The video is in Malay"). The checker ignores those.
- Names, degrees, subject names and the "Final Year Paper Project" label aren't translated.
- JS strings have their own pairs: `document.title` in `setLang()`, the form message in `const text = { en: …, ms: … }`, the name validation message.
- BM style: natural Malaysian BM, the way people actually write (e.g. "intake", "assignment" are fine as used on the page). Don't make it stiff or formal.

## Copy-paste patterns

**Add a graduate card** (inside `<ul class="strip">`, in the order he wants):
```html
<li><img src="graduan/firstname.jpg" width="640" height="800" loading="lazy" alt=""><b>Full Name</b><blockquote><span lang="en">&ldquo;English quote.&rdquo;</span><span lang="ms">&ldquo;Petikan BM.&rdquo;</span></blockquote></li>
```
Optional extras (see Peter's card): `<em>` award line, `<p>` extra note, and a `<button class="proof" data-pop="popX">` that opens a `<dialog class="pop" id="popX">`. Copy Peter's dialog and use a unique id.
Photo: portrait, 640×800 (4:5), under ~100 KB if possible. `alt=""` is intentional because the name is right below the photo.

**Add a FAQ item** (inside `#faq .wrap`, after the last `<details>`):
```html
<details><summary><span lang="en">Question?</span><span lang="ms">Soalan?</span></summary><p><span lang="en">Answer.</span><span lang="ms">Jawapan.</span></p></details>
```

**Add a menu link**: `header nav`. Copy an `<a href="#id">` with both spans. The target section needs that `id`.

## The enquiry form: don't break it
Netlify Forms finds the form by reading the HTML when the site is deployed. Keep all of these:
- `<form … name="mba-enquiry" method="POST" data-netlify="true" netlify-honeypot="website">`
- `<input type="hidden" name="form-name" value="mba-enquiry">`
- the hidden honeypot field `name="website"`
- the hidden `name="language"` input (filled in by JS)

If you add a field, give it a `name`. Netlify only records fields that were in the HTML at deploy time. Enquiries are visible in Netlify → *Forms* → `mba-enquiry`.

## Images and video
- New or changed images: keep the file size small, and always set `width`/`height` to the real pixel size (check with `sips -g pixelWidth -g pixelHeight f.jpg` or Pillow).
- Cache-busting: `team.jpg?v=2`, `5-sebab-mba.mp4?v=2`, `5-sebab-cover.jpg?v=2`. If you replace one of these keeping the name, go to `?v=3`. For other files replaced in place, add `?v=2`.
- The video loads only when tapped (`preload="none"`). Keep it that way. A new video should be vertical 720×1280 MP4, under ~10 MB.
