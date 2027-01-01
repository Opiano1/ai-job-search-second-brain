# Application kits in the cloud (optional)

With this, resumes, letters and form answers are prepared in the evening even when your computer is off. It never applies for anything. Do it after the morning scan works in the
cloud (`cloud-setup.md`), because it uses the same GitHub account and environment.

**Think about this first.** The files go to a **private** GitHub repository, and they include your resume with your phone number and email, your facts and how you write. Work permits, pay,
your contacts and the tracker's address stay on your computer: `make_cloud_kits.py` leaves them out and checks. If you would rather keep your resume on your computer, skip this page.
Kits are then prepared on your computer in the evening, as before.

## Your part

0. Install Git and sign it in to GitHub: `SETUP-GUIDE.md`, C1 and C2. Claude checks both before going on.
1. Claude runs `make_cloud_kits.py`. Read `cloud-kits/facts.md` and `cloud-kits/contact.json` yourself. Are you fine with these in a private repository?
2. On github.com: **+**, **New repository**, name `job-kits`, choose **Private**, **Create repository**. Then "uploading an existing file", drag in the 16 files, **Commit changes**. Check that
   the page says Private.
3. On GitHub: your picture, **Settings**, **Applications**, find **Claude**, **Configure**, add `job-kits` to the repositories it can use, **Save**.
4. On claude.ai/code, open the `job-scan` environment for editing and add `apply.workable.com` to Allowed domains.
5. Tell Claude "job-kits is ready", with its link.

## Claude's part

1. Show the person the task before creating it: "Evening application kits (cloud)", days, time and time zone (an hour before the job on their computer), the repository, the `job-scan` environment, only the
   Gmail and Google Sheets connectors, and the prompt below. Create it only after a yes, **with its schedule off**.
2. Test it on one role they choose, after a yes: a test is a real run. Check the run's log, the kit, the tracker row, the email, and that nothing else changed.
3. On their computer: `collect_kits.py https://github.com/[account]/job-kits`. It needs Git, signed in as in `SETUP-GUIDE.md` C2. If it says it could not collect, check `gh auth status` and take them through C2 again. It checks every kit against their own facts and makes the PDFs. Open one resume together.
4. Passed: turn the schedule on. Change the kits job on their computer so it first collects cloud kits, then prepares what is left. Write the links and the test date in `my-setup.md`. Failed: leave it
   off, fix the cause, say what is left.

## The task's prompt

> Prepare the evening application kits by following CLAUDE.md in this repository, step by step.
> Tracker spreadsheet ID: [ID]
> Time zone: [time zone]
> Send the one summary email to [address], and to nobody else. (Or: Send no email.)
> Never apply for a job, message anyone, or push to any branch except claude/kits.

## Good to know

- At most 6 kits an evening. Some job sites don't show their form questions, so those answers wait for your computer or for you.
- After changing your facts, voice, focus list, base resume or letter template: run `make_cloud_kits.py` again and upload the changed files.
- To stop it, pause the task on claude.ai. To remove everything, delete the task, then the repository.
