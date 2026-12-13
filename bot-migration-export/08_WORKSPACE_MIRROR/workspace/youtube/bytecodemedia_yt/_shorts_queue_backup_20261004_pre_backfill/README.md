# ByteCode Media YouTube Shorts repost queue

Reposts already-published @bytecodemedia IG/FB Reels as public YouTube Shorts, 2/day (14:00 and 23:00 PKT).

- Folders `NN-<slug>/`: reel.mp4, cover.png, meta.json (title, description, tags, playlist, category, made_for_kids, language, duration_s, sha256, warnings, blocked).
- `uploaded_log.json`: slug, source_path, sha256, youtube_url, uploaded_at.

## Each run
1. `python3 queue_tool.py status`
2. `python3 queue_tool.py next` (stages new published reels from /workspace/instagram/reels/*/out/ once backlog is done; skips _archive, OLD*, DO-NOT-UPLOAD, duplicates by slug/sha256; blocks non-vertical or >180s)
3. Upload in YouTube Studio: meta title/description/tags, Science & Technology, not made for kids, English, playlist, Public. Desktop Studio can't set a custom Short thumbnail.
4. `python3 queue_tool.py mark <slug> <youtube_url>`

/workspace/instagram is read-only. Test options: `--queue-dir DIR --reels-root DIR`.
