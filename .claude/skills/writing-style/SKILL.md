---
name: writing-style
description: Use whenever you write, rewrite, translate or review ANY visible text on the Modular MBA website (headlines, testimonials, FAQ, fees, buttons, page titles, meta descriptions, WhatsApp messages), in Bahasa Melayu or English. Keeps the copy human, specific and honest (no AI-sounding "slop", no hype, no claims that can't be backed up), and keeps BM and EN saying the same facts.
---

# Writing style: sound like a real person, not a brochure

The ideal visitor, proof points and single call to action are defined in `.claude/skills/brand-guidelines/SKILL.md`; extra anti-AI-tell rules are in section A of `.claude/vendor/DIGEST.md`.

**Who reads this site:** working Malaysian adults, often 30+, many without a degree, thinking about an MBA for promotion, a career change, or a qualification they missed out on. They're careful with money, they've seen plenty of education scams and hard selling, and most read on their phones in BM.

**Who is talking:** Dr. Faizal's team: people who have personally guided real students to graduation. Warm, direct, practical. Like a senior colleague explaining the options over teh tarik, not a marketing agency.

**The job of every sentence:** help the visitor (1) understand exactly what they get, (2) trust that it's real, (3) see whether they qualify, (4) message on WhatsApp. If a sentence doesn't do one of these, cut it.

## The rules

1. **Specific beats impressive.** Numbers, names, dates, real steps. "RM1,250 per module, 12 modules, intake on the second Saturday of every month" beats "affordable and flexible". Portability test: if the sentence could sit on any other college's website unchanged, rewrite it with a fact only this programme has, or delete it.
2. **Plain words, short sentences.** One idea per sentence. Write how people talk. Use the verb: "decide", not "make a decision"; "can", not "has the ability to".
3. **Show, don't announce.** Don't tell the reader something is amazing, important or life-changing. Give the fact (MQA register number, Peter's Best Student Award, Prakash's appeal letter) and let them judge.
4. **Honest claims only** (this is education marketing; trust is everything):
   - Never promise results: no "guaranteed pass/graduation/promotion", no "dijamin lulus".
   - Accreditation claims must match the MQA register: *Master of Business Administration, Universiti Geomatika Malaysia, MQF Level 7, MQA/FA10022, open and distance learning.* Don't upgrade it ("top", "No. 1", "best in Malaysia").
   - Eligibility must be stated with its conditions: APEL = age 30+, 5 years' work experience, STPM/diploma/DKM/matriculation or equivalent. Never imply "anyone can join".
   - No hidden costs. A headline may show just the per-module fee, but wherever cost is explained (fees section, FAQ, any new page about fees) show the per-module fee **and** the RM1,000 registration fee **and** the total. EPF withdrawal is always "subject to EPF approval".
   - Every factual claim needs a source he can point to (e.g. "recognised by JPA": which JPA list or letter?). If you're not sure a claim is backed, ask him before keeping or adding it.
   - No fake urgency ("limited seats", "last chance", "harga naik esok") unless he confirms it's true and says when it ends.
   - **Testimonials:** quote what the graduate actually said. Light grammar fixes only, never add praise they didn't give, never invent a testimonial or a name. The translation of a quote must keep its meaning and tone (casual stays casual).
5. **Natural Malaysian BM.** The BM page is the main page. Write the BM the audience speaks and reads on WhatsApp: correct, clear, friendly. Words people really use are fine (MBA, APEL, intake, assignment, online/dalam talian). Avoid stiff textbook or government-letter BM ("adalah dimaklumkan bahawa", "sesungguhnya"), and avoid literal translation from English.
6. **Adapt, don't translate word for word.** BM and EN must carry the **same facts**, but each should read as if written in that language first. Keep both about the same length so the layout holds.
7. **Address the reader as "anda" / "you".** Use "saya" only where Dr. Faizal or Dr. Syed speaks personally (e.g. the "5 sebab" video section).
8. **Buttons say what happens:** "Semak kelayakan saya" / "Check if I qualify", "Teruskan di WhatsApp". Never "Klik di sini" / "Click here" / "Submit" / "Learn more".

## Patterns to cut (both languages)
`.claude/skills/brand-guidelines/banned-phrases.txt` (the one list for the repo) is checked automatically by `python3 tools/check.py`. Beyond single words, cut these shapes:
- **Binary contrasts:** "It's not just X, it's Y" / "Bukan sekadar X, tetapi Y". Say Y.
- **Hype openers:** "In today's fast-paced world…" / "Dalam dunia yang serba pantas…" / "Era globalisasi ini…". Start with the point.
- **Faux-insight setups:** "What most people don't know…" / "Ramai yang tidak tahu…". Just state the fact.
- **Colon reveals for drama:** "The best part: it's online." Write a normal sentence.
- **Puffery:** "plays a vital role", "a testament to", "memainkan peranan penting", "tidak dapat dinafikan". State the fact.
- **Weasel sources:** "experts agree", "studies show", "ramai mengakui". Name the source or drop it.
- **Triplets and stacked adjectives:** "flexible, affordable and world-class". Keep the one that's proven, with its proof.
- **Dramatic fragments and mic-drop endings:** "Your future. Your MBA. Your way." / "Masa depan anda bermula di sini." Cut them; end on the concrete next step (WhatsApp).
- **Formatting slop:** emoji in headings or lists, random **bold** mid-sentence, exclamation marks!!!, ALL CAPS.
- **Em dashes (—):** none in site copy. Use a full stop, comma or colon.
- **Hype words:** unlock, elevate, empower, journey/perjalanan, transform/transformasi, seamless, world-class, cutting-edge, impian/dream (as filler), peluang keemasan, jom.

## How to work
1. Before writing, say in one line what this text must make the visitor know or do.
2. Write BM and EN. Draft the BM first when the request came in BM.
3. Read both aloud in your head. Would Dr. Faizal say this to a prospective student on the phone? If not, rewrite.
4. Run `python3 tools/check.py` and fix every writing warning you caused.
5. In your summary to the owner, show the new text in both languages so he can check the wording. He knows his students' language best.

## Examples

| ✗ Slop | ✓ Specific |
|---|---|
| Unlock your potential with our world-class, flexible MBA journey! | Finish your MBA in 12 months while working full-time. One module a month, fully online. |
| Bukan sekadar MBA biasa, tetapi satu transformasi kerjaya! | MBA diiktiraf MQA. Satu modul sebulan, 100% dalam talian, tamat dalam 12 bulan. |
| Dijamin lulus dengan bimbingan pakar terbaik di Malaysia. | Kami bimbing anda sampai tamat: peringatan tarikh assignment, kelas dirakam, dan penyelia untuk Final Year Paper Project. |
| Limited seats! Register now before it's too late! | A new intake starts every month, on the second Saturday. |
| Tempat terhad! Daftar sekarang juga! | Intake baharu setiap bulan, pada Sabtu kedua. |
| Affordable fees to suit every budget. | RM1,250 per module plus a one-time RM1,000 registration fee: RM16,000 in total. EPF withdrawal available, subject to EPF approval. |
