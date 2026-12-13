# ByteCode Media YouTube Shorts repost queue

Reposts already-published @bytecodemedia IG/FB Reels as public YouTube Shorts, 2/day (14:00 and 23:00 PKT).

- Folders `NN-<slug>/`: reel.mp4, cover.png, meta.json (title, description, tags, playlist, category, made_for_kids, language, duration_s, sha256, warnings, blocked; optional `aliases`).
- **Upload order = folder number.** `next` returns the lowest-numbered folder that isn't in uploaded_log.json (by slug, alias or sha256) and isn't blocked. To reorder, renumber folders (do it in a copy and swap the whole dir, so a scheduled `next` never sees a half-renamed queue). New reels staged by the scan get max number + 1.
- `uploaded_log.json`: slug, source_path, sha256, youtube_url, uploaded_at.

## Each run
1. `python3 queue_tool.py status`
2. `python3 queue_tool.py next` (stages new published reels from /workspace/instagram/reels/*/out/ once backlog is done; skips _archive, OLD*, DO-NOT-UPLOAD, duplicates by slug/sha256; blocks non-vertical or >180s)
3. Upload in YouTube Studio: meta title/description/tags, Science & Technology, not made for kids, English, playlist, Public. Desktop Studio can't set a custom Short thumbnail.
4. `python3 queue_tool.py mark <slug> <youtube_url>`

## FB backfill (added 2026-10-04)
7 older Facebook-only Reels from `/workspace/instagram/reels/_fb_backfill/<slug>/` (720x1280 Business Suite downloads, no PUBLISHED.json, cover.png = 2.5s hook frame upscaled to 1080x1920), interleaved best-first with the recent reels:
01 401-vs-403 (uploaded), 02 git-reflog, 03 sql-injection-login, 04 java-hashmap, 05 what-happens-when-you-type-a-url, 06 sql-null-not-in, 07 tcp-vs-udp-video-calls, 08 async-await-foreach, 09 sql-vs-nosql-choose, 10 react-stale-closure, 11 n-plus-1-query-v5, 12 prompt-injection, 13 nestjs-race-condition.
Each backfill meta lists its reels/<project> folder in `aliases` (e.g. reel-git-reflog-recover) so the post-backlog scan won't re-stage the same video if that project ever gets an out/ build. The scan still skips `_fb_backfill`, `_archive` and any name starting with `_`.
Custom thumbnails can't be set until the channel is phone-verified (and not from desktop Studio for Shorts), so cover.png is a reference only.

/workspace/instagram is read-only. Test options: `--queue-dir DIR --reels-root DIR`.
