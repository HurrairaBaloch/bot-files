# REVIEW PACK: Database Indexing long video (v1)

- **File:** /workspace/youtube/bytecodemedia_yt/longform/database-index-slow-query/video.mp4
- **sha256:** `b58085087e74505696da49668b782339df42f46360b84251348a32e83e793478`
- **Duration:** 198.35 s (3:18), 1920x1080, 30 fps, h264 + aac 48 kHz mono
- **Loudness:** I = -14.4 LUFS, true peak -1.4 dBFS (evidence/loudness_ebur128.txt)
- **Black/freeze:** none (evidence/black_freeze.txt is empty). Silence gaps (<-40 dB, >=0.7 s): 0
- **Voice:** Kokoro-82M af_heart (local). Music/SFX: the channel's existing licensed pack (pipeline/assets/LICENSES.md). No AI people, so no AI-person disclosure needed.
- **Code font:** JetBrains Mono rendered with PIL BASIC layout (ligatures off)
- **Proposed publish:** 17:00 PKT today, only after APPROVE for this sha256

## C1: real benchmark (evidence/bench.sql, evidence/bench_raw.txt)
PostgreSQL 17.11 on the box, table `users` with 10,000,000 rows (1012 MB). Query: `SELECT * FROM users WHERE email = 'user7654321@mail.com'`. Default settings, warm cache, 3 runs each.
| | Plan | Execution Time (3 runs) |
|---|---|---|
| Before | Parallel Seq Scan (2 workers, Rows Removed by Filter 3,333,333 per process) | 242.8 / **227.9** / 225.1 ms |
| CREATE INDEX idx_users_email | built in 4.16 s, index size 387 MB | |
| After | Index Scan using idx_users_email | **0.077** / 0.008 / 0.005 ms |
On screen we show 227.915 ms vs 0.077 ms (the conservative first post-index run). Ratio 227.915/0.077 = 2,960x (narration says "almost three thousand times").
Honest note: this run did not reach "several seconds". I kept the real numbers instead of slowing the server down artificially, so the title uses 228 ms to 0.08 ms and 2,960x.
Timer note: the on-screen timer counts up to the real value over about 2 s. It's an animation of the measured number labelled "query time (real run)", not wall-clock time.

## Hook (demo-open, A/B variant A)
- The 0 s frame shows the full sentence "228 ms to find ONE email in 10 million rows" above a live psql terminal with a spinning timer. A red Seq Scan line appears at about 1 s, then CREATE INDEX is typed, then a green Index Scan at 0.077 ms (about 0:20).
- First line: "Your database is wasting 228 milliseconds to find one email in 10 million rows. Why? And how does one line make it zero point zero eight milliseconds?" hookscore: 74 STRONG on the hook sentences. On the first 2 caption sentences YAS gives 69 WORKABLE. Both are >=60.
- A/B log: this is **variant A (demo open)**. The next long video uses the current intro. Log AVD and % still watching at 0:30 at 48h.

## C2 content check
Book-index analogy, B-tree (root to leaf, about 4 levels at 10M rows), EXPLAIN ANALYZE (Seq Scan vs Index Scan), the PK index created automatically, costs (writes, 387 MB of disk, low-selectivity columns often skipped), composite (country, city) leftmost-prefix and column order, interview answer, recap.

## Frames / evidence
- frames/: 0, 1, 2, 3, 15, 30 ... 195, 198.25 s (fresh from this mp4). contact_sheet.png
- captions.srt (101 cues), audio/words.json (word timestamps), timeline.json (scene cuts: 0, 26.1, 38.7, 53.1, 65.9, 81.5, 92.7, 106.3, 119.5, 138.2, 160.0, 177.2, 189.3)
- YAS_REPORT.md: title 98, hook 69, chapters VALID (12), 0 dead-air gaps in the mp4

## Packaging
- **Title:** Database Indexing Explained: 1 Line, 2,960x Faster Query (title.py 98)
- Alt 1: Missing Index? Why Your SQL Query Scans 10 Million Rows (100, but the search phrase isn't first)
- Alt 2: SQL Index Explained: Same Query, 228ms to 0.08ms (84, repeats thumb A)
- **Thumbnails (Test & Compare):** thumb_real_A.png "228ms to 0.08ms" (red server room), thumb_real_B.png "2,960x FASTER" (green stopwatch). Photoreal sd-turbo bg + thumbgen photo. Checked at 168x94 (thumb_grid_check.png). sha256 values are in thumbs.sha256
- Description: upload_description.txt (line 1 contains "database indexing explained", chapters, watch-next EQ4_VQ7Ktyc + NS1a8GLcyao, subscribe, Follow line, comment question, hashtags)
- Tags: upload_tags.txt (13)
- Not made for kids.

## Known nits
- The B-tree scene (0:53) is a simple 4-box flow, not a full tree diagram.
- The end-screen box is empty on purpose, for the Studio end-screen element.
