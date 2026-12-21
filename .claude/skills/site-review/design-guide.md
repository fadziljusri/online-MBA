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

## Tokens and components
Exact colours, fonts, radius, shadows, spacing and motion live in **`.claude/skills/brand-guidelines/SKILL.md`** (the single source of truth). Reuse the existing components before creating new ones: `.btn` (WhatsApp), `.pick`, `.facts`, `.steps`, `.strip` carousel, `<details>` FAQ, `<dialog class="pop">`, `.planner`, `.story` (featured graduate). The refuse list and craft floor are below.

## Layout principles
1. **One job per section, one primary action per screen.** The primary action is always WhatsApp ("Semak kelayakan saya"). Secondary actions (pop-ups, FAQ) are quiet: links or outline buttons.
2. **Hierarchy you can scan:** heading (what) → one-line lead (why it matters to me) → proof or detail. If a section needs more than ~80 words before the proof, it's too long.
3. **Show proof next to the claim.** MQA claim → the register link. "Graduates" → their faces and words. Price → the full breakdown.
4. **Rhythm and contrast:** alternate backgrounds and layouts (text+media, big-number statement, cards, list) so the scroll has peaks, but always with the same tokens.
5. **Mobile first:** tap targets ≥44px, body text ≥16px, no horizontal scroll except intentional strips, the main button reachable by thumb, nothing important hidden on mobile. Signature moments must work *best* on a phone.
6. **Restraint signals quality.** Fewer colours, fewer font sizes, fewer boxes, no clip-art icons, no stock photos. Real photos of real people beat polished stock every time for this audience.
7. **Accessible by default:** contrast ≥4.5:1 for text, visible focus (`:focus-visible` gold ring), real `<button>`/`<a>` elements, labels on inputs, `prefers-reduced-motion` respected.

## Refuse list (generic "AI-made" tells): don't use unless the brief truly earns it
**Exception:** the brand devices defined in `brand-guidelines` (caption pair, gold pill, grid texture, glass window panel) come from the owner's own video. They are the brand, so use them exactly as defined there, and keep everything else on this list out.

- Accenting a single word in a headline with colour/italic/bold; ALL-CAPS labels; **eyebrow/kicker labels above headings**; section numbers 01/02/03 (only for real sequences).
- The "hero-metric" template (big number + small label + stat row + accent); identical icon+heading+text **card trios/grids**; nested cards.
- Gradient text; glass/blur as decoration; glow halos; a coloured **bar down one side** of a box; hard offset shadows; one radius and one grey shadow on everything.
- Template chrome: "A · B · C" meta strings, "WORD — fragment" labels, "→" appended to every link, monospace as a "tech" costume.
- Cream background + serif display + terracotta accent as an unchosen default; emoji or unicode glyphs as icons; stock or AI people.

## Craft floor (check on every visual change)
- Contrast: body ≥4.5:1, large ≥3:1; secondary text on coloured surfaces tinted from that hue, never plain grey.
- Spacing: tight groups, generous separation, more space above a heading than below.
- Type: body measure 65–75ch, display ≤6rem, tracking ≥ -0.04em, balanced headings, clear scale steps; test real BM and EN copy at 390px and 1280px (BM runs longer).
- States: hover, focus-visible, disabled, empty, error; tap targets ≥44px; tabular numerals for figures.
- Browser surfaces themed: selection colour, focus ring, underline offset.

## Wow, done right
Wow = a moment that makes the visitor think *"these people are serious, this is real, and I can do this"*, and it still loads fast. Each idea fits this site's stack. Rate any idea you propose with **Impact / Effort / Speed cost / Needs**.

| Idea | Why it impresses | Effort | Speed cost | Needs |
|---|---|---|---|---|
| **Smooth page transition between BM and EN** (`@view-transition { navigation: auto; }`) | Switching language feels like an app, not a reload | Quick | none (CSS only, ignored by old browsers) | nothing |
| **One orchestrated reveal** (e.g. the planner's progress line drawing in, or the graduates arriving as a group, once) instead of identical fade-ups on every section | Feels crafted without the generic "AI fade-in" | Quick–Medium | none (CSS) | nothing |
| **Editorial hero:** the strongest real subject first (graduates or the 12-month path), with type as the design element (scale and width contrast, not a single coloured word) | A first screen people remember | Medium | none | nothing |
| **Proof in context** on the first phone screen: one line of verified facts next to the button, written as a sentence, not a stat row | Instant credibility without the generic stat template | Quick | none | nothing |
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
