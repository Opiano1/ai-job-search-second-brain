---
name: grade
description: Sends one draft to the reviewer subagent, which grades it against recruiting/rubric.md with fresh eyes.
---

1. Find the draft they named. If none, use the newest tagged draft in `recruiting/kits/`: not a
   `-clean` copy, `posting.md` or a debrief.
2. Hand the `reviewer` subagent only the draft's path and its kit folder. Don't summarise the
   draft or add your opinion.
3. Show the reviewer's table and its top three fixes exactly as returned.
4. Ask which fixes to apply. Apply only those, in the same file, then rewrite its `-clean` copy
   if one exists.
