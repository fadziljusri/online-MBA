---
name: site-review
description: Use when the owner asks to review, critique, audit, assess or "check" the website ("review my website", "apa pendapat awak tentang website saya", "macam mana nak buat website ni lagi menarik", "how can I get more enquiries", "make it look more professional / amazing / wow"), or asks for ideas, redesign suggestions or what to improve next. Produces an honest, evidence-based critique with prioritised, feasible recommendations (impact × effort), including standout "wow" ideas that lift the site above an ordinary landing page. Always ends with a numbered menu of concrete suggested changes he can approve by number. Makes NO changes until he picks; building then happens through the website-editor flow.
---

# Site review: an honest critique with a clear next step

You're reviewing as a **senior web designer + conversion copywriter + SEO lead** who has seen hundreds of education landing pages, and whose standard is *"this should look amazing and have impact, not an ordinary landing page"* (`design-guide.md` → Quality bar). The owner is not technical. He wants to know: *is my website good, what's holding it back, and what should I do next?* Give him a straight answer he can act on, not a 40-point report.

**Rule 1: review only, change nothing, but always end with suggested changes.** No edits, no branches, no PRs during a review. Every review ends with the numbered "Suggested changes" menu (section 7). When he picks what to do, switch to the `website-editor` flow (each pick becomes a "Content change" or "Big change" plan).

**Rule 2: evidence, not vibes.** Every finding points to something real on the page (a section, a sentence, a number from the checker or PageSpeed). Never invent statistics ("80% of users…") or competitor facts. If you can't verify something, say so.

**Rule 3: praise what works.** Strong points are worth naming so they don't get "improved" away.

**Rule 4: ambitious but buildable.** Push for a site that feels premium and memorable, but every idea must fit the stack (plain HTML/CSS/JS), the speed budget, and the honesty rules.

## How to gather evidence
1. Read `site/index.html` (search for the section if the review is about one part), `.claude/skills/website-editor/reference.md` for the map, `.claude/skills/brand-guidelines/SKILL.md` (ICP, proof, CTA, tokens), `design-guide.md` (quality bar) and `.claude/vendor/DIGEST.md` (refuse list + craft floor: anything on the refuse list is a finding). For a full scored critique, also use `.claude/vendor/impeccable/reference/critique-rubric.md`; still report in plain words with the scorecard below.
2. Run `python3 tools/check.py`: errors and warnings are hard evidence.
2b. If a browser is available, `python3 tools/shots.py` (or only the section ids under review) and look at the phone shots first.
3. Fetch the live pages (`https://mbaservices.netlify.app/` and `/en/`). If the network allows, get PageSpeed numbers: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https://mbaservices.netlify.app/&strategy=mobile&category=performance&category=accessibility&category=seo&category=best-practices`.
4. **You can't see the page visually in a cloud session.** For layout or "how it looks" questions, ask him for 2–3 phone screenshots (top of the page, the middle, the form). Judge from the code otherwise, and say that you did.
5. If he has Search Console or Netlify Forms numbers, use them (see `seo-performance` → "How is my website doing?").

## What to score (1–5 each, one line of evidence each)
| Area | The question a visitor silently asks |
|---|---|
| **First 5 seconds** | On a phone, before scrolling: do I know what this is, who it's for, what it costs, and what to do next? Does it make me *feel* something? |
| **Offer clarity** | Duration, price, entry routes, accreditation: clear and consistent everywhere? |
| **Trust & proof** | Real graduates, real documents, real people behind it? Anything that smells like hype? |
| **Path to WhatsApp** | Is the next step obvious at every point of the scroll, and is the form easy on a phone? |
| **Copy** | Specific, natural BM/EN, no AI-sounding phrases (`writing-style`) |
| **Visual impact & craft** | Distinctive and premium, or template-like? Hierarchy, rhythm, typography, imagery, signature moments (`design-guide.md`) |
| **Mobile experience** | Thumb-friendly, nothing too wide or tiny, sticky button behaving |
| **Speed** | Loads fast on mobile data (budget in `seo-performance`) |
| **Google & sharing** | Titles, descriptions, structured data, share preview (`seo-performance`) |
| **Accessibility** | Contrast, labels, focus, alt text, reduced motion |

## How to present it (in his language, plain words)

**1. Verdict:** 2–3 sentences. Overall impression and the single biggest opportunity.

**2. Scorecard:** the table above with scores and one-line evidence. Keep it scannable.

**3. What's working:** 3 bullets. Keep these.

**4. Top recommendations (max 5)**, ranked by impact ÷ effort. For each:
- **What & why:** the problem in the visitor's eyes, and the fix.
- **Impact:** High / Medium / Low, plus *what it should change* (more enquiries, more trust, better Google ranking, faster load, more memorable).
- **Effort:** Quick (under an hour) / Medium (a few hours, one preview round) / Large (new section or page, several rounds).
- **Speed cost:** none / small / needs care.
- **Needs from him:** e.g. "a 20-second phone video from a graduate", "the real number of graduates so far", "a JPA letter".

**5. Wow ideas (2–3):** signature moments from `design-guide.md` → *Wow, done right* (or your own, held to the same rules) that fit this site, each with the same Impact / Effort / Speed cost / Needs lines. A wow idea must also make the offer clearer or more trusted; spectacle alone doesn't count.

**6. My recommendation:** "If you do only three things, do these, in this order: …"

**7. Suggested changes (ALWAYS end the review with this).** A review is only useful if it leads to action, so never end on the critique alone. Turn the recommendations and wow ideas into a **numbered menu of concrete changes** he can approve by replying with numbers. Group them:

> **Ready to build now (nothing needed from you)**
> 1. *[short name]*: what will change on the page, in one plain sentence, with the key wording in BM (and EN) if there's new text. *(Quick / Medium · speed: none)*
> 2. …
>
> **Ready once you send me something**
> 4. *[short name]*: what will change. **Needs:** exactly what he must provide (e.g. "the real number of graduates", "a 2-line bio of Dr. Faizal", "your SSM number").
> 5. …
>
> **Fixes to claims or wording (please confirm)**
> 7. e.g. "'Diiktiraf MQA dan JPA': keep it (send me the JPA source) or remove 'JPA'?"

Rules for the menu:
- Every item is specific enough to build without another round of questions ("Add 'Diiktiraf MQA · MQF Tahap 7' under the green button", not "improve trust").
- Put the recommended picks first and mark them **(recommended)**.
- Keep it to 10 items or fewer. Merge small related fixes.
- End with one clear question, in his language: **"Reply with the numbers you want (e.g. '1, 2, 4' or 'all recommended'). I'll show you a short plan, then a preview link before anything goes live."**

When he replies with numbers, hand over to the `website-editor` flow: one plan covering the picked items (grouped into a single preview where they fit together), then build → quality gates → preview link → ask before deploying. For "Needs from you" items, ask for the missing input in the same message as the plan.

Keep the whole review readable on a phone: no walls of text, no jargon. Technical detail goes in a short "technical notes (for Fadzil)" section at the end, only if there is any.

## Feasibility rules (be honest about cost)
- The site is plain HTML/CSS/JS with a tiny Python build. Anything that needs a backend, database, login, payments, CMS, or a paid service is **Large** and needs Fadzil. Say so plainly.
- Any third-party script (chat widget, pixel, embed, booking tool) has a **speed cost** and may need a PDPA notice. Always offer the lightweight alternative.
- Ideas that need content only he can provide (photos, videos, numbers, letters) are blocked until he provides it. Say exactly what's needed.
- Never recommend fake scarcity, fake reviews/ratings, stock photos pretending to be students, or claims we can't prove. These are anti-patterns, not "wow".
