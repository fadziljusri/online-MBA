# Modular MBA landing page

- The website is one static page: `site/index.html` plus images and a video in `site/`. There is no build step and no framework. Netlify publishes `site/` from `master` (see `netlify.toml`). Live: https://mbaservices.netlify.app
- The person asking for changes is the site owner. He is **not technical**. Reply in his language (BM or English), in short plain sentences, with no jargon.
- For **any** change, preview, deploy or undo request, use the `website-editor` skill (`.claude/skills/website-editor/`). It covers the full flow: branch → edit → check → PR → preview link → wait for approval → merge.
- Never push or merge to `master` without his explicit "deploy" / "go live" for that change.
- The site is bilingual: every visible text exists in EN and BM (`lang="en"` / `lang="ms"` pairs). BM is the default.
- Keep it plain HTML/CSS/JS. Don't add frameworks, build tools, npm packages or trackers unless he explicitly asks and understands the trade-off.
