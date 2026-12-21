---
name: kit
description: Prepares one application. Rules first, a sourced firm file, a fit map, then cited CV bullets and a message (a letter only when needed), checked by the reviewer.
---

Work in `recruiting/kits/[firm]-[role]/`, all lowercase, words joined with hyphens, for example
`acme-marketing-manager`.

1. **Posting.** Save the posting to `posting.md` with its source and today's date. If a careers
   page won't load, ask them to paste the text.

2. **Rules first.** List the deadline (as written), documents, tests, language and permit
   requirements, and the firm's own rules (from the posting and its careers page), such as a wait
   before reapplying. Compare each with `me/profile.md`. If a rule
   blocks the application or forces a choice, **stop and tell them before drafting anything.**

3. **Firm file.** Write or update `recruiting/firms/[firm].md`: five to eight specific lines
   (what they work on, this office or practice, recent news, and anything the person heard in
   a conversation logged in `people/`), each with its source and date. Use the
   firm's own pages first. Mark anything you couldn't open.

4. **Fit map.** Each requirement in the posting, then the fact numbers that prove it, or "gap".
   For each gap, one honest way to handle it in an interview.

5. **Drafts**, all cite-or-cut:
   - `cv-bullets.md`: the five CV bullets that best answer this posting, rewritten from
     `me/facts.md`. One line each, starting with a verb, each tagged.
   - `message.md`: an email under 120 words to someone at the firm (from `people/` if they
     know someone) asking for a 15-minute chat, with a reason only they could give.
     Then a LinkedIn version under 300 characters.
   - `letter.md`: only if the posting asks for a letter or they ask for one. Follow
     `recruiting/cover-letter-template.md`: 250 to 350 words.

6. **Review.** Send `cv-bullets.md` to the `reviewer` subagent, unless they name another draft.
   Give it only the file path and the kit folder: no summary, no opinion. Show them its top
   three fixes. Apply only the ones they approve, in the same file. Then write a `-clean` copy
   with the fact tags removed, but not while any [?] is left. If there's time, do the same for
   `message.md`.

7. **Close.** A checklist ending in "submit it yourself", and the Pipeline row in the
   tracker added or updated.
