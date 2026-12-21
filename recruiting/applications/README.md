# Applications

One folder per application, named `[firm]-[role]-[city]`. The list of all of them, with status
and next step, is the Pipeline tab of the tracker.

Each folder holds:

- `record.md`: status, dates, contacts, what was discussed at each stage, what I promised.
- `submitted/`: exact copies of what went out: the resume (PDF and Word), the letter if there was one, every
  form question with the answer given, the posting as it read that day, and the confirmation.

How it works:

1. Claude makes the folder when an application starts. Drafts stay in `../kits/`,
   with every resume and letter as both a PDF to send and a Word file to edit.
2. When I submit, or say yes and Claude submits, copies go into `submitted/` the same day.
3. Files in `submitted/` are never edited afterwards. Corrections go in `record.md`.
4. After a call, an email or an interview, tell Claude. It adds a dated entry to `record.md`,
   and to the person's file in `../../people/`.
