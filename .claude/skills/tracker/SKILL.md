---
name: tracker
description: On-demand recruiting workflows on the tracker. Use for "prepare application material for this role: [link]", "add this job", "prep me for [company]", "draft outreach for [person] at [company]", "find alumni at [company]", "update [company] to [stage]", "submitted [company]", "submit my marked roles", "what should I do now?", "I did [task]", "build my focus list", "write my pitch", "coffee chat with [person]", "weekly review", "check my system", "negotiate my offer", "what gets replies?", "is this a scam?", "check hiring signals", "find recruiters for my search" and any update I share about an application, interview, contact or recruiter reply.
---

Read `recruiting/automation/my-setup.md` and `recruiting/automation/README.md` first: the tracker, its columns and the safety rules. **Every workflow here ends with the README's To dos sync**, so my list is always current. If more than one
Pipeline row matches a company, ask which one.

## "Add a company: [name] [careers page link]", "add a job board: [name] [link]", "remove [company]", "show my companies and boards"
For anyone, with no technical words. They can paste a link, a list, or a screenshot of a list.
1. **Company.** Run `recruiting/automation/find_feeds.py "Name=link"` (or the name alone). Show the two sample jobs and ask if it's the right company.
   Ask the tier (1 is best) and target roles, or suggest them. Add one line to `companies.psv` and one row to Target Companies, with "Job feed" or
   "Careers page read" in Notes, or nothing if it couldn't be read (the morning job then searches it by name). Already there: say so and offer to update it.
2. **Job board.** Run `find_feeds.py` with the link. Ask where its jobs are if it doesn't say. Add `"Name, address, place"` to `extra_boards` in `config.json`.
   Say whether the scan reads it directly or searches it by name, and suggest switching on its email alerts.
3. **Remove.** Take the line out of `companies.psv` or `extra_boards`, and set the company to "Paused" in Target Companies. Never delete rows in Pipeline.
4. **Show.** A short table: companies by tier with how each is read (feed, careers page, searched by name), then boards (built-in ones switched on,
   and theirs).
5. **If the scan runs in the cloud** (`my-setup.md`), run `make_cloud.py`, then tell them which files changed and which new websites to add to Allowed
   domains, step by step as in `recruiting/automation/cloud-setup.md`. Until they do, the change works only on this computer.

## "Add this job" (a link, a screenshot or pasted text, from anywhere, Reddit included)
1. Take company, title, place and link from what I gave. Open the link if it's a company or job board page. For Reddit, use only
   what I pasted. Ask for anything missing.
2. Check it isn't already in New Leads, Pipeline or Dismissed. Put it in a JSON file and run `scan.py --boards --extra [file]`
   to score it, then append only that row to New Leads, with my source, and sort. If I said "apply", set Status to Apply.

## "Prepare application material for this role: [link]"
For a role I found myself. Build it now, in this chat: don't wait for the daily kits job. My sending the link means I want to
apply, so never drop it for a low match, its place or its age. Say so in one line if the fit looks weak, and carry on.
1. **Read the posting** from the link: company, title, place, deadline, years, language, visa. For a LinkedIn or board link, find the same
   role on the company's own site and use that link. If it's closed, or can't be read, say so and ask me to paste the text.
   Never open Reddit. Cut login tokens and tracking from any link (`clean` in `scan.py` shows how).
2. **Look for it in the tracker** by link, then by company and title. Two offices of one role are two roles.
   - Pipeline, already Applied or later: tell me the date and stop. Pipeline, "Ready to Submit": show me that kit and ask if I want it redone.
   - Pipeline, "To Apply": use that row.
   - New Leads or Dismissed: move that one row to Pipeline the way the README's cleanup does. Leave every other row alone.
   - Nowhere: append it to Pipeline. Notes: "Added by me, [today]" plus any rule worth knowing. Source "Added by me" (or "Recruiter: [name]" or
     "Referral: [name]" if that's how I heard), Date Found today, Sent By "Apply".
   Before building, run `recruiting/automation/scam-check.md` on the posting. Two or more signs: stop and tell me.
   The row starts as Stage "To Apply", Stage Date today, Next Action "Kit being prepared in chat, [today]", Referral from Contacts if
   someone there offered one. Read it back. If the company isn't in Target Companies, offer to add it.
3. **Build the kit** exactly as `/apply-kits` step 3 (a to i), for this role only: resume, cover letter and form responses as
   Word files, the resume and letter also as PDF, reviewer checks, application folder. Then its step 4 for the tracker.
   If a rule blocks the application, tell me before building and ask if I want it anyway.
4. **No email.** Finish here with: links to the files, the application link, the questions only I can answer, the main gap, the
   reviewer's top three fixes, and "Tell me 'submitted [company]' when it's sent". Offer to fill in the form in my browser for me to review.
Several links at once: one row and one kit each, best fit first.

## "Submit my marked roles"
Follow `recruiting/automation/submit.md`: show the list from `submit-queue.md` and the kits, ask once, then send them. If a role marked Submit has no kit yet, build
it first with `/apply-kits` step 3.

## "Prep me for [company]"
1. Read the Pipeline and Contacts rows, `recruiting/firms/[firm].md`, `people/` and the application's `record.md`.
2. Search the web for news, funding, launches and team changes from the last six months. Open the pages: each claim needs a source and date.
3. Write the brief: what they do; recent developments; how the team I'd join works; key people; ten likely questions, each
   with the fact or story of mine that answers it; three questions for me to ask; my gaps and how to handle them.
4. Save it as "[Company] interview prep" where the tracker lives: a Google Doc in the same Drive folder, or a file beside the CSVs. Leave
   out private things contacts told me, salary and visa details, and put those in `recruiting/firms/[firm].md`. Put the link in Interview Prep Link. Offer `/prep [firm]` for a mock interview.

## "Draft outreach for [person] at [company]"
1. Read `people/[name].md` and the Contacts row. Search the web for their public professional background only.
2. Follow `recruiting/outreach-drafts.md`. Draft a connection request under 300 characters and a message under 500, in the voice of `me/voice.md`, each with one real shared
   point (a school, an employer, a community, a talk: see `my-setup.md`) and one clear ask. Show the character counts. If there is no real link, say so.
3. Never send it. When I say I sent it, set Last Outreach Date, Connection Status "Pending" and a follow-up 7 days later.

## "Ask [person] for a referral"
Check "Before I ask for a referral" in `recruiting/strategy.md`. If something is missing, say what, and suggest the step before. If all is there, draft shape 3 of
`recruiting/outreach-drafts.md`. I send it.

## "Coffee chat with [person]"
Fill in `recruiting/coffee-chat.md` for them: their current role checked today, two dated facts with links, four questions, which pitch and story to use, the next step to ask for.

## "Find alumni at [company]"
1. Search "[company] [school]" for each school, then each past employer, in `my-setup.md`. Look for people in or near the teams I want.
2. Keep only people whose link to me and current company show in the result. Give the source for each. Say how many you left out.
3. Show me the list, then add it to Contacts: Connection Type "alumni", Connection Status "Not Connected", Referral Status "None".

## "Update [company] to [stage]"
Set Stage, Stage Date today, Next Action and Next Action Date, in Pipeline and in the application's `record.md`:

| Stage | Next Action | Next Action Date |
|---|---|---|
| Applied | Wait for response, follow up in 2 weeks if no reply | 14 days later |
| Recruiter Screen | Prep behavioral answers and company research | ask for the interview date |
| Technical Round | Prep technical case, review portfolio projects | ask for the date |
| Case Study | Confirm the format and deadline, prep the case | ask for the deadline |
| Final Round | Deep company research, prep questions for leadership | ask for the date |
| Offer | Review the terms and the reply deadline | ask for the deadline |
| Rejected | Thank them, ask for feedback, note what to learn | 3 days later |

For an interview stage, add one to Interviews Scheduled in this week's Weekly Summary row.

## "Submitted [company]"
1. Ask what I changed on the form, if anything, and for the confirmation if I have it. If email is connected, search it for the
   application system's confirmation from today and save its sender, time and first line. None found: record that I said it was sent, and that no confirmation was seen.
   Answers I typed on the page myself go in the record as "answered by me on the page", never guessed.
2. Copy the resume (PDF and Word), cover letter, form responses, posting and confirmation into the application's `submitted/`. Never edit them after.
3. Set Date Applied, then do "Update [company] to Applied".

## Any other update I share
I only need to say what happened, in my own words. Work out which application or person it is; if two fit, ask. Then update every
place in the row below, read the tracker back, and list in a few lines what you changed. Never guess a date, name or outcome: ask, and
write [?] until I answer. A fact about me is proposed for `me/facts.md` and added when I say yes.

| I say something like | Update |
|---|---|
| "I submitted it" | "Submitted [company]" above |
| "They invited me to interview on [date]" | Pipeline stage, date and next action; `record.md`; Weekly Summary. Offer a calendar file (`.ics`) with a reminder the day before. Offer "prep me for" |
| "The interview went like this" | `record.md`: dated entry with questions, answers, promises. `recruiting/firms/[firm].md`, `people/`, Next Action. Offer a thank-you draft |
| "They rejected me" / "I got an offer" / "I'm withdrawing" | Pipeline stage (withdrawn: ask whether to use Rejected, and say "I withdrew" in Notes), `record.md` |
| "I spoke to [person]" | Follow `/met`, including its tracker step. If about a live application, `record.md` too |
| "A recruiter sent me [role] at [company]" | Check Pipeline for that company first and tell me if I applied or plan to. Scam check. After my yes: Pipeline row with Source "Recruiter: [name]", Date Found today, Sent By "Apply"; `recruiters.md` "Roles sent by recruiters"; Contacts follow-up |
| "[Person] will refer me" | Contacts: Referral Status "Offered", or "Used" once it has gone in. Pipeline: Referral. `people/`, `record.md` |
| "I sent the message to [person]" | To dos: Progress "Message sent", then sync, which updates Contacts. `people/`, `outreach-drafts.md` |
| "[Person] agreed to a call on [date]" | To dos: Progress "Call booked", Due that date, then sync. `people/`. Offer a calendar file and "coffee chat with" |
| "I did [task]", "remind me to [task]", "move [task] to [date]" | To dos: tick, add or change that line, then sync |
| "Skip / apply to / submit this lead" | New Leads: Status. "Submit" said in chat for a named role is my yes for that role, once its kit is ready and nothing in it needs me, unless `my-setup.md` says never |
| "I changed my resume or answer" | That kit; approved answers in `standard-answers.md`; proposed facts |

Salary, visa details, form answers and private things people said go only in the files on this computer, never in the tracker. `record.md` and
the tracker must always show the same stage.

## "Build my focus list", "write my pitch", "review my job search strategy"
- **Focus list.** From `me/profile.md`, Target Companies and Contacts, score companies with the five questions in `recruiting/strategy.md`. Propose 10 to 15, 4 to 6 as first wave, with the
  reason and what is unknown. After my yes: `recruiting/focus.md`, and "FOCUS, first wave." or "FOCUS, second wave." at the start of their Notes in Target Companies. Then sync.
  No target companies, or "How I search" says role first: propose two or three lanes instead (a role and its other names, a level, the places), from
  my profile and what the scans found, each with a weekly number of applications. Write them under "Lanes" in `focus.md`. Check that `searches` and
  my job alerts cover each lane, and say which are missing.
- **My rule for Submit, Apply and Skip.** Ask what made me pick or skip recent roles, then write the three lines in `recruiting/strategy.md`. Change them
  only with me.
- **Pitch.** Ask what I want people to remember. Write the three versions in `recruiting/pitch.md` from my facts, tagged, in my voice. Let me say them aloud and change words.
- **Strategy.** Go through `recruiting/strategy.md` with me, two questions at a time. Fill the [?] only with what I say. In a later review: what did we learn, what changes.

## "What should I do now?", "what's pending?", "who should I write to this week?"
Sync, then read To dos. Show what's overdue, then the next three, with the minutes for each and what to say or open. Never the whole list unless I ask. For "who should I
write to": three names, focus companies first, each with its draft from `recruiting/outreach-drafts.md` or a new one.

## "Show my message to [person]"
Show their draft from `recruiting/outreach-drafts.md`, with what still needs me. I edit and send it.

## "Add [name] at [company] to my contacts"
Add the row: Connection Status "Not Connected", Referral Status "None". Ask how I found them. Then sync, which closes "Find one person at [company]".

## "Settle my resume facts", "compare my LinkedIn with my resume"
The first: ask me the open items in `me/facts.md` ("To check") one at a time, then update that file and the resumes. The second: I open my profile or paste it; list the
differences in titles, dates and numbers, and draft a headline from `recruiting/pitch.md`. I make the changes on LinkedIn.

## "Check my system", "is everything working?"
Read-only: fix nothing without my yes. Check each line and show a table of pass, fail or not set up, with one plain next step for each fail:
1. `my-setup.md` has no [?] left that a job needs (tracker, times, email, Submitting).
2. The tracker opens, has every tab, and To dos syncs with "Nothing changed" on a second run.
3. Gmail: one read works. At least one job alert email arrived in the last 3 days; if not, name the alerts in "Job alerts" to check.
4. The morning scan and evening kits ran on their last due day (Last Checked Dates, New Leads dates, kit folders, the summary in Sent). If the scan is in the cloud, read its last run.
5. Cloud kits, if set up: `git --version`, `gh auth status`, and one read-only `git ls-remote` on `job-kits`.
6. Python and Chrome or Edge still work; `companies.psv` and `extra_boards` have nothing marked "not readable" for over a week.
7. School careers site, if set up: the last check wasn't stopped by a sign-in page.
8. `me/facts.md` was checked by me, and the base resume PDF exists.
End with the one thing to fix first.

## "What gets replies?"
Read Pipeline (as the To dos sync does), then `python3 -I recruiting/automation/learn.py` with `--sheet`, `--file "Pipeline=[path]"` or `--csv`.
Show its tables and "What it suggests", then say in two or three lines what I could change: more of what works, less of what doesn't, one test for
next week (for example "apply within 3 days of a role appearing" or "find a person before applying at focus companies"). Small groups are hints.

## "Is this a scam? [link or message]"
Follow `recruiting/automation/scam-check.md`: list each sign you see, check the company and the person on their own sites, search for reports, and
say plainly: looks real, not sure (and what to check), or likely a scam (and how to report it). Never answer the message for me.

## "Check hiring signals"
For each company in `recruiting/focus.md` (and in a role-first search, companies with two or more High roles in the last four weeks), search the
news from the last 14 days: funding, a new leader in my function, a new office in my places, a launch, a big customer, a merger, many similar
roles, or layoffs. Keep only what has a dated source. Add each to `recruiting/signals.md`. For each good signal: who to write to (by job title, then a
name only from a public page), and a short message in my voice from `outreach-drafts.md` that mentions the signal, one question, twenty minutes.
Add "Message someone at [company]: [signal]" to To dos with "remind me to", due in 3 days. Never send anything.

## "Find recruiters for my search"
Search for agencies and recruiters who specialise in my roles, level and places (agency sites, "[role] recruitment agency [city]", LinkedIn public
pages, professional bodies). Propose five to eight, each with what they place, where, a source, and why. After my yes: add them to
`recruiting/recruiters.md` and to Contacts with Connection Type "Recruiter (agency)" or "Recruiter (in-house)" and Next Follow-Up Date, draft a first
message for each (who I am in two lines, what I'm looking for, one proof, a question), then sync. Follow `recruiters.md`'s rules: they never charge me,
and they name the company before sending my resume. When a recruiter offers a role, check Pipeline first and tell me if I already applied there.

## "Negotiate my offer"
Stage 7 of `playbook.md`. From the offer I paste or describe, and pay data you find for the role and place with sources and dates, show: the range, what is
usually open to change there (base, bonus, equity, start date, title, remote days, relocation, learning budget), what I want most, and my walk-away point,
which only I set. Draft the reply in my voice for me to send. Never send it, and never guess a number.

## "Weekly review"
1. Read To dos, Pipeline, Contacts, New Leads, Weekly Summary, `recruiting/focus.md` and `recruiting/strategy.md`.
2. Role first or lanes: the reply rate for each lane (Pipeline rows whose title fits it), and companies with two or more High roles in New Leads, Pipeline
   or Dismissed in the last four weeks that aren't in Target Companies yet: offer to add them ("add a company"). Show: the totals in Weekly Summary N1:O15 (sent, waiting, rejected, interviews, reply rate, reply rate for applications 14+ days old) and how they moved since last week; active applications by stage; upcoming interviews; overdue follow-ups; applications whose Stage Date is more than 14 days old;
   untriaged High roles; kits ready but not sent; people with no follow-up date. Then "what gets replies?" (below) in short, and "check hiring
   signals" for the first wave. Recruiters in Contacts with a check-in due. Then ask: what did this week teach me, and which focus companies move up, down or out?
3. Update this week's row: Interviews Scheduled, Contacts Made (people whose Last Outreach Date is this week), Key Actions Taken, Notes.
4. Clear To dos with me: for each line overdue by a week, do it, move it or skip it. Run a short "check my system" and name any fail. End with the three things to do next week, most important first.
