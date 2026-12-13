---
name: clinic-trending
description: Iris's /trending for The Clear Code Clinic. Pull this week's client-facing skincare news (acne, rosacea, dermatitis, what clients are reading) into Iris's page. Use when the user types /clinic-trending or asks what clients are talking about.
---

# /clinic-trending — Iris's version of /trending

Follow `.claude/skills/trending/SKILL.md`, with these changes:

- Read and write `trending`/`state` on **Iris's page**
  (https://claude.ai/artifact/BKU7xnMuQjsVaMZivHM89D, slug
  `538f7cde-a74d-4b37-b85d-81f4f5025258`), never Cleo's.
- Lean on the sources clients read: `consumer`, `research` (inflammatory skin), `bad`,
  `regulation` (product recalls, banned ingredients) and `social`. Use the trade-press
  sources only when a story affects clients directly.
- Write each "first line to film" for clients in and around Frome, not for practitioners.
