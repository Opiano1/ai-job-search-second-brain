# Setup guide, step by step

For anyone. You don't need to know how to code. You click, copy, paste and answer questions, and Claude does the technical part.

**How to use this page.** Do Part A to get it running. That is enough for daily use. Part B makes the morning scan run while your computer is off. Part C does the same for the application
documents, and is optional. If a screen looks different from what you read here, tell Claude what you see: menus change.

| Part | What you get | What you need | Needed? |
|---|---|---|---|
| A | The whole system, on your computer | Claude, Python, Chrome, Google | Yes |
| B | New jobs every morning, computer on or off | A free GitHub account | Recommended |
| C | Resumes and letters prepared, computer on or off | The same GitHub account, and Git | Optional |

---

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
1. On the [repository page](https://github.com/Opiano1/second-brain-template), click the green **Code** button, then **Download ZIP**. You don't need a GitHub account for this.
2. Open the ZIP. You get a folder called `second-brain-template-main`.
3. Move it somewhere permanent, such as **Documents**, and rename it, for example to `job-search`.

⚠️ Don't leave it in Downloads: the daily jobs need it to stay in one place.

### A5. Put your documents in
Open the folder, then `inbox`:
- `1-resume`: every version of your resume
- `2-writing`: three to five things you wrote yourself
- `3-other`: optional. LinkedIn profile as PDF, companies you like, postings you would love

### A6. Connect Gmail, Drive and Sheets to Claude
1. Go to [claude.ai/customize/connectors](https://claude.ai/customize/connectors) and sign in with the same account.
2. Find **Gmail**, click **Connect**, choose your Google account and read what it asks for. Click **Allow** if you agree.
3. Do the same for **Google Drive** and **Google Sheets**.

Prefer not to? You can skip any of them. The system then uses files on your computer and shows its summary in the app.

### A7. Start the setup
1. In the Claude app, click **Code**, then choose the folder: the one that has `CLAUDE.md` in it.
2. Double-click `START-HERE.html` in the folder. It opens in your browser. Click **Copy the setup prompt**.
3. Paste it into the message box in Claude and press Enter.
4. Answer the questions. Claude goes one step at a time and waits for you.

**When Claude asks for permission** to run something, read what it says. Allow what fits the step you are on. You can say no and ask why.

What the setup covers: your documents, permissions, an interview about the jobs you want, your facts, your writing voice, job filters, target companies, your focus list and pitch, the tracker with its
To dos tab, your resume, a real test scan, what may be sent, and the daily jobs.

**Stopped halfway?** Open the same folder in Claude and type `continue my setup`.

### A8. The one check that matters
Open `me/facts.md` and read every line. Everything it writes about you is built from this file. Tell Claude what is wrong or missing.

✅ *Part A is done when:* the tracker opens in your browser, New Leads has real jobs in it, To dos shows your list, and `recruiting/kits` has your base resume as a PDF.

---

## Part B: the morning scan in the cloud

Your computer can be off. About twenty minutes, once. Say to Claude: **"move my morning scan to the cloud"**. It goes through these steps with you.

### B1. Make a GitHub account
Go to [github.com/signup](https://github.com/signup). Choose the **Free** plan. Confirm your email.

*What is GitHub?* A place to keep files online. A **repository** is one folder there. **Private** means only you, and the apps you allow, can see it.

### B2. Make the private folder `job-scan`
1. On github.com, click **+** at the top right, then **New repository**.
2. Repository name: `job-scan`. Choose **Private**. Click **Create repository**.
3. Claude makes the folder `recruiting/automation/cloud-scan` on your computer and checks that nothing personal is in it.
4. On the new page, click **uploading an existing file**. Drag in the seven files from that folder, not the folder itself. Click **Commit changes**.

✅ *Check:* the page says **Private** next to the name.

### B3. Let Claude read it
1. Go to [claude.ai/code](https://claude.ai/code) and connect GitHub when it asks.
2. Choose **Only select repositories** and pick `job-scan`.

### B4. Make a safe environment
Follow "Your part", step 5, in `recruiting/automation/cloud-setup.md`. It has the exact list of websites to paste. The scan can then reach only those job sites.

### B5. Tell Claude
Say: "the job-scan repository is ready", and paste its link. Claude shows you the task, creates it after your yes, tests it once and tells you what it checked.

✅ *Part B is done when:* the test has added roles to your tracker and you know the time of the next run.

---

## Part C: application documents in the cloud (optional)

Without this, resumes and letters are prepared by your computer in the evening, when it is awake. That works well. Part C is for evenings when it's off.

**Read this first:** it puts your resume, with your phone number and email, and your list of facts in a private GitHub repository. If you don't want that, skip Part C.

1. Install [Git](https://git-scm.com/downloads). On Windows, accept the choices it suggests. On a Mac, open the **Terminal** app, type `git --version` and press Enter. If it offers to install something, accept.
2. Make a second **private** repository named `job-kits`, as in B2.
3. Say to Claude: **"set up my evening kits in the cloud"**. It follows `recruiting/automation/cloud-kits-setup.md` with you.

---

## Every day, once it runs

| When | You |
|---|---|
| Morning | Open the tracker. **To dos** comes first: the top line says what is next |
| Any time | In **New Leads**, set each role to Submit, Apply or Skip. About ten minutes |
| Evening | Read the documents it prepared. Say yes, or send them yourself |
| When something happens | Tell Claude in your own words: "I messaged Sam", "call with Ada on Friday at 3", "they said no" |
| Once a week | Say "weekly review" |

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
