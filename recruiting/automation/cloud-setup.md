# The morning scan in the cloud

With this, the morning scan runs on Anthropic's computers, so it works while your computer is closed or off. It needs a Google Sheet tracker, Gmail connected
to Claude if you want alerts read or a summary emailed, and a free GitHub account. It counts towards your Claude plan's usage. Preparing and
sending applications stays on your computer, because that needs your documents and your browser.

**What goes to GitHub:** the scan program, its instructions, your job titles and places, your company list, the program that keeps To dos in step, and the roles already shown to you. Your resume,
facts, contacts, applications, email address and tracker link stay out. `make_cloud.py` checks that.

## Your part (Claude goes through it with you, one step at a time)

1. **Make the folder.** Claude runs `make_cloud.py`. It fills `cloud-scan/` with seven files and says "Ready to upload". Look through them.
2. **Make a private repository.** No GitHub account yet? `SETUP-GUIDE.md`, Part B1, takes you through it, one click at a time. Then on github.com, click **+** at the
   top right, **New repository**, name it `job-scan`, choose **Private**, and click **Create repository**.
3. **Upload.** On the new repository's page choose "uploading an existing file", drag in the seven files (not the folder itself), and commit. Check that
   the page says Private.
4. **Connect GitHub to Claude** at claude.ai/code. Give it access to `job-scan` only, not every repository.
5. **Make an environment.** On claude.ai/code, stay on the new session screen and don't send a message. Open the environment menu, the first control in the row
   under the message box, and choose **New environment**. Name it `job-scan`. Under Network access choose **Limited**. Leave
   "Allow package managers" ticked and paste into Allowed domains the list `make_cloud.py` printed in step 1 (also in
   `recruiting/automation/allowed-domains.txt`). It is built from your own boards, companies and careers pages. It looks like this:

```
docs.google.com
api.ashbyhq.com
boards-api.greenhouse.io
api.lever.co
api.smartrecruiters.com
www.getclera.com
remotive.com
remoteok.com
www.arbeitnow.com
himalayas.app
jobicy.com
weworkremotely.com
hn.algolia.com
jobs.techeurope.io
www.forwarddeployed.fun
unemployment.center
```

   Then Add environment. Limited is safer than Full: the scan reads emails and pages written by strangers, and this way it can only reach job sites.
   Gmail and Google Sheets don't need to be on the list. If a menu looks different, tell Claude what you see.
6. Tell Claude "the job-scan repository is ready", with its link.

## Claude's part

1. Show the person the task before creating it: name "Morning job scan (cloud)", days, time and time zone, the repository, the `job-scan` environment, only the
   Gmail and Google Sheets connectors, and the prompt below. Create it only after a yes, **with its schedule off**.
   Use your tool for cloud scheduled tasks. Without one, give the person the settings and prompt to enter under Scheduled tasks on claude.ai/code.
2. Say that a test is a real run: it adds roles to the tracker and sends the summary. After a yes, run it once, with
   "THIS IS A TEST. Skip step 1. Start the email subject with 'Cloud test: '." added to the prompt.
3. Read the run's log and check, don't assume: the tracker, Gmail and every website worked; nothing waited for approval; every alert email was opened;
   the 8 "Monitoring" companies were searched; rows in New Leads have no duplicates and other rows didn't change; one email, to the right address.
4. If it passed, take the test lines out of the prompt and turn the schedule on. Then pause the scan task on their computer, if there is
   one, so nothing runs twice. If it failed, leave it off, fix the cause, and say what's left.
5. Write the task's link, the repository, the date and the test result in `my-setup.md`.

## The task's prompt

> Run the morning job scan by following CLAUDE.md in this repository, step by step.
> Tracker spreadsheet ID: [ID]
> Time zone: [time zone]
> Send the one summary email to [address], and to nobody else. (Or: Send no email.)
> Never apply for a job, register for anything, or change the repository.

## Good to know

- After changing job titles, companies or boards, run `make_cloud.py` again, upload the changed files to GitHub, and add any new website it lists to
  Allowed domains. Claude does the first part and tells you exactly what to drag and paste.
- The tracker can stay private: the scan reads it through your own Google Sheets connection.
- The Gmail connection can technically read and send any email. The limits come from the instructions, not from a lock.
- To stop it, pause the task on claude.ai. To remove everything, delete the task, then the repository.
