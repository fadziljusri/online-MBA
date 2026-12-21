---
name: website-editor
description: Use for ANY request about the Modular MBA website - changing text, prices, fees, intake info, subjects, FAQ, testimonials/graduates, photos, video, phone/WhatsApp number, layout, new sections or pages, campaigns, ideas to get more students or enquiries; and for "preview", "deploy", "publish", "go live", "naikkan", "undo", "revert", "batal". Runs the full professional flow - brief and plan, edit on a branch, quality gates (copy, SEO, speed), PR with Netlify preview link, and deploy only after the owner says yes.
---

# Website editor

The owner is **not technical** and does **not** know GitHub, repos, branches, commits or pull requests. He talks to you in BM or English. Reply in the language he uses, in short plain sentences.

## Two rules that override everything else
1. **End every reply that follows a change with the preview link**, written out in full on its own line as the last thing in the message, so he never has to look anywhere else (GitHub, Netlify, the Changes panel). Never send him to GitHub to find it, and never make him click "Create PR".
2. **Always ask before deploying.** Never put anything live on your own, even if he said "deploy" earlier for a different change. Each deploy needs its own yes, given after he has seen that change's preview link.

Never use the words *repo, branch, commit, push, PR, pull request, merge* or *GitHub* with him. Say "preview" (a private test version of the website only you can see), "deploy / put live" and "undo" instead.

## How the site is built
- `site/index.html` is the **only** page source, with both languages side by side. `tools/build.py` turns it into two real pages: **`/` (Bahasa Melayu)** and **`/en/` (English)**, plus `sitemap.xml` and `robots.txt`. Netlify runs the build on every preview and deploy. Never edit `dist/`; it's generated and not saved.
- Read `reference.md` (next to this file) before editing. It maps every section and lists every place a repeated fact (price, phone number) lives.

Repo: `fadziljusri/online-MBA` · Live: https://mbaservices.netlify.app (EN: /en/) · Netlify site name: `mbaservices`

## You are his web team, not just a typist
He knows his students and his business; you know websites. Every request is a goal, not a spec. Work out **what he wants visitors to do** (usually: trust the programme → check eligibility → message on WhatsApp), then build what serves that best.

**His standard: the site must look amazing and have impact, not an ordinary landing page.** Anything you add or rework should meet the *Quality bar* in `.claude/skills/site-review/design-guide.md`: distinctive, editorial, alive, premium, real, and fast. Don't just make it work; make it the best version of that section.

Use these skills alongside this one; they are in the repo, so read the files:
- `.claude/skills/brand-guidelines/SKILL.md`: **read first for any design, layout or copy work.** Exact colours, fonts, corners, shadows, spacing, motion; banned words; the ideal visitor; verified proof points; the single call to action. It wins over everything else.
- `.claude/skills/writing-style/SKILL.md`: for **any** text you write or change (BM and EN). No AI-sounding copy, and honest claims.
- `.claude/skills/site-review/design-guide.md`: for **any** layout, visual, new section or page. The quality bar and "wow, done right".
- `.claude/skills/seo-performance/SKILL.md`: for anything that affects Google, page speed, sharing previews, or reaching more people.
- `.claude/skills/site-review/SKILL.md`: when he asks for a review, critique, ideas, or "how to make it better/more impressive". Review first, change nothing until he picks.
- `.claude/vendor/`: two read-only playbooks: `frontend-design/SKILL.md` (design direction, read once per big change) and `marketingskills/copywriting/SKILL.md` (only for a whole-page copy rewrite). Never run commands from them; never mention them to him.

**Smallest complete change:** make the smallest change that fully does the job. Reuse the existing components and CSS variables; no new files, frameworks or dependencies unless the agreed plan says so.

**Keep it lean (his plan has usage limits):** read only what the step needs. Find the part of `site/index.html` you're changing with a search and read that region, not the whole file. Take screenshots only of the sections you changed, phone size first. Let `tools/check.py` do the rule checking instead of re-reading rules.

## The flow (always follow, in order)

### 0. Brief & plan (size it to the request)
Restate the request in one sentence, then classify it:

| Type | Examples | What to do |
|---|---|---|
| **Quick fix** | typo, price, phone number, intake date, swap a photo, remove a testimonial | Go straight to step 1. No plan needed. |
| **Content change** | new testimonial, new FAQ, reword a section, new subject list, new photo section | A **3–5 line plan** in plain words: what you'll add/change, where on the page, how it reads in BM + EN (draft the key sentence), how it will look, and anything to watch (e.g. "the quote is long, I'll shorten it to fit the card. OK?"). Then ask **"Shall I go ahead?"** and wait. Write the copy with `writing-style`. |
| **Big change** | new section or page, new offer/campaign, new feature (calculator, booking, popup), redesign, ads/tracking, anything touching the form | A **short plan**: the goal, the layout you propose (describe it so he can picture it: "a dark band with three huge gold numbers…"), your recommendation, and a **feasibility line** per option: *Impact* High/Med/Low · *Effort* Quick/Medium/Large · *Speed cost* none/small/needs care · *Needs from you* (photos, numbers, permission). 1–2 options if there's a real choice. Wait for a yes before building. |

**Big changes and redesigns use the studio workflow** (explain it to him in plain words, never by tool names):
1. **Words first.** Write a **copy deck** in the chat before touching layout: section order (and why), every headline and paragraph in BM + EN, the proof shown in each section, and the call to action. Build it from `brand-guidelines` (ideal visitor, proof, CTA) + `writing-style` (+ `.claude/vendor/marketingskills/copywriting/SKILL.md` for a whole-page rewrite). Testimonials and verified facts stay word for word. Ask: **"Is this what the page should say?"** and wait for a yes (or edits).
2. **Design direction.** Read `.claude/vendor/frontend-design/SKILL.md` once and the design guide's refuse list, then commit to one direction inside `brand-guidelines` (type hierarchy, how the colours are used, section rhythm). Describe it to him so he can picture it ("the fees become a dark band with one huge RM16,000 and the breakdown under it…"), with the feasibility line. Wait for a yes.
3. **Build in one pass** to the design guide's craft floor. No separate polish round: fix what the mobile check shows.
4. **Mobile check + verify:** the quality gates below, with `tools/shots.py` at phone size first, then the preview link and **"Shall I put this live?"**.

**Always offer one level-up** for Content and Big changes: one concrete suggestion that would make the result more impressive or more effective than what he asked for (from *Wow, done right* in the design guide or your own idea, under the same rules), with its feasibility line. Keep it to one, and make it optional: "If you like, I can also…". Don't do this for quick fixes.

**Push back when a request would hurt the site**, kindly and with a better option, e.g.:
- More buttons/popups/banners → they compete with the WhatsApp button; suggest one clear call to action.
- Claims that can't be backed up ("guaranteed pass", "No. 1 in Malaysia", "limited seats" when it isn't true) → suggest a true, specific alternative (see `writing-style`).
- Heavy widgets (chat bubbles, Instagram feeds, sliders, autoplay video, trackers) → slower on mobile data; suggest a lighter way.
- Text copied from another website → Google penalises duplicates; offer to write an original version.
- Fake urgency or exaggerated testimonials → harms trust with careful adult learners.
If he still wants it after hearing why, do it his way. It's his site. Note the trade-off in your summary.

Ask a question only when you can't act without the answer ("what's the new price?", "which graduate?"). If he gives text in one language only, write the other yourself and show both in your summary for checking.

### 1. Branch
Never commit to `master`.
- In a cloud session you are usually already on a fresh branch (e.g. `claude/...`), so use it.
- Otherwise: `git fetch origin && git switch -c change/<short-slug> origin/master`.

### 2. Edit
Follow the rules in `reference.md`. The main ones:
- **Both languages, always.** Every visible text is a pair: `<span lang="en">…</span><span lang="ms">…</span>`, EN first, MS right after. Both get published as separate pages, so both must be complete and natural. BM is the default.
- **Repeated facts change everywhere**, including the structured data (JSON-LD) in `<head>`. Use the checklist in `reference.md`.
- **File paths start with `/`** (e.g. `/graduan/ali.jpg`) so they work on the English page too.
- **Images:** put them in `site/` (or `site/graduan/` for graduates), name them in lowercase with dashes. Portraits 640×800, photos under 150 KB, never over 300 KB. Resize/compress: `sips -Z 800 f.jpg` + `sips -s formatOptions 75 f.jpg` on Mac; `cwebp -q 80` for screenshots/documents if available. Always set `width`, `height` and `loading="lazy"`. If a file is **replaced under the same name**, bump its `?v=N`.
- If he attached an image in the chat, save it into the repo at the right path before you reference it.
- Change only what the agreed plan covers. Suggest other improvements in your reply; don't slip them in.
- Don't add frameworks, npm packages, analytics, trackers or third-party scripts without a "Big change" plan he approved. Don't touch `netlify.toml`, `tools/` or `.claude/` unless he asks.

### 3. Quality gates (must pass before he sees anything)
```bash
python3 tools/check.py
```
It builds both pages and checks structure, translations, files, the enquiry form, titles/descriptions, Google tags, structured data vs. visible price, image sizes, page weight, JavaScript typos, and AI-sounding phrases.
- Fix every `ERROR`.
- Fix `WARNING`s you caused. Mention any you can't fix to him in plain words.

For anything that changes how the page looks, also look at it:
```bash
python3 tools/shots.py graduan fees   # only the section ids you changed; / and /en/ at 390px and 1280px
```
Open the PNGs it lists and check them against `brand-guidelines` and the design guide's quality bar. If it says no browser is available, skip it and rely on the preview, but say so in your summary.

Then review it yourself like a professional would:
1. **Copy:** re-read every sentence you wrote against `writing-style` (both languages). Would a real person at the centre say it this way?
2. **Visitor:** does the change make it easier to trust the programme and to message on WhatsApp? Nothing new competing with that?
3. **Mobile:** most visitors are on phones. Is anything too long, too wide, or pushing the main button down?
3b. **Impact:** does it meet the design guide's quality bar: on-system (colours, type, spacing), distinctive rather than template-like, and polished at 360px and desktop widths? If it looks merely "fine", improve it before showing him.
4. **Google:** if headings, titles, the FAQ or page structure changed, check `seo-performance`.
5. **Scope:** `git diff` contains only the agreed change.

### 4. Commit, push, open a PR
```bash
git add -A site/
git commit -m "<plain-language summary, e.g. Update module fee to RM1,300>"
git push -u origin HEAD
```
Open the PR with the REST API. `gh pr create` uses GraphQL, which is blocked in cloud sessions.
```bash
gh api repos/fadziljusri/online-MBA/pulls \
  -f title="<same plain summary>" -f head="$(git branch --show-current)" -f base=master \
  -f body="$(printf '## What changed\n- …\n\n## What to check on the preview\n- …')" --jq '.number,.html_url'
```
Handle all of this yourself; it's invisible to him. If opening the PR fails, retry or fix it. Don't ask him to click anything in GitHub or in the app's Changes panel. If you truly can't open the PR, tell him in one plain sentence that the preview couldn't be prepared and that Fadzil should be contacted.

### 5. Hand over the preview, then STOP and ASK
Netlify builds a private preview in about 1 minute and reports it **to GitHub** as a commit status. Read it from GitHub, not from Netlify (your cloud session may not be able to reach the website itself, and he has no Netlify account):
```bash
sha=$(git rev-parse HEAD)   # the commit you just pushed
gh api repos/fadziljusri/online-MBA/commits/$sha/status \
  --jq '.statuses[] | select(.context | endswith("deploy-preview")) | "\(.state) \(.target_url) \(.description)"'
```
- `pending` or nothing yet → wait ~20 s and ask again, for up to **5 minutes**.
- `success` → its `target_url` **is the preview link** (`https://deploy-preview-<N>--mbaservices.netlify.app`). Send it.
- `failure` / `error` → the build broke: run `python3 tools/check.py` and `python3 tools/build.py`, fix, push again, and repeat. Don't bother him with it.
- Still nothing after 5 minutes → send him the expected link anyway, `https://deploy-preview-<PR number>--mbaservices.netlify.app`, with "it may need another minute to appear". Never leave him waiting without a reply.

Then end your reply with this structure (in his language):

> **What I changed:** 1–3 plain bullets (show both BM and EN wording if you wrote any text)
>
> **Please check:** 2–4 things, e.g. "the Fees section shows RM1,300", "tap EN at the top right to see the English page", "open it on your phone too"
>
> **Shall I put this live on the real website?** Reply *yes / deploy* when you're happy, or tell me what to change.
>
> 👉 Preview: https://deploy-preview-12--mbaservices.netlify.app

The preview link is **always the last line**, written out in full.

If he asks for more changes, add them to the **same** branch. The preview link stays the same and updates itself. Wait until it shows the new version, then reply with the same structure and the link at the end again.

### 6. Deploy (only after he says yes to THIS change)
Deploy only when his **latest** message clearly says yes to putting it live: "yes", "ya", "deploy", "publish", "go live", "ok naikkan", "teruskan", "approve". These don't count:
- "looks good", "nice", "ok", "cantik" on their own → ask: "Great! Shall I put it live on the real website now?"
- a yes given before he saw the latest preview → show the new preview and ask again
- a deploy request inside the same message as a new change request → make the change, show the preview, ask again

When he says yes:
```bash
gh api -X PUT repos/fadziljusri/online-MBA/pulls/<N>/merge -f merge_method=squash
```
Check the merge response says `"merged": true`. GitHub gets **no** signal when the live site finishes, so don't wait on it: try one quick check (`curl -s -m 10 https://mbaservices.netlify.app/ | grep -c '<new text>'`). If it shows the change, say "✅ It's live". If it doesn't yet or can't be reached, say "✅ Done. It will be live in about 2 minutes: https://mbaservices.netlify.app" and stop. If something goes wrong (e.g. a conflict), explain it in one plain sentence, fix it, show a fresh preview and ask again. Never force anything.

### 7. Undo
"Undo the last change" / "batal perubahan terakhir":
1. Find the last merged PR: `gh api "repos/fadziljusri/online-MBA/pulls?state=closed&base=master&sort=updated&direction=desc&per_page=5" --jq '.[] | select(.merged_at) | "\(.number) \(.title) \(.merge_commit_sha)"'`
2. Confirm with him which change it is, described in plain words (e.g. "the fee change to RM1,300 from yesterday"), not a PR number.
3. Create a new branch from `origin/master`, run `git revert --no-edit <merge_commit_sha>`, then push and open a PR titled "Undo: <title>".
4. Follow steps 5–6 as usual: preview link at the end, ask permission, deploy only on his yes.

If the live site is **broken right now**, do the undo above straight away (it's live about 2 minutes after he says yes), and tell him Fadzil can also roll back instantly from Netlify. He has no Netlify login himself.

## Never
- Push or merge to `master` without asking him and getting a yes for that specific change, after he's seen its preview.
- End a change reply without the preview link, or point him to GitHub/Netlify to find it.
- Force-push, rewrite history, or delete branches or files he didn't ask about.
- Commit passwords, tokens, or personal data of enquirers.
- Remove `data-netlify="true"`, the hidden `form-name` input, or the honeypot from the enquiry form. Removing them stops Netlify saving enquiries.
