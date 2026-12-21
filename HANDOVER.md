# Handover: updating the Modular MBA website with Claude

This guide covers how to change the website by chatting with Claude, check the change on a preview link, and put it live. No coding needed.

**How it works, in one picture**

```
You ask Claude  →  Claude makes the change  →  You get a PREVIEW link  →  You say "deploy"  →  Live in ~1 minute
                                                    (only you see it)        (nothing goes live before this)
```

---

## Part A: One-time setup by Fadzil (site owner)

1. **GitHub access**: on https://github.com/fadziljusri/online-MBA → *Settings* → *Collaborators* → **Add people**, enter his GitHub username and choose **Write**. He accepts the email invite.
2. **Protect the live branch**: *Settings* → *Rules* → *Rulesets* → **New branch ruleset**:
   - Target: default branch (`master`)
   - Turn on **Require a pull request before merging**. Set required approvals to **0** so he can approve his own changes through Claude.
   - Turn on **Block force pushes** and **Restrict deletions**
   - Save as *Active*.
   Nothing can then reach the live site without going through a preview first.
3. **Claude GitHub app**: install it on the repo at https://github.com/apps/claude/installations/new and select only `online-MBA`.
4. **Netlify** (he does **not** need a Netlify account; previews are reported to GitHub and Claude reads them there). Under the `mbaservices` site, check:
   - *Site configuration → Build & deploy → Branches and deploy contexts*: **Deploy Previews: Any pull request** is on.
   - *Forms*: form detection is **enabled**. Enquiries from the "Check if you qualify" form appear here under `mba-enquiry`.
   - *Forms → Form notifications* → **add an email notification to his email address**, so every enquiry (name, phone, qualification, question, source) lands in his inbox. This is how he sees enquiries.
5. **Google Search Console** (so Google finds the site, and so he can see what people search):
   - Go to https://search.google.com/search-console → **Add property** → **URL prefix** → `https://mbaservices.netlify.app/`.
   - Choose verification method **HTML tag**, copy the `<meta name="google-site-verification" …>` line, and ask Claude (or do it yourself) to add it to the `<head>` of `site/index.html` with the normal preview → deploy flow. Then click **Verify**.
   - *Sitemaps* → submit `sitemap.xml`.
   - *Settings → Users and permissions* → **Add user** → his Google email (Full).

## Part B: One-time setup by the new owner

You need a **Claude Pro** (or higher) plan and a **GitHub account** (free) that Fadzil has invited.

1. Accept the GitHub invite email from Fadzil.
2. Install **Claude Desktop** from https://claude.ai/download (Mac or Windows) and sign in.
3. Click the **Code** tab at the top left.
4. In the row under the message box, choose **Cloud**. Claude then works on Anthropic's computers, so you don't need to install anything else.
5. When asked, **connect GitHub** and approve. Click the repository selector under the message box and choose **online-MBA**, branch **master**.
6. You're ready. Start every new request in a **new session** (new chat) with the **online-MBA** repo selected.

> If no repositories show up: open https://github.com/apps/claude/installations/new, make sure **online-MBA** is selected, and try again.

## Part C: Everyday use

### Asking for a change
Write the way you'd brief a person. BM or English both work. Examples:

- "Tukar yuran modul ke RM1,300."
- "Add a new graduate: name *Ahmad bin Ali*, quote *'…'*. Photo attached." (drag the photo into the chat)
- "Tambah soalan lazim: *Boleh bayar ansuran?* Jawapan: *…*"
- "Change the WhatsApp number to 012-345 6789."
- "Remove Rajdeep's testimonial."
- "Replace the team photo with this one." (attach it)

For anything bigger than a quick fix (a new section, a new page, an idea to get more enquiries), Claude first replies with a **short plan in plain words**, including a recommendation, and asks "Shall I go ahead?". It may also suggest a better way if your idea could slow the site down or put visitors off. You decide.

For a **redesign, a new section or a new page**, Claude works like a design studio: first it shows you **the words** (what each part of the page will say, in BM and English) for your OK, then it describes **the design** in plain words, and only then builds it and sends the preview link.

Claude will:
1. make the change in **both English and BM**. If you only gave one language, it writes the other and shows it to you to check.
2. run its checks: both languages complete, nothing broken, Google tags correct, images small enough for phones, and no hype or AI-sounding wording.
3. reply with a short list of what to look at, and **at the end of its message, a preview link** like `https://deploy-preview-12--mbaservices.netlify.app`. Just click it; you don't need to open GitHub or Netlify.
4. ask you: **"Shall I put this live?"** It never puts anything live without asking you first.

### Reviewing
- Open the preview link on your computer **and** your phone.
- Use the **EN / BM** switch at the top right to check both languages. The English page is at `/en/`.
- Not happy? Just reply, e.g. "make the quote shorter" or "wrong photo". Claude updates the same preview link.

### Putting it live
When the preview looks right and Claude asks "Shall I put this live?", reply **"yes"** (or "deploy" / "ok naikkan"). It's live at https://mbaservices.netlify.app in about a minute. Claude confirms when it's done.

Nothing goes live until you say so.

### Undoing a change
- Say **"undo the last change"** (or "batal perubahan terakhir"). You'll get a preview of the site without that change. Say "deploy" to make it live.
- **Emergency** (site looks broken right now): say "undo the last change" to Claude, or call Fadzil, who can roll back instantly in Netlify (*Deploys* → last good deploy → **Publish deploy**).

### Where are the enquiries?
In your **email**: every enquiry from the "Semak kelayakan anda" form is emailed to you (name, phone, qualification, question and where they came from), even if the person never pressed send in WhatsApp.

### Getting a review and new ideas
Ask Claude **"review my website"** or **"macam mana nak buat website ni lagi menarik?"**. It gives you:
- an honest scorecard (first impression, trust, design, mobile, speed, Google…) with what's working,
- the top 3–5 improvements ranked by impact and effort, plus 2–3 "wow" ideas, each saying what it needs from you (e.g. photos, real numbers),
- its recommendation of what to do first.
- a numbered list of **suggested changes**: what it can do right away, and what it needs from you first. Reply with the numbers you want (e.g. "1, 2, 4" or "all recommended").

Nothing changes until you pick. Then it shows you a plan, and the usual preview → "deploy?" steps follow. If it asks for phone screenshots, it's because it can't see the page the way you do.

### "How is my website doing?"
Ask Claude exactly that. It will ask you for:
1. a screenshot from **Google Search Console → Performance** (last 3 months, with the *Queries* list), and
2. roughly how many enquiry emails you got this month.
It then explains them in plain words and suggests 1–3 next steps.

### Knowing where enquiries come from
When you share the website in a Facebook post, ad, WhatsApp group or LinkedIn, ask Claude for a **tracked link**, e.g. `https://mbaservices.netlify.app/?src=facebook-jan`. Each enquiry email from that link shows `facebook-jan` as the *source*. This works for every visitor, including those who say no to Meta Pixel.

## Tips
- One topic per session keeps things tidy, for example "change fees" in one session and "add graduate" in another.
- Photos: portrait photos look best (taller than wide). Claude resizes them where it can.
- If Claude asks a question, it needs the answer to do the job right, so reply before it continues.
- If anything is confusing, ask Claude "explain what you just did in simple words".
