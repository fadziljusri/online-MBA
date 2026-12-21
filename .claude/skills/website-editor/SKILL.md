---
name: website-editor
description: Use for ANY request to change the Modular MBA website: edit text, prices, fees, intake info, subjects, FAQ, testimonials/graduates, photos, video, phone/WhatsApp number, or layout; and for "preview", "deploy", "publish", "go live", "naikkan", "undo", "revert", "batal". Handles the full flow: edit on a branch, open a PR, hand over the Netlify preview link, and merge to master only after the owner approves.
---

# Website editor

The owner is **not technical**. He talks to you in BM or English. Reply in the language he uses, in short plain sentences. Don't use jargon. If you must mention a technical step, say what it means for him ("I've prepared a preview link", not "I pushed a branch and opened PR #12").

The whole site is one file: `site/index.html`, plus images and a video in `site/`. There is no build step. Netlify publishes `site/` from the `master` branch. Read `reference.md` (next to this file) before editing: it maps every section and lists the places where repeated facts (price, phone number) live.

Repo: `fadziljusri/online-MBA` · Live: https://mbaservices.netlify.app · Netlify site name: `mbaservices`

## The flow (always follow, in order)

### 1. Understand
Restate the request in one sentence. Ask a question only when you can't act without the answer, for example "what's the new price?" or "which graduate?". If he gives text in one language only, write the other version yourself and show both to him in your summary for checking.

### 2. Branch
Never commit to `master`.
- In a cloud session you are usually already on a fresh branch (e.g. `claude/...`), so use it.
- Otherwise: `git fetch origin && git switch -c change/<short-slug> origin/master`.

### 3. Edit
Follow the rules in `reference.md`. The main ones:
- **Both languages, always.** Every visible text is a pair: `<span lang="en">…</span><span lang="ms">…</span>`. Change both. BM is the default language visitors see.
- **Repeated facts change everywhere.** Price, fees, the phone number and intake day each appear in several places. Use the checklist in `reference.md`.
- **Images:** put them in `site/` (or `site/graduan/` for graduates), name them in lowercase with dashes, and keep them under ~300 KB. If you can resize, go to about 640×800 for portraits (`sips -Z 800 file.jpg` on Mac, or Python Pillow if it's available). Always set `width`, `height` and `loading="lazy"`. If a file is **replaced under the same name**, bump its `?v=N` in the HTML (add `?v=2` if there's none) so visitors don't see the old cached image.
- If he attached an image in the chat, save it into the repo at the right path before you reference it.
- Change only what was asked. Don't restyle, reword or "improve" other parts on your own. Suggest improvements in your reply instead.
- Don't add frameworks, build tools, analytics or trackers, or new third-party scripts. Don't touch `netlify.toml` or `.claude/` unless he asks.

### 4. Self-check (must pass)
```bash
python3 .claude/skills/website-editor/check_site.py
```
Fix every `ERROR`. Mention any `WARNING` to him in plain words. Then read `git diff` once more and make sure it contains only the requested change.

### 5. Commit, push, open a PR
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
If `gh` isn't available, tell him to click **Create PR** in the Claude app.

### 6. Hand over the preview, then STOP
Netlify builds a private preview in about 1 minute:
`https://deploy-preview-<PR number>--mbaservices.netlify.app`

You can confirm it's ready by fetching it, or with `gh api repos/fadziljusri/online-MBA/commits/<sha>/status`. Send him:
- the preview link
- 2–4 things to check, e.g. "the Fees section shows RM1,300", "switch to EN at the top right and check the English text", "check it on your phone too"
- "When you're happy, just say **deploy**. If not, tell me what to change."

**Do not merge until he explicitly approves.** Approval words: "deploy", "publish", "go live", "ok naikkan", "teruskan", "approve". "Looks good" on its own is **not** approval to deploy. Ask "Shall I put it live now?"

If he asks for more changes, commit them to the **same branch**. The same PR and preview link update automatically, so send the link again.

### 7. Deploy (only after approval)
```bash
gh api -X PUT repos/fadziljusri/online-MBA/pulls/<N>/merge -f merge_method=squash
```
Tell him: "It's going live now. It takes about 1 minute." Then check https://mbaservices.netlify.app shows the change (fetch it and look for the new text) and confirm. If the merge fails (e.g. a conflict), explain simply and fix it on the branch; never force anything.

### 8. Undo
"Undo the last change" / "batal perubahan terakhir":
1. Find the last merged PR: `gh api "repos/fadziljusri/online-MBA/pulls?state=closed&base=master&sort=updated&direction=desc&per_page=5" --jq '.[] | select(.merged_at) | "\(.number) \(.title) \(.merge_commit_sha)"'`
2. Confirm with him which change it is (by its title).
3. Create a new branch from `origin/master`, run `git revert --no-edit <merge_commit_sha>`, then push and open a PR titled "Undo: <title>".
4. Follow steps 6–7 as usual: preview link, wait for approval, then deploy.

If the live site is **broken right now** and he needs it fixed immediately, tell him he can also open Netlify → *Deploys*, click the last good deploy and press **Publish deploy**. That rolls back instantly without waiting for you.

## Never
- Push or merge to `master` without his explicit approval for that specific change.
- Force-push, rewrite history, or delete branches or files he didn't ask about.
- Commit passwords, tokens, or personal data of enquirers.
- Remove `data-netlify="true"`, the hidden `form-name` input, or the honeypot from the enquiry form. Removing them stops Netlify saving enquiries.
