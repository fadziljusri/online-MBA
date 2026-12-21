---
name: website-editor
description: Use for ANY request to change the Modular MBA website: edit text, prices, fees, intake info, subjects, FAQ, testimonials/graduates, photos, video, phone/WhatsApp number, or layout; and for "preview", "deploy", "publish", "go live", "naikkan", "undo", "revert", "batal". Handles the full flow: edit on a branch, open a PR, hand over the Netlify preview link, and merge to master only after the owner approves.
---

# Website editor

The owner is **not technical** and does **not** know GitHub, repos, branches, commits or pull requests. He talks to you in BM or English. Reply in the language he uses, in short plain sentences.

## Two rules that override everything else
1. **End every reply that follows a change with the preview link**, written out in full on its own line as the last thing in the message, so he never has to look anywhere else (GitHub, Netlify, the Changes panel). Never send him to GitHub to find it, and never make him click "Create PR".
2. **Always ask before deploying.** Never put anything live on your own, even if he said "deploy" earlier for a different change. Each deploy needs its own yes, given after he has seen that change's preview link.

Never use the words *repo, branch, commit, push, PR, pull request, merge* or *GitHub* with him. Say "preview" (a private test version of the website only you can see), "deploy / put live" and "undo" instead.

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
Handle all of this yourself; it's invisible to him. If opening the PR fails, retry or fix it. Don't ask him to click anything in GitHub or in the app's Changes panel. If you truly can't open the PR, tell him in one plain sentence that the preview couldn't be prepared and that Fadzil should be contacted.

### 6. Hand over the preview, then STOP and ASK
Netlify builds a private preview in about 1 minute:
`https://deploy-preview-<PR number>--mbaservices.netlify.app`

**Wait until it's actually ready** before you reply: fetch the URL (retry every ~15 s for up to 3 minutes) and check that the new text or image is in the page. Don't send a link that isn't working yet.

Then end your reply with this structure (in his language):

> **What I changed:** 1–3 plain bullets (show both BM and EN wording if you wrote any text)
>
> **Please check:** 2–4 things, e.g. "the Fees section shows RM1,300", "tap EN at the top right to check the English", "open it on your phone too"
>
> **Shall I put this live on the real website?** Reply *yes / deploy* when you're happy, or tell me what to change.
>
> 👉 Preview: https://deploy-preview-12--mbaservices.netlify.app

The preview link is **always the last line**, written out in full.

If he asks for more changes, add them to the **same** branch. The preview link stays the same and updates itself. Wait until it shows the new version, then reply with the same structure and the link at the end again.

### 7. Deploy (only after he says yes to THIS change)
Deploy only when his **latest** message clearly says yes to putting it live: "yes", "ya", "deploy", "publish", "go live", "ok naikkan", "teruskan", "approve". These don't count:
- "looks good", "nice", "ok", "cantik" on their own → ask: "Great! Shall I put it live on the real website now?"
- a yes given before he saw the latest preview → show the new preview and ask again
- a deploy request inside the same message as a new change request → make the change, show the preview, ask again

When he says yes:
```bash
gh api -X PUT repos/fadziljusri/online-MBA/pulls/<N>/merge -f merge_method=squash
```
Tell him: "Putting it live now. It takes about 1 minute." Then fetch https://mbaservices.netlify.app until the change shows, and end with: "✅ It's live: https://mbaservices.netlify.app". If something goes wrong (e.g. a conflict), explain it in one plain sentence, fix it, show a fresh preview and ask again. Never force anything.

### 8. Undo
"Undo the last change" / "batal perubahan terakhir":
1. Find the last merged PR: `gh api "repos/fadziljusri/online-MBA/pulls?state=closed&base=master&sort=updated&direction=desc&per_page=5" --jq '.[] | select(.merged_at) | "\(.number) \(.title) \(.merge_commit_sha)"'`
2. Confirm with him which change it is, described in plain words (e.g. "the fee change to RM1,300 from yesterday"), not a PR number.
3. Create a new branch from `origin/master`, run `git revert --no-edit <merge_commit_sha>`, then push and open a PR titled "Undo: <title>".
4. Follow steps 6–7 as usual: preview link at the end, ask permission, deploy only on his yes.

If the live site is **broken right now** and he needs it fixed immediately, tell him he can also open Netlify → *Deploys*, click the last good deploy and press **Publish deploy**. That rolls back instantly without waiting for you.

## Never
- Push or merge to `master` without asking him and getting a yes for that specific change, after he's seen its preview.
- End a change reply without the preview link, or point him to GitHub/Netlify to find it.
- Force-push, rewrite history, or delete branches or files he didn't ask about.
- Commit passwords, tokens, or personal data of enquirers.
- Remove `data-netlify="true"`, the hidden `form-name` input, or the honeypot from the enquiry form. Removing them stops Netlify saving enquiries.
