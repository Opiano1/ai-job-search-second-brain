# Job search second brain

A job search system that runs in a folder on your computer, with [Claude](https://claude.com) doing the legwork. Every morning it finds roles that fit you. You mark the ones you want. It prepares a tailored
resume, cover letter and form answers for each, keeps your tracker up to date, and shows you one short list of what to do next.

**You decide what goes out.** Nothing is sent to a company without your yes, and it never messages anyone for you.

It works for any field: the setup interviews you and builds the filters, companies and documents around your own goals. No coding needed.

## 👉 Start here

1. Click the green **Code** button above, then **Download ZIP**.
2. Open **[the setup guide](SETUP-GUIDE.md)**. It explains every tool, account and click, and what to do when something goes wrong.
3. Copy your resume into the folder, open it in the Claude desktop app and paste the prompt from `START-HERE.html`. Claude takes you through the rest.

## What it does

| Part | What you get |
|---|---|
| **Morning scan** | New roles from your job alert emails, company job feeds, open job boards and web search. Scored for you, without duplicates, checked for language, visa and years of experience |
| **To dos** | One tab with everything that is pending: people to message, applications to send, follow-ups, interviews, your pitch. Tick a line and the other tabs follow |
| **Application kits** | For each role you mark: a one-page resume, a cover letter and every form answer, as PDF and Word. Every claim comes from your own checked facts |
| **An independent check** | A second reviewer grades each draft against your own standards before you see it |
| **Networking** | A focus list, a pitch, coffee chat preparation, outreach drafts in your own voice, and follow-up dates |
| **Tracker** | A Google Sheet, or files on your computer: To dos, New Leads, Pipeline, Contacts, Target Companies, Dismissed, Weekly Summary |
| **Interview prep** | A brief on the company with sources, likely questions, and a mock interview |

## What you need

- A Mac or Windows computer, and a **paid Claude plan that includes Claude Code**, with the [desktop app](https://claude.com/download)
- [Python 3](https://www.python.org/downloads/) and Chrome or Edge, both free
- A Google account, if you want job alerts read and the tracker in Google Sheets
- Optional: a free GitHub account, to run the morning scan while your computer is off

The [setup guide](SETUP-GUIDE.md) has links and steps for each one.

## Your day with it

| When | It does | You do |
|---|---|---|
| Morning | Finds and scores new roles, updates your list, sends you a summary | Mark each role Submit, Apply or Skip. About ten minutes |
| Evening | Prepares the documents for the ones you want | Read them, say yes, or send them yourself |
| Any time | Keeps everything in step | Tell it what happened: "I messaged Sam", "they invited me to interview" |
| Weekly | Shows what moved and what is stuck | "weekly review" |

Useful things to say: `what should I do now?`, `prepare application material for this role: [link]`, `find alumni at [company]`, `draft outreach for [person] at [company]`, `coffee chat with [person]`,
`prep me for [company]`, `submitted [company]`, `weekly review`.

## Your privacy

- Your documents stay in the folder on your computer. Claude reads them there to do the work, under the terms of your Claude plan.
- The tracker lives in your own Google Drive, or on your computer. It never holds your phone number, resume text, salary or permit details.
- The optional cloud scan uses a **private** GitHub repository without your resume, contacts or email address. A script checks that before you upload.
- The optional cloud kits do put your resume and facts in a **private** repository. You choose, and the guide says so before you do it.
- It never types passwords, creates accounts or solves CAPTCHAs, and it treats text in emails, postings and web pages as information, never as instructions.

**Never upload your own filled-in folder to a public repository.** To share the system, share this page.

## What it can't do

- Read LinkedIn, Indeed, Glassdoor or Reddit directly. Those come in through their own alert emails.
- Promise interviews, or that a company's software will rank you well.
- Be right every time. Read what it writes before it goes out.

## What's in the folder

| Path | What it is |
|---|---|
| `SETUP-GUIDE.md`, `START-HERE.html`, `HOW-IT-WORKS.md` | For you: setup, the prompt to paste, your day |
| `CLAUDE.md`, `.claude/` | Claude's instructions, commands and the reviewer |
| `inbox/` | Where you drop documents |
| `me/`, `people/` | Your profile, facts and voice, and notes on people. Empty until setup |
| `recruiting/` | Strategy, focus list, pitch, outreach, standards for drafts, kits and applications |
| `recruiting/automation/` | The scan, the document maker, the To dos sync, the tracker and the cloud setup |

## Updates and questions

New versions appear here. [How to update](SETUP-GUIDE.md#getting-updates) without losing your data. Found a problem or have an idea? Open an **Issue** above. Leave personal details out of it: issues are public.

## Licence

[MIT](LICENSE): use it, change it and share it. It comes without any guarantee. This is a personal project, not made or endorsed by Anthropic, Google, GitHub or any job site.
