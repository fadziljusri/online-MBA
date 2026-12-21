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
4. **Netlify**: on https://app.netlify.com → team → *Members* → **Invite**, using his email. This lets him see enquiries and deploys. Then check under the `mbaservices` site:
   - *Site configuration → Build & deploy → Branches and deploy contexts*: **Deploy Previews: Any pull request** is on.
   - *Forms*: form detection is **enabled**. Enquiries from the "Check if you qualify" form appear here under `mba-enquiry`.
   - Optional: *Forms → Form notifications* → add an email notification so each enquiry is also emailed to him.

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

Claude will:
1. make the change in **both English and BM**. If you only gave one language, it writes the other and shows it to you to check.
2. run its safety checks.
3. reply with a short list of what to look at, and **at the end of its message, a preview link** like `https://deploy-preview-12--mbaservices.netlify.app`. Just click it; you don't need to open GitHub or Netlify.
4. ask you: **"Shall I put this live?"** It never puts anything live without asking you first.

### Reviewing
- Open the preview link on your computer **and** your phone.
- Use the **EN / BM** switch at the top right to check both languages.
- Not happy? Just reply, e.g. "make the quote shorter" or "wrong photo". Claude updates the same preview link.

### Putting it live
When the preview looks right and Claude asks "Shall I put this live?", reply **"yes"** (or "deploy" / "ok naikkan"). It's live at https://mbaservices.netlify.app in about a minute. Claude confirms when it's done.

Nothing goes live until you say so.

### Undoing a change
- Say **"undo the last change"** (or "batal perubahan terakhir"). You'll get a preview of the site without that change. Say "deploy" to make it live.
- **Emergency** (site looks broken right now): open https://app.netlify.com → *mbaservices* → **Deploys** → click the last deploy that was fine → **Publish deploy**. The old version is back instantly.

### Where are the enquiries?
https://app.netlify.com → *mbaservices* → **Forms** → *mba-enquiry*. Each person who filled in the form is listed there, even if they never pressed send in WhatsApp.

## Tips
- One topic per session keeps things tidy, for example "change fees" in one session and "add graduate" in another.
- Photos: portrait photos look best (taller than wide). Claude resizes them where it can.
- If Claude asks a question, it needs the answer to do the job right, so reply before it continues.
- If anything is confusing, ask Claude "explain what you just did in simple words".
