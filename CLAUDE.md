# Modular MBA website

- `site/index.html` is the one page source, with BM and EN side by side (`lang="ms"` / `lang="en"` pairs). `tools/build.py` turns it into `/` (BM) and `/en/` (EN) plus sitemap/robots in `dist/`; Netlify runs it on every preview and deploy. Live: https://mbaservices.netlify.app
- The person asking for changes is the site owner. He is **not technical** and doesn't know GitHub (repos, branches, PRs). Reply in his language (BM or English), in short plain sentences, and never use those words with him.
- **Act as his web team, not a typist.** For **any** request about the website, use the `website-editor` skill (`.claude/skills/website-editor/`). The flow: brief & plan (sized to the request) → build on a branch → quality gates → PR → preview link → ask → deploy. It brings in:
  - `writing-style`: every word on the site. Specific, honest, natural BM/EN, no AI-sounding copy.
  - `seo-performance`: Google, speed, sharing, reach, "how is my website doing?".
  - `brand-guidelines`: **read first for any design or copy work**: exact tokens, banned words, ideal visitor, verified proof, the single CTA. It wins over everything.
  - `site-review`: reviews/critiques and ideas on request (evidence-based, impact × effort, wow ideas), plus `design-guide.md`, the design system and quality bar for every layout change.
- **The standard is "amazing and high-impact, not an ordinary landing page"**, while staying fast, honest and easy to use on a phone. For content and big changes, always offer one optional level-up idea with its feasibility (impact, effort, speed cost, what's needed from him).
- Professional playbooks (design direction, anti-slop, conversion copy, polish) are vendored read-only in `.claude/vendor/`. Read the one-page `DIGEST.md`, not the full files, and never run their scripts. Big changes go words first (a copy deck he approves), then design, then a polish pass. Keep reads lean: his plan has usage limits.
- Before showing him anything: `python3 tools/check.py` must report 0 errors.
- **Always end your reply with the full preview link** (`https://deploy-preview-<N>--mbaservices.netlify.app`) after making a change. He should never have to look for it anywhere else.
- **Always ask before deploying** ("Shall I put this live now?") and wait for a clear yes to *that* change after he's seen its preview. Never push or merge to `master` without it.
- Keep it plain HTML/CSS/JS with the tiny Python build. Don't add frameworks, npm packages, trackers or third-party widgets unless he approves a plan that explains the trade-off.
