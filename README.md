# Modular MBA: landing page

Landing page for the Modular MBA (100% online, 12 months, pay per module), in Bahasa Melayu and English.

**Live:** https://mbaservices.netlify.app

## How to make changes
**Non-technical owners:** see **[HANDOVER.md](HANDOVER.md)**. You ask Claude (Claude Desktop → Code tab), check the preview link, and say "deploy".

Under the hood, Claude follows the `website-editor` skill in [`.claude/skills/website-editor/`](.claude/skills/website-editor/SKILL.md).

## What's in this repo

```
site/                 The website. Everything here is published as-is.
  index.html          The whole page: content, CSS and JS in one file
  graduan/            Graduate photos and proof images
  *.jpg, *.mp4        Team/lecturer photos, social preview, video + cover
netlify.toml          Netlify settings: publish site/, no build, headers
CLAUDE.md             Project rules Claude reads at the start of every session
.claude/              Claude's skill (website-editor), page map, checker, guardrails
HANDOVER.md           Setup + everyday guide for the owner
```

- **No build step, no dependencies.** It's plain HTML/CSS/JS. BM/EN switching is done with paired `<span lang="en">` / `<span lang="ms">` elements and a little JS.
- **Enquiry form**: opens WhatsApp with a pre-filled message and also saves a copy in Netlify Forms (`mba-enquiry`).

## Deploys
- Every pull request gets a Netlify **Deploy Preview** (`deploy-preview-<N>--mbaservices.netlify.app`).
- Merging into `master` publishes to the live site automatically.
- `master` is protected: changes go in through pull requests only.
- Roll back: revert the PR (say "undo the last change" to Claude), or in Netlify → Deploys → *Publish deploy* on an older deploy.

## Working on it locally (developers)
```bash
python3 -m http.server 8000 -d site                  # open http://localhost:8000
python3 .claude/skills/website-editor/check_site.py  # pre-PR checks
```
The form only saves to Netlify Forms on a real Netlify deploy (preview or live). Locally it just opens WhatsApp.

## History
Earlier versions of this site were a Nuxt 2 + Tailwind template (by rsurya99 / irvanmoses); that code is in the git history before the `replace-static-site` change.
