---
name: apply-kits
description: The daily kits job. For every role marked Submit or Apply in the tracker, prepares a full application kit (tailored resume, cover letter, form responses). Submit roles then go out after one yes in chat, if I allowed that; Apply roles wait for my review. Use for "prepare my applications", "submit my marked roles" or the daily scheduled run.
---

Read `recruiting/automation/my-setup.md`, `recruiting/automation/README.md`, `recruiting/automation/standard-answers.md`,
`recruiting/automation/salary.md`, `me/profile.md`, `me/facts.md`, `me/voice.md`, `recruiting/rubric.md`, `recruiting/strategy.md`, `recruiting/focus.md` and `recruiting/automation/submit.md` first. Send nothing to a company except as `submit.md` allows.

**In a scheduled run nobody is there to click Allow, and one waiting prompt stops everything after it.** So:
- One command per call, run from this folder. No `cd`, `&&`, `;`, loops, pipes, `>` or heredocs.
- Read and make files with the Read and Write tools, not `cat`, `cp` or `echo`. Run Python only as `python3 -I [script] [arguments]` (or the Python
  command in `my-setup.md`). For a check of your own, save the script in the scratchpad with the Write tool first.
- Do the work that needs no browser first. If a browser step is refused, times out or gets no answer, don't repeat it: note it and go on.
- Never look for a way around a permission. In the summary, name exactly what asked, so I can decide whether to allow it.

| Status I set | What happens |
|---|---|
| Skip | Moved to Dismissed |
| Submit | Full kit first, then sent as "Submitting" in `my-setup.md` allows, then "Applied" |
| Apply | Full kit, "Ready to Submit". I review and send it. Never send these |

1. **Cleanup** as the README describes, so every role I marked since the last run is in Pipeline.
   Then write the roles marked Submit, with their links, to `recruiting/automation/submit-queue.md`.

2. **Queue.** Pipeline rows with Stage "To Apply" and no finished kit. Leave out rows whose Next Action says "Kit being prepared in chat"
   with today's date; an older date means it was cut off, so finish it. None: sync To dos (step 4), say so and stop, no email.
   Submit roles first, then Apply. Within each: referral offered, then `recruiting/focus.md` (first wave, second, reserve), then tier, then oldest. At most the number in `my-setup.md` in one run, finishing each one, tracker included,
   before the next. Name the rest in the summary: they wait for tomorrow, or for "prepare my applications" in chat.

3. For each role, make `recruiting/kits/[firm]-[role]-[city]/` and work through this:
   a. **Posting.** Save it word for word to `posting.md` with the link and date. For Greenhouse use
      `https://boards-api.greenhouse.io/v1/boards/[board]/jobs/[id]?questions=true`, which also gives the form questions. For Workable,
      `https://apply.workable.com/api/v1/jobs/[shortcode]/form` lists them. For other sites
      open the application page in the browser, read only, to list every question with its options,
      character limit and whether it is required. For a LinkedIn or job board link, find the same role on the company's own site
      and put that link in the tracker. If the posting is closed or can't be read, say so in Next Action and go to the next role.
   b. **Scam check**, with `recruiting/automation/scam-check.md`, now that the full posting is open. Two or more signs: build nothing, and follow its "What to do".
   **Rules.** Deadline as written, language, visa, years, documents. If a rule blocks the application
      (for example fluent German required), prepare nothing more: put the reason in Next Action and the summary.
   c. **Firm file and fit map**, as `/kit` steps 3 and 4 describe. First two lines of the fit map: "Why they'd hesitate" (the best reason, and
      my proof against it) and "Way in" (a contact, or "nobody yet: find one person"). The resume and letter answer the first.
   d. **Resume.** Copy `recruiting/automation/base-resume.json` to `resume.json`. Rewrite the summary, reorder and
      reword bullets and skills so the true parts that answer this posting come first, using the posting's own words where a
      fact supports them. Every line keeps its fact tags. Nothing new unless it is in `me/facts.md`; never a WITHDRAWN fact or one
      with an open check, except wording already in the base resume. Reorder and choose, don't rewrite my history. Space
      follows what matters for this role. Bullets: action, context, result. Keep titles and dates. One page. Build:
      `python3 -I recruiting/automation/build_docs.py resume ...` and fix whatever it refuses.
   e. **Cover letter.** Follow `recruiting/cover-letter-template.md` step by step, every time. First `letter-notes.md` (top 3 needs with my
      evidence, ATS alignment), then `cover-letter.md`: date, "Dear [Company] Hiring Team,", three paragraphs, a brief closing,
      "Sincerely," and my name. 250 to 350 words, every claim tagged. Build with `letter`.
   f. **Form responses.** `form-responses.md`: every question word for word as `**Question**`, then the answer to paste, within
      its limit, with the count. Use standard answers only where approved. Open ones stay [?], listed first
      under "## Answer these yourself". Build with `answers`: this is the Word file I open while applying.
   g. **ATS check.** In `fit-map.md`, list the posting's key terms: in the resume, missing but true (add them),
      missing because I can't claim them. No hidden text, no keyword lists. Then put the true ones in `terms.txt` and run
      `python3 -I recruiting/automation/ats_check.py "[resume].pdf" "[resume].docx" terms.txt`. Fix every FAIL. It proves software can read
      the resume and finds the terms; no check can promise a company's system will rank it.
   h. **Review.** Give the `reviewer` subagent only the path of `cover-letter.md` and the kit folder, then the same for `resume.md`.
      Fix anything it finds untrue. Save its other fixes in `review.md`. Apply roles: leave them for me to approve.
      Submit roles: apply the ones that only cut, reorder or reword what my facts already support, note them in `review.md`, then build and check again.
   i. **Application folder.** Make `recruiting/applications/[firm]-[role]-[city]/record.md` with dates, link, contacts and open questions,
      status "kit ready, NOT submitted", with an empty `submitted/`.

4. **Tracker.** In Pipeline: Job Link becomes the direct application form, Application Kit the folder path, Resume Version the angle the resume
   led with, in two or three words (for example "operations lead" or "analyst"), the same words whenever the angle is the same,
   Stage "Ready to Submit", Stage Date today. Next Action for Apply: "Answer [n] questions, review, submit". For Submit, when every line of
   "Ready to send?" in `submit.md` is true: "Say yes in chat to send". When one isn't: "Needs you: [what]". If
   something blocks it, leave Stage "To Apply" and put the reason in Next Action.

   Then sync the To dos tab, as the README's "To dos" describes. Do it even when there was no kit to prepare.

5. **Send the Submit roles** as `submit.md` says. With "After my yes": in a scheduled run, send nothing, and end the run with the
   numbered list and the question. If I answer yes there, or later say "submit my marked roles", send them. Keep `submit-queue.md` up to date:
   waiting, sent, needs me.

6. **Email**, only if at least one kit was prepared or blocked, email is allowed in `my-setup.md`, and only to that address. Subject "[N] applications ready to
   submit". First, Submit roles waiting for my yes (say: open today's kits run in the Claude app and answer yes), and any already sent.
   Then Apply roles, then what needs me. Per role: company, title, application link, kit folder, questions only I can answer, the main gap. No
   attachments, no phone number, no form answers. Say that after submitting I tell Claude "Submitted [company]".

7. **Finish** with the same summary. Say an application was submitted only if its page confirmed it.
