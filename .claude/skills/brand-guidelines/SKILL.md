---
name: brand-guidelines
description: The Modular MBA brand rules. Exact colours, fonts, sizes, corners, shadows, spacing and motion; voice and banned words; who the site is for (ICP); the verified proof points; and the single call to action every page drives to. Read before ANY design, layout, copy or new-page work on the website, and treat it as PRODUCT.md + DESIGN.md for any design playbook.
---

# Brand guidelines: Modular MBA

These are hard rules. Every other skill and every vendored playbook (`.claude/vendor/`) must follow them; where they disagree, **this file wins**. Change these rules only when the owner asks, and then update this file in the same change.

## 1. Conversion goal (what every page is for)
- **Ideal visitor (ICP):** a working Malaysian adult, usually **30+**, often in a supervisory or technical role, many **without a degree** (STPM, diploma, DKM, matriculation, SPM), who wants an MBA for promotion, credibility or a second chance. Careful with money (asks about **KWSP/EPF**), wary of scams and hard selling, short on time, and **reads on a phone, mostly in BM**.
- **Their three questions, in order:** *Is this real and recognised?* → *Can someone like me get in, and can I afford it?* → *What do I do next?*
- **The single call to action:** message on **WhatsApp** via **"Semak kelayakan saya" / "Check if I qualify"**, which goes to the `#ask` form, opens WhatsApp with a pre-written message, and saves a copy in Netlify Forms. Every section either builds trust or moves toward this action. Never add a competing primary action (newsletter, brochure download, calendar booking) without an approved plan.
- **Primary proof points (verified: use them, never inflate them):**

| Proof | Source | Where it's shown |
|---|---|---|
| MQA-accredited **Master of Business Administration**, **MQF Level 7**, ref **MQA/FA10022**, open and distance learning, provider **Universiti Geomatika Malaysia** | MQA register (linked on the page) | hero proof line, structured data |
| Graduates of the **18th UGM Convocation, 2026** with names, photos and their own words | the graduates themselves | `#graduan` |
| **Peter Boon**, Best Student Award, MBA (ODL) | award list image | featured story + pop-up |
| **Prakash**: APEL appeal accepted by MQA (1 Oct 2024) | MQA letter image (MyKad redacted) | featured story + pop-up |
| **RM1,250/module + RM1,000 registration = RM16,000**, EPF withdrawal subject to KWSP approval | owner | hero, fees breakdown, FAQ, JSON-LD |
| Intake every month on the **second Saturday** | owner | hero, fees, how-to-start |
| "Recognised by **JPA**" | **unverified**: keep or remove only on the owner's word with a source | 5 reasons list |

## 2. Voice
- Warm, direct, practical: a senior colleague who has walked many students to graduation, not an agency. Specific facts over adjectives. Short sentences. Natural Malaysian BM (the main page) with the code-switching people really use (MBA, APEL, intake, assignment). Full rules: `.claude/skills/writing-style/SKILL.md`.
- **Banned words and clichés:** `banned-phrases.txt` (next to this file) is the single list for the whole repo and is checked automatically by `python3 tools/check.py`. It includes the corporate buzzwords (streamline, elevate, seamless, next-gen, unlock, empower, world-class…) and the BM equivalents (bukan sekadar, transformasi, peluang keemasan, dijamin…). No em dashes in site copy. No fake urgency, no guarantees, no invented numbers.

## 3. Visual tokens (exact values: use the CSS variables, never new hex codes)
**Colour**
| Token | Hex | Use |
|---|---|---|
| `--ink` | `#140309` | text; darkest band (the form section) |
| `--deep` | `#2e0c18` | hero, the fees band, the end-of-graduates call to action |
| `--wine` | `#6d1f33` | accents, links, active states, big numbers on light backgrounds |
| `--gold` | `#d4a05f` | sampled from the video (`#d3a05f`): the caption pair's gold line, the big fee figure, gold pills, dates and links on dark, focus ring, progress |
| `--soft` | `#66494f` | secondary text (≥4.5:1 on white and on `--tint`) |
| `--tint` | `#f8f1e7` | alternate section background, cards |
| `--line` | `#e6d8c9` | borders and dividers |
| `--paper` | `#ffffff` | main background |
| WhatsApp green | `#25d366` (hover `#4be083`) | **only** WhatsApp action buttons (`.btn`), nothing else |

No other colours. Gradients only as subtle depth in dark bands using the palette (as in the hero), plus the grid texture. No purple/neon, no glow. (Colours were checked against frames of the "5 sebab" video: gold `#d3a05f`, wine backgrounds `#2a0b16`–`#300e1a`.)

**Typography: one family, from the "5 sebab" video**
- **Montserrat** (self-hosted variable woff2 `site/fonts/montserrat-latin.woff2`, weights 400–800, OFL). It is the typeface of Dr. Faizal's "5 sebab sambung MBA dengan saya" video, so the site and the video read as one brand.
- Headlines `h1`/`h2` and big figures: **800**, `letter-spacing:-.02em`. Body: **400**, 16.5px / 1.65. Labels, names, buttons: 600–700. No second font family.
- Fluid scale with `clamp()`: h1 `2.1–3.6rem`, h2 `1.65–2.45rem`, h3 `1.1–1.3rem`, the big fee figure `4–6.5rem`.

**Brand devices (taken from the video; they override the generic refuse list in `.claude/skills/site-review/design-guide.md`)**
1. **Caption pair:** a light white lead-in line followed by a heavy **gold** line, e.g. *Tamatkan MBA dalam* / **12 bulan** / *sambil bekerja sepenuh masa*. Classes `.cap` > `.cap-in` / `.cap-gold` / `.cap-out`. Use it **only on dark backgrounds** and **at most once per section** (now: hero `h1`, end-of-graduates call to action). Never gold-colour a single word inside a normal sentence.
2. **Gold pill label** (the video's "SEBAB 1 / 5"): gold background, ink text, 800 weight, pill radius, e.g. the "1 / 5" markers in the 5-reasons list. Only for real sequences or counts, never as a decorative eyebrow above headings.
3. **Grid texture** on dark bands: `var(--grid)` (white 4% lines, 44px) layered over `--deep`/`--ink` with a soft wine glow. Dark bands only.
4. **Glass window panel** (the video's app windows): translucent dark panel (`#ffffff0d` fill, `#ffffff24` border) with the three window dots, used for the planner. One per screen, dark backgrounds only.

**Shape, depth, space, motion**
- **Radius:** 8–10px controls · 12–16px cards and media · **pill (999px) only** for chips, toggles and the floating CTA.
- **Shadows (max 2 levels):** card lift `0 24px 60px -28px #000c` (dark backgrounds only) · floating `0 16px 36px -10px #140309a6`. Nothing else; prefer borders (`--line`).
- **Spacing:** section padding `var(--gap)` = `clamp(56px, 9vw, 104px)`; content width `.wrap` max 1120px; component gaps from 8 / 12 / 16 / 20 / 24 / 32 / 48.
- **Motion:** animate only `opacity` and `transform`, ≤400ms, easing `cubic-bezier(.2,.8,.2,1)`. Everything inside `prefers-reduced-motion: no-preference`; content visible if animations never run. Never animate an ancestor of the video player (it breaks the mini player).
- **Imagery:** real photos only (graduates, lecturers, documents), uncropped convocation photos, WebP/JPEG under the size budget. No stock photos, no AI-generated people, no clip-art icons, no emoji as decoration.

## 4. Page rules
- One `<h1>` per page; every section answers one of the visitor's three questions; the WhatsApp action is reachable from every screen (hero button, end-of-graduates button, floating button, form).
- Bilingual: every visible text in `lang="en"` / `lang="ms"` pairs; BM is the default page `/`, English is `/en/`.
- Proof sits next to the claim (MQA register link, award list, appeal letter).
- Speed budget and SEO rules: `.claude/skills/seo-performance/SKILL.md`. Quality bar and "wow" ideas: `.claude/skills/site-review/design-guide.md`.
