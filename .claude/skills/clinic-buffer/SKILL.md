---
name: clinic-buffer
description: Iris's scheduler for The Clear Code Clinic. Send the posts Fee approved on Iris's page to Buffer (free plan) for the clinic's Instagram and TikTok, and pull simple clinic stats back. Use when the user types /clinic-buffer, /clinic-buffer send, /clinic-buffer stats, or asks to schedule clinic posts.
---

# /clinic-buffer — Iris's page → Buffer

The clinic uses **Buffer's free plan**, not Metricool (Metricool's free plan only covers
@theclearcode_, which stays with Cleo). Buffer is reached with the Buffer connector tools
(`mcp__Buffer__*`). Account: theclearcodeprotocol@gmail.com, organisation "My organization"
(`6b1ef269cc529a4dd77bcdd5`), timezone Europe/London. Connected 13 Dec 2026: Instagram
@theclearcode_clinic (business, channel `6b1ef3e6ce80d47a49a2183d`) and TikTok
@theclearcode_clinic (channel `6b1ef468ce80d47a49a21d00`). Still confirm with `list_channels`
before sending, in case one was reconnected.

Iris's page: **https://claude.ai/artifact/BKU7xnMuQjsVaMZivHM89D** (slug
`538f7cde-a74d-4b37-b85d-81f4f5025258`). Its data is in that page's database (collections
`calendar` and `posts`), read and written with the ArtifactData tool. Never touch Cleo's page.

## Free plan limits — respect them
- Up to 3 channels, and **10 scheduled posts per channel at a time**. Before sending, count
  the channel's `scheduled` posts with `list_posts`; if a send would go over 10, send the
  soonest ones and tell Fee which wait for the next run.
- Instagram must be a Creator or Business account, TikTok a business profile.
- No first comments (paid feature).

## send — approved posts → Buffer
Only posts Fee approved on Iris's page go out. Never approve one yourself.

1. `get_account`, then `list_channels` for organisation `6b1ef269cc529a4dd77bcdd5`. Map each
   platform to its channel by `service` (instagram, tiktok, facebook). If there are no
   channels, stop and say: "the clinic's Instagram isn't connected in Buffer yet."
   Never guess a channel id.
2. ArtifactData `list` on Iris's `posts`. Keep only `status: "approved"`, with
   `scheduledFor` in the future. Skip any edited since approval (its `approvalKey` no longer
   matches — run `node dashboard/scripts/online/approval-key.mjs` logic, or if unsure, treat
   it as needing re-approval) and set those back to `pending_approval` with `if_version`.
3. For each post and each of its platforms with a connected channel:
   - Upload each media link with `upload_asset` (wait until ready with `list_assets`).
   - `create_post` with `channelId`, `schedulingType: "notification"` (a reminder, so Fee posts from the Buffer app and adds audio and the location),
     `mode: "customScheduled"`, `dueAt` = `scheduledFor` in UK time with its offset,
     `text` = that platform's caption, the assets, and:
     - Instagram reel (one video): `metadata.instagram = {type: "reel", shouldShareToFeed: true}`;
       carousel (2–10 images): `{type: "post", shouldShareToFeed: true}`.
     - TikTok: `metadata.tiktok = {isBrandOrganic: true}` (it promotes Fee's own clinic).
   - On success record `results.<platform> = {ok: true, id, at: now}`; on error record
     `{ok: false, error}` and don't retry with changed content.
   - A platform with no Buffer channel: `{ok: false, error: "<platform> isn't connected in buffer"}`.
4. ArtifactData `update` each post with its `results` (`if_version`). When every platform has
   a result and at least one is ok, set `status: "in_metricool"` (the page's existing
   "scheduled" state) and set its calendar entry to `status: "scheduled"`.
5. Reply in plain words: what's scheduled (title, platform, UK time), what was skipped and
   why, and how many of the 10 free slots each channel now uses.

## stats — clinic numbers
`get_aggregated_post_metrics` for the organisation over the last 30 days (the free plan only
allows 31 days back). Tell Fee posts, reactions, comments and reach if given. Never invent
numbers. Analytics on Iris's page stay empty on the free plan; that's expected.
