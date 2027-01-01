<div align="center">

# Your AI job search assistant

**Finding jobs that match your interests, preparing your resume and tracking every application can be overwhelming. With AI, it shouldn't be.**

<img src="docs/demo.gif" width="440" alt="Demo: you share your target companies, roles and past resumes, a morning scan finds matching jobs, you pick from New Leads, the resume, letter and form are prepared, you submit or it submits with your permission, and every application is tracked by stage">

*A demo with a made-up person and made-up companies. [Watch the video](docs/demo.mp4)*

### [⬇️ Download it](https://github.com/Opiano1/ai-job-search-second-brain/archive/refs/heads/main.zip) &nbsp;·&nbsp; [📖 Setup guide](SETUP-GUIDE.md) &nbsp;·&nbsp; [🤖 Which AI tool?](OTHER-AI-TOOLS.md)

Free. Any field, any level. No coding. Set it up with Claude, ChatGPT or another AI tool.

For anyone looking for work: changing jobs, between jobs, changing careers, graduating or studying. With a list of dream companies, or with none at all.

</div>

---

## How it works

1. **You tell it about you.** The roles you want, the places, your past resumes and cover letters, and anything else that matters, such as visas and pay. Target companies if you have them. No list? It searches the whole market for your roles and places, and helps you choose where to put your effort.
2. **Every morning, it looks for jobs.** It goes through your job alert emails, job boards, company careers pages and your school's careers site if you have one, and puts the matches in **New Leads**, scored for you.
3. **You pick, in about 10 minutes a day.** In New Leads, set each new role to **Submit**, **Apply** or **Skip**. The evening job takes it from there.
4. **It prepares everything.** A tailored resume, a cover letter and an answer for each question on the form.
5. **You review and submit, or it submits for you** if you give it permission.
6. **It tracks every application**, shows which stage each one is at, counts your rejections, interviews and reply rate week by week, and tells you what to do next.

The more you tell it, the better it gets, and you can improve it as you use it.

## What it does for you

| | |
|---|---|
| 🔎 **Finds** | Every morning it reads your LinkedIn and Indeed alert emails, open job boards, the boards for your field, company careers pages, and your school's careers site if you use one. It scores each role for you and flags visa, language and years of experience |
| ✍️ **Prepares** | For each role you pick: a one-page resume, a cover letter and the form answers. Every claim comes from facts you checked. A second AI reviewer grades the drafts before you see them |
| 📨 **Applies, your way** | **Submit**: it prepares everything, fills in the form and submits it after your yes. **Apply**: it prepares everything and saves it in your folder, you review, edit and submit. **Skip**: you never see it again |
| 🧭 **Guides** | A playbook with seven stages, from "what do I want?" to "which offer?". One To dos list says what to do next, and why |
| 🧠 **Keeps you strategic** | A focus list of companies, or a few role and place lanes if you have no list, clear rules for what gets Submit, Apply or Skip, and a weekly review with your reply rate that says what to change |
| 📈 **Learns what works** | Shows which sources, how fast you applied, referrals and resume versions get replies, so you do more of what works |
| 🛡️ **Spots scams** | Checks every role and recruiter message for the signs of a fake job, and stops before anything is sent |
| 🤝 **Gets you to people** | Your pitch, people you share a school, employer or community with, news at your companies that means they'll hire soon, specialist recruiters, messages in your own voice, coffee chat prep and follow-up dates |
| 🎤 **Preps you** | A company brief with sources, likely questions and a mock interview |

## Start here

1. **[Download the folder](https://github.com/Opiano1/ai-job-search-second-brain/archive/refs/heads/main.zip)** and open the ZIP. You don't need a GitHub account.
2. Double-click **`START-HERE.html`** inside it. It walks you through every step, with nothing assumed.
3. Copy your files into its `inbox` folders: every resume you have into `1-resume`, 3 to 5 cover letters or other things you wrote into `2-writing`, your LinkedIn PDF and anything else useful into `3-other`, and any careers guides into `4-career-guides`.
4. Open the folder in your AI app and paste one prompt. It checks your computer, walks you through installing anything missing, asks you questions and builds the rest, including the cloud jobs if you want them.

Prefer to read it all first? The **[setup guide](SETUP-GUIDE.md)** explains every tool, account and click, and what to do when something goes wrong.

<details><summary>I know Git</summary>

```bash
git clone https://github.com/Opiano1/ai-job-search-second-brain.git job-search
```

Then open the folder in your AI tool and paste the prompt from `SETUP-PROMPT.md`. Never push your filled-in copy to a public repository.
</details>

## What you need

| | |
|---|---|
| **A Mac or Windows computer** | A phone can show you the tracker, but can't run the system |
| **An AI app that can work in a folder** | Best: the [Claude desktop app](https://claude.com/download) on a paid plan with Claude Code. It's what this was built and tested with. [ChatGPT, Gemini, Cursor or Copilot?](OTHER-AI-TOOLS.md) |
| **[Python](https://www.python.org/downloads/) and [Chrome](https://www.google.com/chrome/)** | Both free. The guide shows you how |
| **A Google account** | Optional. For job alert emails, and a tracker you can open on your phone |
| **A GitHub account** | Optional and free. Lets the morning scan run while your computer is off |
| **Git and GitHub CLI** | Optional and free, only for the evening kits in the cloud. Setup walks you through installing both and signing in |

## Your day with it

| When | It does | You do |
|---|---|---|
| Morning | Finds and scores new roles, puts them in New Leads, sends you a summary | In New Leads, set each one's Status to Submit, Apply or Skip, before the evening job |
| Evening | Prepares a resume, letter and form answers for every Submit and Apply role | Say yes to the Submit list. Read the Apply ones and send them yourself |
| Any time | Keeps the tracker and To dos in step | Tell it what happened: "I messaged Sam", "they invited me to interview" |
| Weekly | Shows what moved and what is stuck, with your reply rate | Say "weekly review" |

**Your 10 minutes a day**

During the day, before the evening job runs, open the tracker's **New Leads** tab and set the **Status** of each new role:

| Status | What it means | What happens next |
|---|---|---|
| **Submit** | You want the AI to do it all for you | It prepares your resume, cover letter and form answers, fills in the application form and submits it. It asks for your yes first |
| **Apply** | You want to check it and send it yourself | It prepares your resume, cover letter and form answers and saves them in your folder. You review them, make light edits and submit it yourself. Then say `submitted [company]` |
| **Skip** | It doesn't fit you right now, or you're not interested | It moves to Dismissed and won't come back |
| **New** (leave it) | You're not sure yet | It waits. The summary reminds you after three days |

Once the evening job has run, open `recruiting/kits/` in your folder: every application it prepared is there, one folder per role, ready for your review and final submission. Setup helps you write your own rule for each choice, so deciding stays quick.

**Things to say:** `what should I do now?` · `what gets replies?` · `check hiring signals` · `find recruiters for my search` · `is this a scam?` · `where am I in the playbook?` · `prepare application material for this role: [link]` · `find alumni at [company]` · `coffee chat with [person]` · `prep me for [company]` · `weekly review`

## Who it's for

| If you are | It helps you |
|---|---|
| Working and looking for the next job | Search quietly every morning, apply to the few that fit, and keep track without a spreadsheet of your own |
| Between jobs | Keep a steady weekly rhythm, see your reply rate, and change course when the numbers say so |
| Changing careers | Find the titles your experience fits, name the doubt an employer will have, and build proof against it |
| Graduating or studying | Plan around your school's dates, use your careers guides and, at INSEAD, read CareerGlobe ([For students](SETUP-GUIDE.md#for-students)) |
| Without a list of target companies | Search by role and place across the whole market. Companies that keep showing up with good roles are offered to you as targets |

Built by a student for their own search and shared. Not an INSEAD product.

## You stay in control

- Nothing goes to an employer without your yes, and it never messages anyone for you.
- It never types passwords, creates accounts or solves CAPTCHAs.
- Your documents stay in the folder on your computer. Your AI tool reads them there, under the terms of your plan with it.
- The tracker is in your own Google Drive or on your computer, without your phone number, resume text, salary or permit details.
- The optional cloud scan uses a **private** repository without your resume. The optional cloud kits do put your resume in a private repository, and the guide says so before you choose.
- **Never upload your own filled-in folder.** To share the system, share this page.

## What it can't do

- Read LinkedIn, Indeed, Glassdoor or Reddit directly. Those arrive through their own alert emails.
- Get you the job. It gives you better applications and more time for the conversations that do.
- Be right every time. Read what it writes before it goes out.

## What's inside

| Path | What it is |
|---|---|
| `START-HERE.html`, `SETUP-GUIDE.md`, `OTHER-AI-TOOLS.md`, `HOW-IT-WORKS.md` | For you |
| `CLAUDE.md`, `AGENTS.md`, `.claude/` | The AI's instructions, commands and reviewer |
| `inbox/`, `me/`, `people/` | Your documents, facts, voice and contacts. Empty until setup |
| `recruiting/` | Playbook, strategy, focus list, pitch, outreach, kits and applications |
| `recruiting/automation/` | The scan, the document maker, the tracker and the cloud setup |

## Updates, questions, ideas

New versions appear here. [How to update](SETUP-GUIDE.md#getting-updates) without losing your data. Found a problem? Open an **Issue** at the top of this page, without personal details: issues are public. If it helps you, the ⭐ at the top helps others find it.

[MIT licence](LICENSE): use it, change it, share it. No guarantee. Not made or endorsed by INSEAD, 12twenty, Anthropic, Google, OpenAI, GitHub or any job site.
