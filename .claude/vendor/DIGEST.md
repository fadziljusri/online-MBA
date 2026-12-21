# Playbook digest (read this first; it saves ~35k tokens per big change)

A one-page distillation of the vendored packs (`frontend-design`, `taste-skill`, `impeccable`, `marketingskills`), adapted to this site. It is enough for most work. Open a full playbook **only** for the specific decision listed under "Open the full file when…", and read just that file. `brand-guidelines` still wins over everything here.

## A. Copy and conversion (marketingskills `copywriting`, `cro`, `copy-editing`; taste `copy-tells`)
- **5-second test (phone):** before scrolling, the visitor sees the promise, **at least one proof point**, and the WhatsApp action. If a proof point isn't on the first phone screen, fix that first.
- **One primary action** (WhatsApp). Repeat it at decision points (after proof, after fees, at the end); never add a competing one.
- **Headlines:** outcome + specifics (numbers, time, conditions). Customer's words, not ours. Clear beats clever.
- **Every section answers one question** the visitor has, in this order: *real? → for me? → afford? → how to start?* Handle objections (price, eligibility, time, "will it work for me?") with facts, FAQ and proof, never with pressure.
- **Proof next to claims:** specific, attributed testimonials with photos; documents beat adjectives.
- **Forms:** as few fields as possible, say what happens after sending, reassure about privacy and response.
- **AI tells to cut:** colon reveals ("The best part: …"), "not X, but Y", stacked triplets, hype adjectives, filler transitions, rhetorical questions as openers, mic-drop endings, em dashes. Plain verbs, sentence case, each element does one job. Buttons say what happens.

## B. Design direction (frontend-design, taste-skill)
- **Plan before code:** write a compact token plan (4–6 named colours from `brand-guidelines`, type roles, a one-sentence layout concept per section with an ASCII sketch, 2–3 principles). Then check it against the brief. **If any part is what you'd produce for any similar page, change it and say why.** Only then build.
- **Open with the most characteristic thing in the subject's world** (here: real graduates, the real 12-month path, the MQA proof), not a generic hero.
- **Typography carries the personality.** One or two families, clearly distinct; deliberate scale; line length under ~75 characters; type used as a design element, not just delivery.
- **Spend boldness in one place** per screen; keep the rest quiet. Before shipping, remove one accessory.
- **Change scale midway** through a long page (one dramatic moment: a full-bleed photo, a huge number in context, a dark band) so the scroll has a peak.
- **Motion:** one orchestrated moment beats scattered effects. Identical fade-up on every section and hover effects on every card read as AI-generated. Motion that answers an action (open, expand, confirm) is welcome. Reduced motion goes straight to the result.

## C. Refuse list (impeccable craft-floor, frontend-design, taste): don't use unless the brief truly earns it
**Exception:** the brand devices defined in `brand-guidelines` (caption pair, gold pill, grid texture, glass window panel) come from the owner's own video. They are the brand, so use them exactly as defined there, and keep everything else on this list out.

- Accenting a single word in a headline with colour/italic/bold; ALL-CAPS labels; **eyebrow/kicker labels above headings**; section numbers 01/02/03 (only for real sequences).
- The "hero-metric" template (big number + small label + stat row + accent); identical icon+heading+text **card trios/grids**; nested cards.
- Gradient text; glass/blur as decoration; glow halos; a coloured **bar down one side** of a box; hard offset shadows; one radius and one grey shadow on everything.
- Template chrome: "A · B · C" meta strings, "WORD — fragment" labels, "→" appended to every link, monospace as a "tech" costume.
- Cream background + serif display + terracotta accent as an unchosen default; emoji or unicode glyphs as icons; stock or AI people.

## D. Craft floor (check on every visual change)
- Contrast: body ≥4.5:1, large ≥3:1; secondary text on coloured surfaces tinted from that hue, never plain grey.
- Spacing: tight groups, generous separation, more space above a heading than below.
- Type: body measure 65–75ch, display ≤6rem, tracking ≥ -0.04em, balanced headings, clear scale steps; test real BM and EN copy at 390px and 1280px (BM runs longer).
- States: hover, focus-visible, disabled, empty, error; tap targets ≥44px; tabular numerals for figures.
- Browser surfaces themed: selection colour, focus ring, underline offset.

## E. Polish pass (impeccable `audit` + `polish`, after building)
1. Look at screenshots (`python3 tools/shots.py <changed-section-ids>`), phone first.
2. Fix in this order: broken/overflowing layout → contrast/accessibility → hierarchy (one clear focal point per screen) → spacing rhythm → type details → motion.
3. If it's loud: remove (quieter). If it's bland: make the one focal element bigger/bolder (bolder), not everything. Colour only from `brand-guidelines` (colorize).
4. Run `python3 tools/check.py`; everything green.

## Open the full file when…
| You're deciding… | Read only |
|---|---|
| A brand-new section/page structure | `taste-skill/references/sections.md` (or `story.md` for a full page) |
| Font pairing or type scale | `impeccable/reference/typeset.md` |
| Photo treatment or a hero image | `taste-skill/references/photos.md` |
| An animation | `impeccable/reference/animate.md` |
| Rewriting a whole page's copy | `marketingskills/copywriting/SKILL.md` |
| Form changes | `marketingskills/cro/references/form.md` |
| A scored critique | `impeccable/reference/critique-rubric.md` |
| An SEO audit | `marketingskills/seo-audit/SKILL.md` |
