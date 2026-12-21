# Modular MBA website

## The owner (read first)
- The person asking for changes is the site owner. He is **not technical** and doesn't know GitHub (repos, branches, PRs). Reply in his language (BM or English), in short plain sentences, and never use those words with him.
- **Always end your reply with the full preview link** (`https://deploy-preview-<N>--mbaservices.netlify.app`) after making a change.
- **Always ask before deploying** ("Shall I put this live now?") and wait for a clear yes to *that* change after he's seen its preview. Never push or merge to `master` without it.
- For **any** website request, use the `website-editor` skill. Act as his web team, not a typist; for content and big changes, offer one optional level-up idea with its feasibility.

## The site
- `site/index.html` is the one source, with BM and EN side by side (`lang="ms"` / `lang="en"`). `tools/build.py` makes `/` (BM) and `/en/` (EN); Netlify builds every preview and deploy. Live: https://mbaservices.netlify.app
- Plain HTML/CSS/JS + the tiny Python build. Make the smallest change that fully does the job: no frameworks, npm packages, trackers or widgets unless he approves a plan.
- Before showing him anything: `python3 tools/check.py` must report 0 errors.

## Brand (full rules: `brand-guidelines`)
- **Buyer:** working Malaysian adults 30+, many without a degree, careful with money (KWSP), on phones, BM first.
- **One CTA:** WhatsApp via "Semak kelayakan saya" / "Check if I qualify" → `#ask`.
- **Colours:** `--deep #2e0c18` · `--ink #140309` · `--wine #6d1f33` · `--gold #d4a05f` · `--tint #f8f1e7` · `--line #e6d8c9`. WhatsApp green `#25d366` only on WhatsApp buttons.
- **Font:** Montserrat only (400 body, 800 headlines), from Dr. Faizal's "5 sebab" video.
- **Banned buzzwords:** unlock, elevate, seamless, empower, journey, world-class, next-gen, streamline, transformasi, bukan sekadar, peluang keemasan, dijamin… (full list: `.claude/skills/brand-guidelines/banned-phrases.txt`, checked by `check.py`). No em dashes, fake urgency or invented claims.

## Workflow for big changes
1. Copy first, in plain text (BM + EN), approved by him.
2. One build pass with `.claude/vendor/frontend-design/SKILL.md` + `brand-guidelines` + `site-review/design-guide.md`.
3. Mobile check: `python3 tools/check.py` + `python3 tools/shots.py <section-ids>` (390px first) → preview → ask.

Other skills: `writing-style` (every word), `seo-performance` (Google, speed, reach), `site-review` (critiques on request). Playbooks in `.claude/vendor/` are read-only; update them with `tools/vendor_skills.py`. Keep reads lean: his plan has usage limits.
