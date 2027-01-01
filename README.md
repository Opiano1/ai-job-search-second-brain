<div align="center">

# Your AI recruiting assistant

**Finding jobs that match your interests, preparing your resume and tracking every application can be overwhelming. With AI, it shouldn't be.**

<img src="docs/demo.gif" width="440" alt="Demo: you share your target companies, roles and past resumes, a morning scan finds matching jobs, you pick from New Leads, the resume, letter and form are prepared, you submit or it submits with your permission, and every application is tracked by stage">

*A demo with a made-up person and made-up companies. [Watch the video](docs/demo.mp4)*

### [⬇️ Download it](https://github.com/Opiano1/ai-job-search-second-brain/archive/refs/heads/main.zip) &nbsp;·&nbsp; [📖 Setup guide](SETUP-GUIDE.md) &nbsp;·&nbsp; [🤖 Which AI tool?](OTHER-AI-TOOLS.md)

Free. Any field. No coding. Set it up with Claude, ChatGPT or another AI tool.

</div>

---

## How it works

1. **You tell it about you.** Your target companies, the roles you want, your past resumes and cover letters, and anything else that matters, such as places and visas.
2. **Every morning, it looks for jobs.** It goes through company career pages, job boards, your job alerts and INSEAD's CareerGlobe, and puts the matches in **New Leads**.
3. **You pick.** Mark each one Submit, Apply or Skip.
4. **It prepares everything.** A tailored resume, a cover letter and an answer for each question on the form.
5. **You review and submit, or it submits for you** if you give it permission.
6. **It tracks every application**, shows which stage each one is at, counts your rejections, interviews and reply rate week by week, and tells you what to do next.

The more you tell it, the better it gets, and you can improve it as you use it.

## What it does for you

| | |
|---|---|
| 🔎 **Finds** | Every morning it reads company career pages, open job boards, your LinkedIn and Indeed alert emails, and INSEAD's CareerGlobe if you use it. It scores each role for you and flags visa, language and years of experience |
| ✍️ **Prepares** | For each role you pick: a one-page resume, a cover letter and the form answers. Every claim comes from facts you checked. A second AI reviewer grades the drafts before you see them |
| 📨 **Applies, your way** | **Apply**: everything is ready, you review and send. **Submit**: it fills in the form and sends it after your yes. **Skip**: you never see it again |
| 🧭 **Guides** | A playbook with seven stages, from "what do I want?" to "which offer?". One To dos list says what to do next, and why |
| 🤝 **Gets you to people** | A focus list, your pitch, alumni to look for, messages in your own voice, coffee chat prep and follow-up dates |
| 🎤 **Preps you** | A company brief with sources, likely questions and a mock interview |

## Start here

1. **[Download the folder](https://github.com/Opiano1/ai-job-search-second-brain/archive/refs/heads/main.zip)** and open the ZIP. You don't need a GitHub account.
2. Double-click **`START-HERE.html`** inside it. It walks you through every step, with nothing assumed.
3. Put your resume in the folder, open it in your AI app, and paste one prompt. It asks you questions and builds the rest.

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

## Your day with it

| When | It does | You do |
|---|---|---|
| Morning | Finds and scores new roles, sends you a summary | Mark each one Submit, Apply or Skip |
| Evening | Prepares the documents | Read them, say yes, or send them yourself |
| Any time | Keeps the tracker and To dos in step | Tell it what happened: "I messaged Sam", "they invited me to interview" |
| Weekly | Shows what moved and what is stuck, with your reply rate | Say "weekly review" |

**Things to say:** `what should I do now?` · `where am I in the playbook?` · `prepare application material for this role: [link]` · `find alumni at [company]` · `coffee chat with [person]` · `prep me for [company]` · `weekly review`

## At INSEAD?

- **Made for recruiting from P3 onwards**, when classes, applications, events and coffee chats all land at once.
- **CareerGlobe is built in.** It reads new jobs and events from your own signed-in browser, scores them and tells you which events are worth your time. You choose who registers.
- **Bring your own careers guides.** Drop your copies into `inbox/4-career-guides` and your plan, resume format and dates follow them. The guides are not in this repository, and please don't upload them anywhere.
- **It works alongside your coach.** The playbook tells you what to have ready before you book them.

At another school? [See "For students"](SETUP-GUIDE.md#for-students). This is a student's personal project, not an INSEAD product.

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
