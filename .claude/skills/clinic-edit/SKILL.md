---
name: clinic-edit
description: Iris's /edit for The Clear Code Clinic. Edit a reel Fee filmed for the clinic in the house style and attach it to the post in Iris's scheduler. Use when the user types /clinic-edit or says she's dropped a clinic clip in Drive.
---

# /clinic-edit — Iris's version of /edit

Follow `.claude/skills/edit-reel/SKILL.md`, with these changes:

- **Drive folders:** "Iris - to edit" (raw clips in) and "Iris - ready to post" (finished
  videos out). Find them with `search_files`; if either is missing, create it next to
  "Cleo - to edit" (same parent folder).
- **Page:** attach the finished video to the post on **Iris's page**
  (https://claude.ai/artifact/BKU7xnMuQjsVaMZivHM89D, slug
  `538f7cde-a74d-4b37-b85d-81f4f5025258`), never Cleo's.
- **Look:** use `premium-bold-style` by default — the clinic is the deeper, more premium
  version of the brand. Keep everything client-facing and run the claims check from
  `clinic-script` on any on-screen text.
