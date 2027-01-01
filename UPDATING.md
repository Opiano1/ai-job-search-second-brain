# Updating someone's copy

For Claude. The person has downloaded a new version and gives its path. Their own folder holds their data: never lose or overwrite it.

1. Read this file **in the new version**. Check that the path has `CLAUDE.md` and `recruiting/automation/scan.py`, and isn't the person's own folder.
2. Copy their whole folder to a sibling named `[folder]-backup-[date]`. Confirm that it's there. Go no further without it.
3. Compare, then show a short list in plain words: what is new, what changes, what stays. Ask for a yes.
4. **Replace** with the new version: `recruiting/automation/*.py`, `cloud-instructions.md`, `cloud-setup.md`, `cloud-kits-instructions.md`, `cloud-kits-setup.md`, `submit.md`, `scam-check.md`, `school-careers.md`, `school-jobs.js`, `school-events.js`, `todo-tab.json`, `weekly-summary.json`,
   `tracker-template.xlsx`, `recruiting/automation/README.md`, `.claude/skills/`, `.claude/agents/`, `SETUP-GUIDE.md`, `HOW-IT-WORKS.md`, `SETUP-PROMPT.md`, `START-HERE.html`, `README.md`, `UPDATING.md`, `AGENTS.md`, `GEMINI.md`, `OTHER-AI-TOOLS.md`, `docs/`.
   If they changed one of these themselves, show the difference and ask.
5. **Merge, never replace:** `CLAUDE.md`, `recruiting/rubric.md`, `recruiting/cover-letter-template.md`, `config.json`, `my-setup.md`. Add what's missing, keep what is theirs.
6. **Add only if missing:** `recruiting/playbook.md`, `recruiting/events.md`, `inbox/4-career-guides/`, `recruiting/strategy.md`, `focus.md`, `pitch.md`, `coffee-chat.md`, `outreach-drafts.md`, `recruiting/automation/todo-starter.json`, `tabs.json`, `recruiting/signals.md`, `recruiting/recruiters.md`.
7. **Never touch:** `me/`, `people/`, `inbox/`, `recruiting/kits/`, `recruiting/applications/`, `recruiting/firms/`, `recruiting/tracker/`, `contact.json`, `base-resume.json`, `standard-answers.md`, `salary.md`,
   `companies.psv`, `seen.json`, `submit-queue.md`.
8. **Pipeline without Source, Date Found, Sent By and Resume Version?** Add those four headings in O1:R1 of Pipeline (or at the end of `Pipeline.csv`). Leave old rows blank: `learn.py` counts them as "Not recorded". **Strategy without the new parts?** If `recruiting/strategy.md` has no "My rule for Submit, Apply and Skip" or `focus.md` has no "Lanes", add those sections from the new version and keep everything they wrote. **To dos tab missing in their tracker?** Make it as `/setup` step 8 describes. **Weekly Summary has no column H (Rejections This Week)?** Add the counts as `/setup` step 8 describes.
9. Run `scan.py --boards` once and the To dos sync once. If their jobs run in the cloud, run `make_cloud.py` (and `make_cloud_kits.py`), and tell them which files to upload again.
10. Say what changed, what was tested and where the backup is.
