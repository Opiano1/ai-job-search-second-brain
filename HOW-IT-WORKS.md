# How it works, day by day

| When | What happens by itself | What you do |
|---|---|---|
| Morning, on the days you chose | The scan reads your job alert emails, your target companies' job feeds and careers pages, the job boards you chose, and open job boards. It scores the roles, drops ones you've seen, adds the rest to **New Leads** and sends you a summary | Nothing |
| Any time before the kits run | | Open the tracker. Set each new role to **Submit**, **Apply** or **Skip**. About 10 minutes: see "Your 10 minutes" below |
| Later the same day | The kits job moves your choices along and prepares a resume, a cover letter and form answers for each Submit and Apply role | Nothing |
| After the kits run | It shows the list of Submit roles that are ready | Answer yes, or name the ones to leave out. Fill in anything marked [?]. Review and send the Apply roles yourself |
| When you have news | It updates the tracker and the application's record, and sets the next step | Say it in your own words: "submitted [company]", "they invited me to interview on Friday" |
| Once a week | It shows what moved, what's stuck and the three things to do next | Say "weekly review" |

## Your 10 minutes each day

Do this during the day: after the morning summary arrives, and before the evening job runs (both times are in `recruiting/automation/my-setup.md`).

1. Open the summary email, or the tracker's **New Leads** tab. New roles have Status **New**. High matches are at the top.
2. For each one, read the title, place, score and Notes (visa, language and years of experience are flagged there). Open the link if you're unsure.
3. Set its **Status** in the drop-down:
   - **Submit**: you want the AI to do it all. It prepares your resume, cover letter and answers to the form, fills in the application form and
     submits it for you, after one yes from you.
   - **Apply**: you want to check it and send it yourself. It prepares your resume, cover letter and answers to the form and saves them in your folder.
     You review them, make light edits and submit it yourself.
   - **Skip**: the role doesn't fit you right now, or you're not interested. It moves to Dismissed and won't come back.
   - **Not sure yet?** Leave it as **New**. It waits, and the summary reminds you after three days.
4. That's all until the evening. Changed your mind? Change the Status any time before the evening job runs.

**After the evening job has run:**
- **Open your folder, then `recruiting/kits/`.** Every application it prepared is there, one folder per role: the resume and cover letter (PDF and Word) and
  the form answers, ready for your review and final submission.
- **Submit roles:** the Claude app shows one numbered list of what's ready. Answer "yes", or name the ones to leave out. It then fills in and submits each form.
  Anything it can't answer for you (a question only you know, a CAPTCHA, an account to create) comes back to you.
- **Apply roles:** open the role's folder, review and edit, submit it on the company's site, then say `submitted [company]` so the tracker is updated.
- A role that needs something from you shows in **To dos** with what to do.
- If you chose "Never" in setup, Submit works like Apply: it is prepared first, and you submit it yourself.

**How to choose fast.** Setup writes your own rule in `recruiting/strategy.md`, for example: "High match, in my lanes, simple form: Submit. Focus company or
a stretch role: Apply. Wrong level, a language I don't have, a permit I can't get: Skip." A clear rule keeps this at ten minutes.

**Getting better each week.** The weekly review shows what gets replies (where roles came from, how fast you applied, referrals, resume versions),
news at your companies that means they'll hire soon, and recruiters due a check-in. Every role is also checked for the signs of a scam.

**Is everything working?** Say `check my system`. It tests the tracker, email, alerts, both daily jobs, the cloud parts and your school site, and tells you what to fix first.

## Your list: the To dos tab

Open the tracker and look at **To dos** first. The top line says what's overdue and what to do next.

| You do | What follows, at the next run or straight away if you tell Claude |
|---|---|
| Tick **Done** on "Send: [company]" | The application moves to Applied, with a follow-up in two weeks |
| Set **Progress** to "Message sent" | The person's outreach date is saved, and you're reminded in a week |
| Set **Progress** to "Call booked" | The contact is marked Connected, and the line tells you how to prepare |
| Write a line of your own | It stays on the list until you tick it |
| Nothing: a kit is ready, a follow-up is due, an interview comes up | A new line appears by itself, and closes when it's done |

A tick never sends a message or an application.

## What the three choices mean

| You set | You get |
|---|---|
| **Submit** | Resume, cover letter and form answers prepared, the form filled in and submitted for you, after one yes from you for the whole list (or never, if you chose that) |
| **Apply** | Resume, cover letter and form answers prepared and saved in `recruiting/kits/`. You review, edit and submit it yourself |
| **Skip** | The role doesn't fit right now, or you're not interested. It moves to Dismissed and isn't offered again |
| **New** | Not sure yet. It waits, and the summary reminds you after three days |

A role you marked Submit still waits for you when the form has a question only you can answer, a CAPTCHA, an account to create, a test or a
security code, or when someone there has offered you a referral.

## What to do at each stage

`recruiting/playbook.md` has seven stages, from "know what you want" to "decide between offers". Say "where am I in the playbook?" and you get your stage and the next three things. To dos carries the dates.

## What needs your computer

| Job | Computer off or asleep? |
|---|---|
| Morning scan in the cloud | Works. Results are saved in your Google Sheet, and emailed if you agreed |
| Morning scan on this computer | Waits until the computer is awake and the Claude app is open |
| Preparing kits on this computer | Waits. It needs your documents, and saves its work in this folder |
| Preparing kits in the cloud (optional) | Works. Up to 6 an evening, saved in your private repository |
| Reading your school's careers site | Waits. It needs your browser, signed in |
| Sending applications | Waits. It needs your browser, and your yes |

For the jobs on your computer: keep it plugged in and awake at those times, with the Claude app and your browser open. Closing a laptop's lid puts it to sleep.

## What it can't do

- Read LinkedIn, Indeed, Glassdoor or Reddit directly. Those come in through their alert emails, so good alerts matter.
- See jobs behind a login, except your school's careers site when you've set that up and are signed in (INSEAD's CareerGlobe is built in). For others, say "add this job" with the link or text.
- Promise that a company's software ranks you well. It checks that your resume can be read and uses the posting's words where they're true.
