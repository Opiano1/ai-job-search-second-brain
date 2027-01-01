# Setup guide, step by step

For anyone looking for work, in any field and at any level, with or without a list of target companies. You don't need to know how to code, and you don't need anything installed yet. You click, copy, paste and answer questions, and the AI does the technical part.

**The short version:** install the Claude app, Python and Chrome. Download this folder. Put your resume in it. Open the folder in Claude, paste one prompt, answer the questions.

**Using ChatGPT, Gemini, Cursor or Copilot instead?** Read [Which AI tool should I use?](OTHER-AI-TOOLS.md) first, then come back for steps A2 to A5.

**A student whose school has its own careers site** (INSEAD's CareerGlobe is built in)? Do Part A, then read [For students](#for-students).

**Once it runs,** your part is about 10 minutes a day, before the evening job: in New Leads, mark each new role **Submit** (the AI prepares it and submits it after your yes), **Apply** (it prepares it, you review and submit) or **Skip** (not for you now). [Your 10 minutes each day](HOW-IT-WORKS.md#your-10-minutes-each-day) shows exactly how.

**How to use this page.** Do Part A to get it running. That is enough for daily use. Part B makes the morning scan run while your computer is off. Part C does the same for the application
documents, and is optional. If a screen looks different from what you read here, tell Claude what you see: menus change.

| Part | What you get | What you need | Needed? |
|---|---|---|---|
| A | The whole system, on your computer | Claude, Python, Chrome, Google | Yes |
| B | New jobs every morning, computer on or off | A free GitHub account | Recommended |
| C | Resumes and letters prepared, computer on or off | The same GitHub account, Git and GitHub CLI (both free, about 15 minutes) | Optional |

---

## Words you'll meet

| Word | What it means here |
|---|---|
| **Repository** ("repo") | A folder of files on the GitHub website. This system is one |
| **ZIP** | A folder squeezed into one file for downloading. Double-click it to open it. On Windows, right-click and choose **Extract All** |
| **Prompt** | The message you paste to the AI to tell it what to do |
| **Python** | A free program the system uses to read job boards and make PDFs. You install it once and never open it |
| **Connector** | A switch that lets Claude use your Gmail, Drive or Sheets. You turn it on, and you can turn it off |
| **Extension** | A small add-on inside Chrome |
| **Tracker** | The spreadsheet with your jobs, applications, contacts and to dos |
| **Kit** | The documents for one application: resume, cover letter and form answers |
| **Scan** | The daily search for new jobs |
| **Terminal** | A window where you type a command and press Enter. On a Mac it's the Terminal app, on Windows Terminal or PowerShell. You only need it in Part C, for two commands |
| **Git** | A free program that copies files from GitHub to your computer. Part C only |

## Before you start: what you need

| Tool or account | Why | Cost | Where |
|---|---|---|---|
| **Claude, paid plan** (Pro, Max, Team or Enterprise with Claude Code) | It does the work | Paid monthly. See the current prices | [claude.com/pricing](https://claude.com/pricing) |
| **Claude desktop app** | Runs the system in a folder on your computer | Free, with the plan | [claude.com/download](https://claude.com/download) |
| **Python 3.9 or later** | Reads job boards, makes PDF and Word files | Free | [python.org/downloads](https://www.python.org/downloads/) |
| **Google Chrome** (or Microsoft Edge) | Makes the PDFs, and opens application forms | Free | [google.com/chrome](https://www.google.com/chrome/) |
| **Claude in Chrome extension** | Lets Claude read, and fill in if you allow it, application forms | Free, with the plan | [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) |
| **Google account** | Gmail for job alerts, Sheets for the tracker | Free | You probably have one |
| **GitHub account** | Part B and C only: holds the files the cloud jobs read | Free | [github.com/signup](https://github.com/signup) |
| **Git** | Part C only: brings finished documents to your computer | Free | [git-scm.com/downloads](https://git-scm.com/downloads) |
| **GitHub CLI** | Part C only: signs Git in to your GitHub account, in your browser | Free | [cli.github.com](https://cli.github.com) |

**Which computer?** A Mac or a Windows PC. Linux works with the beta app. A phone or tablet can't run it, but you can open the tracker on your phone.

**Your documents.** Every version of your resume, three to five things you wrote yourself (emails, posts, an essay), and, if you like, your LinkedIn profile saved as a PDF.

---

## Part A: get it running

### A1. Install the Claude app
1. Go to [claude.com/download](https://claude.com/download), download the app for your computer and open the file.
2. On a Mac, drag Claude into Applications. On Windows, follow the installer.
3. Open Claude and sign in, or create your account.
4. Click **Code** at the top of the left side. If it asks you to upgrade, choose a paid plan first.

✅ *You should see:* a **Code** page with a message box.

### A2. Install Python
1. Go to [python.org/downloads](https://www.python.org/downloads/) and click the big yellow Download button. Open the file.
2. **On Windows, tick "Add python.exe to PATH"** on the first screen, before you click Install. This matters.
3. On a Mac, click Continue until it's done.

✅ *Not sure if it worked?* Carry on. Claude checks it in the first step and tells you.

### A3. Install Chrome and the extension
1. Install [Chrome](https://www.google.com/chrome/) if you don't have it.
2. In Chrome, open the [Claude extension page](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn), click **Add to Chrome**, then **Add extension**.
3. Click the extension's icon and sign in with the same Claude account.

### A4. Download this system
1. On the [repository page](https://github.com/Opiano1/ai-job-search-second-brain), click the green **Code** button, then **Download ZIP**. You don't need a GitHub account for this.
2. Open the ZIP. You get a folder called `ai-job-search-second-brain-main`.
3. Move it somewhere permanent, such as **Documents**, and rename it, for example to `job-search`.

⚠️ Don't leave it in Downloads: the daily jobs need it to stay in one place.

### A5. Put your documents in
Open the folder, then `inbox`. Copy your files into these four folders. Copy, don't move: keep your originals where they are.

| Folder | Put in | Why | How many |
|---|---|---|---|
| `inbox/1-resume` | Every version of your resume or CV, old ones too, PDF or Word | Every true claim about you is taken from these | All you have |
| `inbox/2-writing` | Past cover letters, and other things you wrote yourself: work emails, posts, an essay, a personal statement | It learns how you write, so letters sound like you | 3 to 5 |
| `inbox/3-other` | Optional: your LinkedIn profile as a PDF, certificates and course lists, a project or portfolio list, performance reviews or references you're happy to use, a list of companies you like, 2 or 3 job postings that are exactly right | More proof, and a better idea of what you want | Any |
| `inbox/4-career-guides` | Optional: guides, resume rules or a recruiting calendar from your school, adviser or coach | Your plan follows their rules and dates | Any |

**Never put in the folder:** passwords, passport or ID scans, bank or card details, tax or medical documents, or anyone else's private information.
File names don't matter, and a photo of a page is fine if that's all you have. Not sure where something goes? Put it in `3-other` and tell Claude.

**No resume yet?** Carry on. The setup asks about your last roles and builds one from your answers. **LinkedIn as a PDF:** on your profile, click **More** or **Resources**, then **Save to PDF**.

### A6. Connect Gmail, Drive and Sheets to Claude
1. Go to [claude.ai/customize/connectors](https://claude.ai/customize/connectors) and sign in with the same account.
2. Find **Gmail**, click **Connect**, choose your Google account and read what it asks for. Click **Allow** if you agree.
3. Do the same for **Google Drive** and **Google Sheets**.

Prefer not to? You can skip any of them. The system then uses files on your computer and shows its summary in the app.

**Job alerts in another mailbox** (Outlook, Yahoo, iCloud, work)? Point your alerts at this Gmail, or forward them to it. The setup asks which address gets your daily summaries: pick the one you read on your phone.

### A7. Start the setup
1. In the Claude app, click **Code**. Above or below the message box, click the folder button and choose your folder: the one that has `CLAUDE.md` in it. If you see another folder with the same name inside, choose the inner one.
2. Double-click `START-HERE.html` in the folder. It opens in your browser. Click **Copy the setup prompt**.
3. Paste it into the message box in Claude and press Enter.
4. Answer the questions. Claude goes one step at a time and waits for you.

**When Claude asks for permission** to run something, read what it says. Allow what fits the step you are on. You can say no and ask why.

What the setup covers: your documents, permissions, an interview about the jobs you want, your facts, your writing voice, job filters, target companies, your focus list, your dated playbook, the tracker
with its To dos tab, your resume, a real test scan, what may be sent, and the daily jobs.

You don't have to do it in one sitting. Your answers are saved as you go.

**Stopped halfway?** Open the same folder in Claude and type `continue my setup`.

### A8. The one check that matters
Open `me/facts.md` and read every line. Everything it writes about you is built from this file. Tell Claude what is wrong or missing.

✅ *Part A is done when:* the tracker opens in your browser, New Leads has real jobs in it, To dos shows your list, and `recruiting/kits` has your base resume as a PDF.

---

## Part B: the morning scan in the cloud

Your computer can be off. About twenty minutes, once. Say to Claude: **"move my morning scan to the cloud"**. It goes through these steps with you.

### B1. Make a GitHub account (skip if you have one)
*What is GitHub?* A free website that keeps folders of files online. A **repository** is one folder there. **Private** means only you, and the apps
you allow, can see it. You don't need to code, and you'll only use it to drag in a few files once.

Don't want a GitHub account? Skip Part B. Everything still works, on your computer, when it's awake.

1. Go to [github.com/signup](https://github.com/signup).
2. Type your email address, a password you choose, and a username (any name, such as `firstname-jobsearch`). You type these yourself: Claude never does.
3. Solve the puzzle GitHub shows, if any. Click **Create account**.
4. GitHub emails you a code. Type it on the page.
5. If it asks about your team or interests, click **Skip personalization**, or pick anything. Choose the **Free** plan if it asks.
6. Recommended: turn on two-step sign-in (your picture at the top right, **Settings**, **Password and authentication**). It protects your files.

✅ *Check:* you see your GitHub home page with your username at the top right.

### B2. Make the private folder `job-scan`
1. On github.com, click **+** at the top right, then **New repository**.
2. Repository name: `job-scan`. Choose **Private**. Click **Create repository**.
3. Claude makes the folder `recruiting/automation/cloud-scan` on your computer and checks that nothing personal is in it.
4. On the new page, click **uploading an existing file**. Open the folder on your computer (Claude tells you where it is), select the seven files
   inside it, not the folder itself, and drag them onto the page. Click **Commit changes** at the bottom. ("Commit" just means save.)

✅ *Check:* the page says **Private** next to the name.

### B3. Let Claude read it
1. Go to [claude.ai/code](https://claude.ai/code) and connect GitHub when it asks.
2. Choose **Only select repositories** and pick `job-scan`.

### B4. Make a safe environment
Follow "Your part", step 5, in `recruiting/automation/cloud-setup.md`. Claude gives you the exact list of websites to paste: the job boards you
switched on, and the careers pages of your own companies. The scan can then reach only those sites. When you add a company later, Claude tells you
which website to add to the list.

### B5. Tell Claude
Say: "the job-scan repository is ready", and paste its link. Claude shows you the task, creates it after your yes, tests it once and tells you what it checked.

✅ *Part B is done when:* the test has added roles to your tracker and you know the time of the next run.

---

## Part C: application documents in the cloud (optional)

Without this, resumes and letters are prepared by your computer in the evening, when it is awake. That works well. Part C is for evenings when it's off.

**Read this first:** it puts your resume, with your phone number and email, and your list of facts in a private GitHub repository. If you don't want that, skip Part C.

Say to Claude: **"set up my evening kits in the cloud"**. It goes through C1 to C4 with you, one step at a time.

### C1. Install Git
*What is Git?* A free program that copies a GitHub repository to your computer. Here it brings your finished documents home each evening. You never open it yourself.
- **Mac:** open **Terminal** (press Cmd and Space, type `Terminal`, press Enter). Type `git --version` and press Enter. If a window offers to install
  "command line developer tools", click **Install**, then **Agree**, and wait until it says done (it can take 10 minutes). Type `git --version` again: it shows a version number.
- **Windows:** go to [git-scm.com/downloads](https://git-scm.com/downloads), click **Windows**, download the installer and open it. Click **Next** on every screen, keeping what it suggests, then **Install** and **Finish**.

### C2. Install GitHub's sign-in helper and sign in
Your `job-kits` repository is private, so Git has to sign in to your GitHub account once. GitHub's own helper, GitHub CLI, does it in the browser. You never type your password into Claude.
1. Go to [cli.github.com](https://cli.github.com), click the download button for your computer, open the file and follow the installer.
2. Open **Terminal** on a Mac, or **Terminal** or **PowerShell** on Windows (Start menu, type the name). Type `gh auth login` and press Enter.
3. Answer with the arrow keys and Enter: **GitHub.com**, then **HTTPS**, then **Yes** to "Authenticate Git with your GitHub credentials", then **Login with a web browser**.
4. It shows a code of eight letters and numbers. Copy it, press Enter, and the browser opens GitHub. Sign in if asked, paste the code, click **Continue**, then **Authorize**.
5. Back in the window it says "Logged in as" your username. You can close it.

✅ *Check:* tell Claude "Git is signed in". It runs one read-only check on your repository and tells you if it worked.

### C3. Make the private folder `job-kits`
Make a second **private** repository named `job-kits`, as in B2. Claude gives you the files to drag in and checks what is inside them first.

### C4. The rest
Claude follows `recruiting/automation/cloud-kits-setup.md` with you: letting Claude use `job-kits`, the task, and one test on a role you choose.

---

## For students

**Your careers team's advice comes first.** Put your own copies of their guides in `inbox/4-career-guides`, then say: "read my career guides and fit my plan to them". The AI uses them for your resume format, your
dates and your strategy. They stay on your computer. Don't upload them anywhere: they belong to your school. The advice inside this system is general and in its own words. It doesn't replace theirs.

**INSEAD's CareerGlobe.** The system can read new jobs and events there, score them for you and list the events worth your time.
1. Sign in to CareerGlobe in Chrome yourself. The system never types your password.
2. In your folder, tell Claude: "set up my school's careers site".
3. Answer two questions: may it read the site in your browser, and who registers for events, you or it. "Ask me" is the default.
4. It runs on weekdays when your computer is on and you're signed in. You can also say "check CareerGlobe".

**Another school.** Many careers sites run on the same platform, 12twenty, but this has only been tested on INSEAD's. Try it, and use the site's email alerts if it finds nothing.

**Use it fairly.** It reads what you can see yourself, for your own search. Don't pass on listings or alumni contacts, and check your school's rules on AI tools. If they say no, leave this part off: the rest works
without it.

**What to do when.** `recruiting/playbook.md` has seven stages, and a table for business school. Ask: "where am I in the playbook?"

---

## Every day, once it runs

| When | You |
|---|---|
| Morning | Open the tracker. **To dos** comes first: the top line says what is next |
| Any time | In **New Leads**, set each role to Submit, Apply or Skip. About ten minutes |
| Evening | Read the documents it prepared. Say yes, or send them yourself |
| When something happens | Tell Claude in your own words: "I messaged Sam", "call with Ada on Friday at 3", "they said no" |
| Once a week | Say "weekly review" |
| When you feel lost | Say "where am I in the playbook?" |

**Using To dos.** Tick **Done**, or change **Progress** to "Message sent" or "Call booked". At the next run, or straight away if you tell Claude, your contacts and applications are updated to match and the next
step appears. Add your own to dos on an empty row. A tick never sends anything.

---

## If something goes wrong

| What you see | What to do |
|---|---|
| The Code tab asks you to upgrade | You need a paid plan that includes Claude Code |
| "Python not found" | Install it again (A2). On Windows, tick "Add python.exe to PATH". Close and reopen the Claude app |
| No PDF is made | Install Chrome or Edge, then say "make the PDF again" |
| "I can't reach Gmail" or "Sheets" | Connect it again at [claude.ai/customize/connectors](https://claude.ai/customize/connectors), then start a new session |
| It can't open application forms | Open Chrome, click the Claude extension and sign in. Then try again |
| The morning email didn't come | In Claude, open **Scheduled**, open the task and look at its last run. Paste what it says to Claude |
| A job on your computer didn't run | The computer was asleep or the app was closed. Keep it plugged in and open, or use Part B |
| A job stopped and waited | It needed your permission. Open **Scheduled**, press **Run now**, and allow the tools it needs |
| No jobs found | Your job titles are too narrow. Say "I found nothing, help me widen my titles" |
| Too many wrong jobs | Say which ones are wrong and why. Claude changes the filters |
| To dos and another tab disagree | Say "sync my to dos" and it tells you what changed |
| "STOPPED" in a message | It noticed a problem and changed nothing. Paste the message to Claude |
| You reached your usage limit | Wait until it resets, ask for fewer kits a day, or look at a bigger plan |
| "I can't find CLAUDE.md" or the AI knows nothing about the system | The wrong folder is open. Choose the one with `CLAUDE.md` directly inside |
| CareerGlobe "not checked" | Sign in to it in Chrome, then say "check CareerGlobe" |
| Anything else | Say what you did and what you see, or paste a screenshot |

---

## Getting updates

Your copy is yours, and it holds your data. A new version never installs itself. To update:
1. Download the ZIP again, as in A4, and open it. Don't copy it over your folder.
2. In Claude, in **your** folder, say: "update my system from this folder:" and give the path of the new one. It follows `UPDATING.md`: it saves a backup, replaces only program files and
   instructions, and never touches your facts, people, applications or settings.

## Keep it private

- Once you have set it up, the folder holds your personal life. **Never upload your own folder to a public place.** To share the system, share the link to the original.
- Keep `job-scan` and `job-kits` **Private**.
- Keep the tracker open to yourself only. Share it with someone by name if you need to.
- It never types passwords, creates accounts or messages people. If something claiming to be this system asks for a password, stop.

## Stop or remove it

Pause or delete the tasks under **Scheduled** in the Claude app and at [claude.ai/code/routines](https://claude.ai/code/routines). Disconnect Gmail, Drive and Sheets where you connected them. Delete `job-scan` and
`job-kits` on GitHub (Settings, at the bottom). Then delete the folder and the tracker.
