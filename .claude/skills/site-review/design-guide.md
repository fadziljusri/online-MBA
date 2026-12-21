# Design guide: amazing, high-impact, still trustworthy

Used by `site-review` (critiques) and `website-editor` (whenever you add or change layout).

## Quality bar: not an ordinary landing page
The owner's standard: **the site should look amazing and have impact, not just another landing page.** Every layout decision is judged against this:
- **Memorable:** at least one *signature moment* per scroll (the interactive planner, a striking graduate wall, a bold typographic statement) that a visitor would describe to someone else.
- **Editorial, not template:** confident typography with real contrast in scale (a huge price, a massive "12"), asymmetric layouts, generous white space, deliberate art direction. If it looks like a theme you could buy, it's not done.
- **Alive, not busy:** subtle, purposeful motion (reveals, transitions, micro-interactions on tap) that makes the page feel crafted. Never motion that delays reading.
- **Premium and real:** the wine/gold palette, real photos of real graduates and lecturers, real documents. Polish comes from craft, not from stock imagery or effects.
- **Impact = feeling + proof + action.** Each section should make the visitor *feel* it's possible for them, *see* proof, and know the *next step*. Beauty that doesn't help one of these is decoration.
- **Fast is part of amazing.** A stunning page that takes 5 seconds on mobile data is a failed page. Stay inside the speed budget (`seo-performance`).

Before proposing or building any layout, ask yourself: *would a top design studio be proud to show this section in its portfolio, and would a 35-year-old supervisor reading on a phone on the LRT understand it in 5 seconds?* Both must be yes.

## The current design system (reuse it, don't invent a second one)
- **Colours** (CSS variables in `:root`): `--deep #3c0e1e` (hero/dark sections), `--wine #6d1f33` (accents, links, active states), `--gold #d4a05f` (highlights on dark, focus ring), `--ink #140309` (text, darkest sections), `--soft #66494f` (secondary text), `--tint #f8f1e7` (alternate section background), `--line #e6d8c9` (borders), `#fff`. **WhatsApp green `#25d366` is reserved for the WhatsApp action buttons** (`.btn`); don't use it for anything else.
- **Type:** Instrument Sans (self-hosted, variable width 75–100%, weight 400–700). Use its width axis for drama: headings condensed (`font-stretch:75–88%`) and tight, big numbers very condensed and very large. Body is 17px/1.6. Fluid sizes with `clamp()`. Don't add another font.
- **Spacing:** sections use `padding-block: var(--gap)`, content width `.wrap` = max 1120px. Alternate white and `--tint` sections; dark (`--deep`/`--ink`) for high-impact moments (hero, final form, a proof band).
- **Shapes:** radius 8–10px for controls, 14–16px for cards and media. Thin `--line` borders, no heavy shadows.
- **Components that already exist:** `.btn` (WhatsApp button), `.pick` (outline button), `.facts` (definition list), `.steps` (numbered steps), `.strip` (horizontal scroll cards), `<details>` FAQ, `<dialog class="pop">` (proof pop-ups), `.planner` (interactive month planner). **Reuse and elevate these before creating anything new.**
- **Breakpoints:** layouts collapse to one column around 700–860px. Design mobile-first; most visitors are on phones.

## Layout principles
1. **One job per section, one primary action per screen.** The primary action is always WhatsApp ("Semak kelayakan saya"). Secondary actions (pop-ups, FAQ) are quiet: links or outline buttons.
2. **Hierarchy you can scan:** heading (what) → one-line lead (why it matters to me) → proof or detail. If a section needs more than ~80 words before the proof, it's too long.
3. **Show proof next to the claim.** MQA claim → the register link. "Graduates" → their faces and words. Price → the full breakdown.
4. **Rhythm and contrast:** alternate backgrounds and layouts (text+media, big-number statement, cards, list) so the scroll has peaks, but always with the same tokens.
5. **Mobile first:** tap targets ≥44px, body text ≥16px, no horizontal scroll except intentional strips, the main button reachable by thumb, nothing important hidden on mobile. Signature moments must work *best* on a phone.
6. **Restraint signals quality.** Fewer colours, fewer font sizes, fewer boxes, no clip-art icons, no stock photos. Real photos of real people beat polished stock every time for this audience.
7. **Accessible by default:** contrast ≥4.5:1 for text, visible focus (`:focus-visible` gold ring), real `<button>`/`<a>` elements, labels on inputs, `prefers-reduced-motion` respected.

## Wow, done right
Wow = a moment that makes the visitor think *"these people are serious, this is real, and I can do this"*, and it still loads fast. Each idea fits this site's stack. Rate any idea you propose with **Impact / Effort / Speed cost / Needs**.

| Idea | Why it impresses | Effort | Speed cost | Needs |
|---|---|---|---|---|
| **Smooth page transition between BM and EN** (`@view-transition { navigation: auto; }`) | Switching language feels like an app, not a reload | Quick | none (CSS only, ignored by old browsers) | nothing |
| **Scroll-reveal for sections and graduate cards** (CSS `animation-timeline: view()` inside `@supports` and `prefers-reduced-motion: no-preference`) | The page feels crafted and alive as you scroll | Quick–Medium | none (no JS) | nothing |
| **Editorial hero:** oversized condensed "12 bulan" / "RM1,250" typography, the planner as the hero's visual anchor, gold accents | A first screen people remember, with the offer in one glance | Medium | none | nothing |
| **Proof band** under the hero: e.g. "13 graduan 2026 · MQA/FA10022 · intake setiap bulan · RM1,250/modul" in big condensed numerals | Instant credibility in one glance | Quick | none | **real, verifiable numbers from him** |
| **Graduate wall:** convocation photos in a bold mosaic (desktop) / snap carousel (mobile), quote on tap | Social proof that feels like a celebration | Medium | small (lazy WebP images) | nothing (photos exist) |
| **Graduate video moments** (10–20 s vertical clips, poster image, load on tap like the existing video) | Real voices beat any copy | Medium | small (only loads on tap) | clips + permission from graduates |
| **"Your MBA timeline" upgrade** to the planner: show the graduation month for the chosen intake ("Mula Februari 2027 → tamat Januari 2028") with an animated progress line | Makes the decision concrete and personal | Medium | none (small JS) | nothing |
| **Fee & EPF calculator:** pick modules → fees so far, total, EPF note | Removes the #1 worry (money) honestly | Medium | none (small JS) | confirm payment plan options |
| **Eligibility checker (3 taps → your route)**: degree? age 30+? 5 years' work? → Direct / APEL / not yet, then pre-fills the WhatsApp form | Turns browsing into a personal answer; better leads | Medium | none (small JS) | confirm the rules are exact |
| **Convocation hero photo** (real graduation photo, optimised WebP, `fetchpriority="high"`) | Emotion + proof above the fold | Quick–Medium | small (~80–120 KB, must be optimised) | a good real photo with permission |
| **Comparison: Modular MBA vs a typical 2-year MBA** (duration, schedule, entry, payment), honest, no competitor names | Helps the visitor justify the decision | Medium | none | facts he can confirm |
| **Helpful guide pages** (APEL T7, KWSP for MBA) in the same design | Authority + Google traffic | Large (per page) | none | his knowledge of the process |

**Not wow (refuse or redirect):** autoplay video or sound, carousels/sliders that rotate by themselves, popups on entry, countdown timers, fake "X people are viewing", parallax that hurts scrolling on phones, chat-bubble widgets, heavy animation libraries, stock photos, emoji-heavy sections, gradients and glow effects that don't match the palette.

## Implementation rules for any new layout
- Write CSS in the existing `<style>` block, using the variables above. Put new rules next to the section they style.
- New sections follow the pattern: `<section class="name" id="name"><div class="wrap"><h2>…</h2><p class="lead">…</p>…</div></section>`, both languages in `lang` spans, and a menu link only if it's a major section.
- Motion: animate only `opacity` and `transform`, ≤400 ms, never block reading, always behind `@media (prefers-reduced-motion: no-preference)`, and content must be visible if the animation never runs.
- JS: small, vanilla, progressive. The page must still make sense if JS fails (content in the HTML, JS only enhances).
- Check the result at 360px, 768px and 1280px widths (on the preview, or ask him for phone screenshots), then run `python3 tools/check.py`.
