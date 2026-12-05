---
name: script
description: Write a short-form reel or carousel script for the clear code. (@theclearcode), then put it on the online dashboard's content calendar with its date, time, platforms, hook, angle, CTA and captions. Use when the user types /script (with a topic, a --hook from the hook vault, or nothing to take the next queued hook) or asks for a reel/carousel script.
---

# /script — write a script and put it on the calendar

The dashboard lives online at **https://claude.ai/artifact/C377BSo7rK7oopk2gX1C1K**, and the
user opens it on an iPad. Its data is in that page's database: read and write it with the
**ArtifactData** tool (`url` = that link). Collections used here:
- `hooks`: the hook vault
- `scriptQueue`: hooks sent by "use this", one doc per hook id
- `calendar`: one doc per piece
- `trending`/`state`: the news

## Inputs

All are optional; ask only if there's no topic, no `--hook` and an empty queue.

- a topic: `/script context windows`
- `--hook "<template>" --from <hookId>`: sent by the hook vault's "use this" button
- `--date YYYY-MM-DD`, `--time HH:MM`, `--format reel|carousel`, `--platforms instagram,tiktok`

**No topic and no `--hook`:** use ArtifactData `list` on `scriptQueue` and take the oldest
item by `queuedAt`. It holds a hook template, the original transcript and its niche.

**After using a queued hook (or a `--from` hook):** ArtifactData `delete` that
`scriptQueue` document (its id is the hook id), with `if_version`.

## 1. Pick the hook

- **If a hook template was given:** fill its `[slots]` for this topic and keep the template's
  structure. For example, "[x] just killed [y]" becomes "this protocol just killed the one-size-fits-all acne plan".
  Use the original transcript only to understand why the template worked.
- **If no template was given:**
  1. ArtifactData `list` on `hooks`, favouring high-`views` templates in a relevant niche.
  2. ArtifactData `get` on `trending`/`state`, taking items tagged `"hook potential"` first.
  3. Write 3 options and choose the strongest.
- Write hooks for strangers, not followers: name a problem a specialist has right now ("your
  client stopped their retinol after 2 weeks. here's what to say"), not a label or an in-joke.
  November reels lost 65–84% in the first 3 seconds; the best held (65%) was a direct question.
- Balance the calendar about 2 value posts (Clear Evidence tips, client explanations, myth
  busters) to 1 promo post (Protocol, offers). Don't reuse a hook's wording from the last month.
- **Remakes and repurposes go 4–6 weeks after the original** (user, 5 Dec 2026: "so it doesn't feel
  repetitive"). A carousel, re-cut or new version made from an earlier reel is never scheduled
  within 4 weeks of it, and gets a fresh hook and cover. Instagram trial reels are the exception:
  they only reach non-followers, so they can go out within days.
- Every hook: under 12 words, lower-case, in the brand voice (`brand/BRAND.md`: between
  professional and playful, feminine, bold, warm).
- The audience is skin and acne specialists and clinic owners: The Clear Code Protocol
  helps them build and run acne programmes in their clinics. Make no medical claims and
  promise no skin results.

## 2. Write the script

Write the script as Markdown. It goes on the calendar entry's `script` field (step 3), which the
dashboard's side panel shows. Also save a copy to `content/scripts/<date>-<slug>.md` in the repo
as a backup:

```markdown
---
title: <lower-case title>
date: YYYY-MM-DD
time: "HH:MM"
format: reel            # or carousel
platforms: [instagram, tiktok]
hook: <the hook, exactly as spoken / slide 1>
angle: <one sentence: the take or visual idea that makes it different>
cta: <the closing ask: save / follow / comment "x">
from_hook: <hookId, if one was used>
---
## hook (0–3s)
## setup (3–10s)
## body (10–45s)        — 3 beats max, one idea each
## cta (last 3s)
## on-screen text
## b-roll / visuals
```

For a reel, the spoken script runs 45–60 seconds (about 130–160 words).

For a carousel, use `## slide 1` … `## slide N` sections instead (6–10 slides, slide 1 = the
hook, last slide = the CTA). Carousels go to Instagram, and to TikTok only if asked, as a
photo post.

## 3. Put it on the content calendar

**Date and time:**
- Use `--date`/`--time` if given.
- Otherwise use the next date after today with no `calendar` entry, at 18:00 (12:30 for
  carousels).

**Add the entry:** ArtifactData `set` on `calendar`/`cal_<8 random hex>` (a new document, so no
`if_version`) with:

```json
{ "id": "cal_…", "date": "YYYY-MM-DD", "time": "18:00", "title": "...", "format": "reel",
  "platforms": ["instagram","tiktok"], "hook": "...", "angle": "...", "cta": "...",
  "status": "scripted", "source": "script", "script": "## hook (0–3s)\n...",
  "captions": { "instagram": "...", "tiktok": "..." } }
```

**Re-running /script** for the same title and date updates that entry: `get` it, then `set`
it with `if_version`.

**Captions:** add a `captions` object to the entry, with one caption per platform in
`platforms`. You write these yourself; the user's Claude subscription covers it, so no API
key is needed.
- **instagram:** the hook as the first line, 2–4 short lines delivering the angle, then the
  CTA ("link in bio" works here). For a carousel, add "swipe →".
  - **No hashtags** (the user's rule). Instead, write the search keywords into the sentences
    so Instagram search finds the post. Name the audience and the topic in plain words, two
    to four of them per caption, without stuffing:
    - audience: skin specialist(s), acne specialist(s), aesthetician(s), skin therapist,
      skin clinic / clinic owner(s)
    - topic: acne programme, acne treatment (plan), acne clients, acne consultation, client
      retention, evidence-based skincare, plus the post's own subject (e.g. vitamin c serum,
      rosacea, microneedling for acne scars)
- **tiktok:** the hook in one line, one line of angle, the CTA, then 2–3 hashtags from
  `#acnespecialist #skinspecialist #acnetreatment #skinclinic #theclearcode`. Under 300
  characters. The TikTok account is personal, so it has **no bio link**: never write "link
  in bio" there. Write "waitlist link on our instagram @theclearcode_" (or "link on our
  instagram @theclearcode_" when it isn't the waitlist).
- Write them lower-case, in the same voice. Captions in the entry are used as-is when the
  user clicks "schedule" in the scheduler.

The scheduler picks the entry up under "ready to schedule", with your captions. Nothing posts
until the user approves it and runs `/metricool send`.

## 4. Reply

Include:
- the hook, plus the 2 runners-up if you wrote options
- the calendar slot (date, time, platforms)
- whether a queued hook was used and removed from the queue
