---
name: leads
description: The morning job. Cleans up the tracker, finds new roles from job alert emails, company job feeds, job boards and web search, adds them scored, and sends the summary. Use for "find new roles", "run my morning scan" or the scheduled run.
---

If `my-setup.md` says the scan runs in the cloud, this page is only for when I ask for a scan in chat. If today's summary has already gone out, tell me
before scanning again.

Read `recruiting/automation/my-setup.md` and `recruiting/automation/README.md` first: the tracker, the cleanup and the safety rules. Skip any
step whose permission is "no". If a step fails, carry on and say so in the summary. Never report a step you didn't do.

**In a scheduled run nobody is there to click Allow, and one waiting prompt stops everything after it.** So:
- One command per call, run from this folder. No `cd`, `&&`, `;`, loops, pipes, `>` or heredocs.
- Read and make files with the Read and Write tools, not `cat`, `cp` or `echo`. Run Python only as `python3 -I [script] [arguments]` (or the Python
  command in `my-setup.md`). For a check of your own, save the script in the scratchpad with the Write tool first.
- Do the work that needs no browser first. If a browser step is refused, times out or gets no answer, don't repeat it: note it and go on.
- Never look for a way around a permission. In the summary, name exactly what asked, so I can decide whether to allow it.

1. **Cleanup** as the README describes, before adding anything.

2. **Job alert emails.** Search Gmail since the last run (one day, or three on a Monday):
   `{from:linkedin.com from:indeed.com from:glassdoor.com from:wellfound.com from:f5bot.com subject:"job alert" subject:"new jobs"
   subject:"jobs for you" subject:"is hiring" subject:"job recommendation" subject:"new opening" subject:"career opportunity"}`, plus the boards in
   `extra_boards` in `config.json`. Skip newsletters, community posts and replies to applications. Open every alert, not only the newest, in full and read to the end: an alert lists
   several roles, not only the one in the subject. Write every role that could fit to a temporary JSON file as a list of
   `{"company","title","location","link","source"}`, source "LinkedIn alert", "Indeed alert" and so on. Where the alert shows how many people applied ("23 applicants", "Over 100 applicants", "Be an early applicant"), copy those words into `"applicants"`; leave it out when not shown, never guess. Where it shows a posting date, put it in `"posted"` as YYYY-MM-DD.
   **Reddit** comes in as F5Bot emails. Keep only posts from someone hiring. Company is the employer named, or
   "Not named (r/[subreddit])". Source "Reddit". Don't open reddit.com or a copy of it. No place given: list it in the summary only.

3. **Companies the scan can't read.** From Target Companies, every "Actively Hiring" one whose Notes say neither "Job feed" nor "Careers page read", or say
   "Careers page not readable", plus the 8 "Monitoring" ones with
   the oldest Last Checked Date. Search the web once for each. Keep a role only if the result is a live posting on the company's own site or
   job board. Then check each board in `extra_boards` that has no address with one search, and do one search for a different entry in `searches` each day. Add them to the same file.

   **School careers site.** If `my-setup.md` has one that Claude may read and this run is on my computer, do the jobs part of `recruiting/automation/school-careers.md` now, and its events part after
   step 8. Not signed in: say so and go on.

4. **Scan.** `python3 -I recruiting/automation/scan.py --extra [that file]`, once, with a 5-minute timeout. If the output is cut short, read the file it was saved to. Each role comes back with a ready `row` in New Leads order. Add "Reddit
   post, check the employer is real" to the Notes of Reddit roles. Check every role against the warning signs in `recruiting/automation/scam-check.md`
   that the alert or posting shows, and follow its "What to do". Mention any `feed_errors`.

5. **Duplicates.** Drop roles already in New Leads, Pipeline or Dismissed: the same link, or the same company and title.

6. **Add** the rows to New Leads and sort. Read it back and count. Only when they are there, run `scan.py --commit`.

7. **Target Companies.** Set Last Checked Date for every company checked. Change "Monitoring" to "Actively Hiring" when a matching role was
   found. Never change "Paused".
   The scan reads every company with a feed or careers page address in `companies.psv`; its output lists what it could not read in `not_read_search_by_hand`. For each company there, add "Careers page not readable [date]" to its Notes in Target Companies, so the next run searches it by name. Name those companies and boards in the summary, and suggest a better address ("add a company").

8. **Weekly Summary.** One row per Monday. Add today's count to New Leads Found.

   **To dos.** Sync, as the README's "To dos" describes.

9. **Summary.** The tracker link; the three to dos to do next, and any overdue; High roles (company, title, place, one reason or warning); counts of Medium and Low; target
   companies with new openings; companies not on the list yet; follow-ups due; kits waiting to be submitted; roles not triaged for 3 days; roles flagged as a possible scam, with the sign; how many High roles were left out for being older than `fresh_hours` (`older_high_roles_left_out`), with a few examples. End with what to
   do, in one line: open New Leads and set each new role's Status to Submit, Apply or Skip before the evening kits job (its time from `my-setup.md`),
   with my rule from `recruiting/strategy.md` if there is one. If email is allowed, send it once per day, only to the address in `my-setup.md`, after checking Sent for
   today's. No phone number, resume text or form answers in it.
