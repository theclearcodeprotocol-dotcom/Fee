---
name: clinic-metricool
description: Iris's /metricool for The Clear Code Clinic. Pull the clinic's Instagram and TikTok analytics into Iris's page and send posts the user approved on Iris's scheduler to Metricool. Use when the user types /clinic-metricool, /clinic-metricool pull or /clinic-metricool send.
---

# /clinic-metricool — Iris's version of /metricool

> **Not in use (13 Dec 2026):** Metricool's free plan only covers @theclearcode_, so the clinic
> schedules through Buffer instead. Use `/clinic-buffer`. Keep this file only in case Fee
> upgrades Metricool later.

Follow `.claude/skills/metricool/SKILL.md`, with these changes. Where they disagree, this file
wins.

- **Page:** Iris's dashboard **https://claude.ai/artifact/BKU7xnMuQjsVaMZivHM89D** (slug
  `538f7cde-a74d-4b37-b85d-81f4f5025258`), never Cleo's.
- **Brand:** call `getBrandSettings` first and use the **clinic's** brand — any brand that is
  not `theclearcode_` (id `7976989`). If there is no clinic brand yet, stop and tell the user
  in plain words: "the clinic's Instagram isn't in Metricool yet, so I can't pull or send.
  Add it as a second brand in Metricool, then try again." Never post clinic content to
  `7976989`.
- **Pull, kept apart from Cleo's files:** don't write into `dashboard/data/`. Copy the
  dashboard first and work in the copy:
  `rm -rf /tmp/clinic-dash && cp -r dashboard /tmp/clinic-dash`, then save the raw Metricool
  responses into `/tmp/clinic-dash/data/metricool/`, get Iris's `analytics`/`instagram` and
  `analytics`/`tiktok` into `/tmp/clinic-dash/data/online/` and copy them to
  `/tmp/clinic-dash/data/analytics.json` and `analytics-tiktok.json`, run
  `npm run -s metricool:import` inside `/tmp/clinic-dash`, then write the results back to
  Iris's page. Never commit anything from this pull.
- **Send:** save Iris's `posts` under `/tmp/clinic-dash/data/online/posts` and run
  `METRICOOL_BRAND=<clinic brand id> node scripts/online/posts-ready.mjs data/online/posts`
  inside `/tmp/clinic-dash`, so every item carries the clinic's `blogId`. Check each `blogId`
  before sending; never send one that says `7976989`. Everything else in send is the same: only posts
  Fee approved, never approve one yourself.
