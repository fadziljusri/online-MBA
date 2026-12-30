# Page map: `site/index.html`

Line numbers change after every edit, so **search for the text** instead of trusting line numbers.

`site/index.html` is the **source**. `tools/build.py` makes two pages from it: `/` keeps only `lang="ms"` elements, `/en/` keeps only `lang="en"` elements. Anything without a `lang` attribute appears on both. Never edit `dist/`.

## How the file is laid out
1. `<head>`: `<title lang="ms">` + `<title lang="en">`, `<meta lang=… name="description">` ×2, icons, font preload, social preview (`og:*`, one per language where it's text), **structured data** (`<script type="application/ld+json">`: organisation + course), then **all CSS** in one `<style>` block. Colours are variables at the top (`--wine`, `--gold`, `--deep`, …).
2. `<body>`, in page order (ordered by the visitor's questions: what is it → is it real → why → can I get in → can I afford it → what will I study → how to start → who → doubts → act):

| Section (id) | What it is | Notes |
|---|---|---|
| `header` | Dark header (`--deep`): "Modular **MBA**" wordmark (`.brand span` in gold), menu links, EN/BM switch (gold = current). On phones (≤940px) the links collapse behind the `.menu-btn` "Menu" button and open as a panel; ≤400px shows the icon only | Menu links point to the section ids below. The EN/BM switch is two links with `data-switch`; the build sets their URLs, so don't edit those `href`s |
| `.hero` | Headline in the **caption pair** style (`.cap-in` / `.cap-gold` / `.cap-out`, see brand-guidelines), fee line, main button, "next intake", **MQA proof line** (`.mq`, with the register link), 12-month planner (dark **glass window panel**) | Planner is filled in by JS. The proof line is the first-screen trust signal; keep it |
| `#graduan` | Heading + one intro line (`.gmeta`: **Dr. Faizal Jusri**, role, convocation) → **Two featured stories** (`.feat > .story`: Peter, Prakash, each with kicker line + proof pop-up) → **More graduate stories** (`ul#gwall`: a carousel of white cards, photo on top; desktop shows exactly 4 whole cards and ← → arrows page by 4; phones swipe with a peek of the next card; a progress line, no numbers; quotes cut to 2 lines with "Baca lagi" opening the `#story` pop-up) → `.gcta` "Anda boleh jadi graduan seterusnya" + WhatsApp button | Photos in `graduan/`. Photos are shown uncropped (4:5); don't crop or zoom faces, as the owner prefers the full convocation photo. The heading "Lebih ramai kisah graduan / More graduate stories" has no count, so adding or removing a card needs no other change |
| `#why` | 1-minute video + "5 reasons" list | Video `5-sebab-mba.mp4`, cover `5-sebab-cover.jpg` (also the `.player` background in CSS). Keep the `.player > .vbox > video + .mbar` structure: it powers the **mini player** (video keeps playing in a corner when you scroll away; ↗ returns, × stops). The `.player` must not get a CSS transform/animation or the mini player breaks. |
| `#routes` | 3 entry routes (degree / APEL / SPM) | "This is me" buttons pre-select the form |
| `#fees` | **Dark band**: headline, huge `RM1,250 / modul`, a breakdown list (`.bill`: 12 × RM1,250 = RM15,000 · registration RM1,000 · **total RM16,000**) + EPF / payment plan / intake facts | The page's mid-scroll high point. Keep the breakdown arithmetic right |
| `#subjects` | 12 modules, one per calendar month (10 subjects, then Final Year Paper Project 1 and 2 in November and December) (2 columns on desktop and phones; on phones the month sits above the subject) | Subject names are English only (official names) |
| `#team` | **The people guiding you**: `team.jpg` first, then Dr. Faizal (Learning Centre Manager / Pengurus Pusat Pembelajaran) and Dr. Syed (Program Director / Pengarah Program), names and roles only | Dr. Faizal is the "saya" of the page (graduates intro, 5-reasons video) |
| `#lecturer` | **Dr. Syed Helmy's own section** (kept separate at the owner's request): `dr-syed-helmy.jpg`, name as `h2`, "28 years" role line, 3 bullets | Menu link "Pensyarah / Lecturer" |
| `#faq` | Questions as `<details>` | |
| `#ask` | Enquiry form → opens WhatsApp + saves a copy in Netlify Forms, plus **"Cara untuk bermula"** (3 steps, `.ask-next`, gold number pills) and the call-us line. Desktop: steps in the left column beside the form; phones: form first, steps after | **Don't break the form** (see below) |
| `footer`, `#bar` | Footer, sticky mobile button | |

3. `<script>` at the end: WhatsApp number, fee, intake-date logic (language comes from `<html lang>`, set by the build), enquiry `source` capture, form → WhatsApp message (with its own EN/BM wording in `const text`).

## Repeated facts: change ALL places
Search for each of these and update every hit.

**Module fee (now RM1,250)**
- both `meta … name="description"` and both `og:description`
- structured data: `"price": "16000"` in the Course offer (the **total**; the checker errors if this total isn't shown on the page)
- hero lead (EN + MS)
- `#fees` big `.price` and the `.bill` breakdown (RM15,000 line and RM16,000 total)
- FAQ "How much does it cost in total?" (EN + MS)
- JS: `FEE = 1250` (planner "fees so far", which counts up/down to the new amount via `showPaid()`; the number lives in `#paidAnim`, with `#paidSr` for screen readers)
- Recalculate the **totals** too: 12 × fee + registration fee. The totals appear in the `#fees` `.bill` breakdown and the FAQ (EN + MS). Now RM15,000 for modules + RM1,000 registration = RM16,000.

**Registration fee (now RM1,000)**: `#fees` `.bill`, FAQ cost answer → and the totals.

**Phone / WhatsApp (now +60 10-890 0437)**
- JS `const WHATSAPP = '60108900437'` (no plus, no spaces)
- `#ask` `tel:+60108900437` link and its visible text
- footer `https://wa.me/60108900437` link and its visible text

**Intake day (second Saturday of the month)**
- hero "Next intake" fallback text (EN + MS)
- `#fees` "A new intake every month" (EN + MS)
- "Cara untuk bermula" step 3 in `#ask` (EN + MS)
- JS `nextIntake()` computes the date. Only change its logic if the rule itself changes.

**Programme length (12 months)**: both `<title>`s, both descriptions, both `og:title`s, hero h1, planner heading and its "you finish in" line (JS: `start.getMonth() + 11`), structured data `timeToComplete: P12M`.

**Provider/accreditation**: hero proof line `.mq` (MQA link) and structured data `provider` (Universiti Geomatika Malaysia). Must match the MQA register.

**Share images**: `preview.jpg` (BM) and `preview-en.jpg` (EN), 1200×630, Dr. Faizal's face from the "5 sebab" video (frame at 26 s) + the caption headline, set per language with `<meta lang=… property="og:image">` (`?v=4`; bump it when the image changes). Changing price or wording? Re-render them too.

**Domain**: written as `__SITE_URL__` in the source (og:image, structured data). The real address is set once in `tools/build.py` → `SITE_URL`. See `seo-performance` for the custom-domain checklist.

## Language pairs
- Every visible text is `<span lang="en">…</span><span lang="ms">…</span>`, **EN first, MS right after**, nothing in between. Each page only gets its own language, so both versions must be complete.
- Elements that are deliberately in one language only carry `data-one-lang` (e.g. "The video is in Malay"). The checker ignores those.
- Names, degrees, subject names and the "Final Year Paper Project" label aren't translated.
- JS strings have their own pairs: the form message in `const text = { en: …, ms: … }`, the name validation message.
- BM style: natural Malaysian BM, the way people actually write (e.g. "intake", "assignment" are fine as used on the page). Don't make it stiff or formal.

## Copy-paste patterns

**Add a graduate card** (inside `<ul … id="gwall">`, strongest stories first):
```html
<li><img src="/graduan/firstname.jpg" width="640" height="800" loading="lazy" alt=""><b>Full Name</b><blockquote><span lang="en">&ldquo;English quote.&rdquo;</span><span lang="ms">&ldquo;Petikan BM.&rdquo;</span></blockquote><button class="more" type="button"><span lang="en">Read more</span><span lang="ms">Baca lagi</span></button></li>
```
A graduate with a document or award as proof belongs in `.feat` as a featured `<article class="story">` (copy Peter's: kicker, `<h3>` name, quote, optional `<p class="note">`, and a `<button class="proof" data-pop="popX">` opening a `<dialog class="pop" id="popX">` with a unique id). Keep featured stories to 2–3.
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
- the hidden `name="language"` and `name="source"` inputs (filled in by JS; `source` records where the visitor came from, e.g. `?src=facebook-jan`)

If you add a field, give it a `name`. Netlify only records fields that were in the HTML at deploy time. Enquiries are visible in Netlify → *Forms* → `mba-enquiry`.

## Images and video
- New or changed images: keep the file size small, and always set `width`/`height` to the real pixel size (check with `sips -g pixelWidth -g pixelHeight f.jpg` or Pillow).
- All paths start with `/` (e.g. `/graduan/ali.jpg`) so they work on `/en/` too. The checker errors otherwise.
- Cache-busting: `team.jpg?v=2`, `5-sebab-mba.mp4?v=2`, `5-sebab-cover.jpg?v=2`. If you replace one of these keeping the name, go to `?v=3`. For other files replaced in place, add `?v=2`.
- The video loads only when tapped (`preload="none"`). Keep it that way. A new video should be vertical 720×1280 MP4, under ~10 MB.
