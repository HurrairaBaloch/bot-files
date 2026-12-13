# 2026-10-21 tech expert submissions (send each with SendToAgent, priority true, to eb715426-dd42-4bed-be09-a2dcd259efbc)

## MESSAGE 1 — ig_10:00 (hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-21 10:00 PKT. NOT published; holding for your verdict.
- Title: Why 127 == 127 but 128 != 128 in Java (Interview Question #21)
- MP4: /workspace/instagram/reels/reel-java-integer-cache-128/out/reel.mp4
- sha256: be588054bd8da818fa6d08ea8c783b37a29f259fe97fc4adf305fc3576273418
- Evidence folder: /workspace/instagram/reels/reel-java-integer-cache-128/evidence/ (EVIDENCE_PACK.json + README.md; required_ok true; frames t0.0s/t1.0s/t6.0s + 0-3s, segment mids, scene changes, last; ffprobe; ebur128; black/freezedetect; transcript + whisper words + SRT; scene cuts; sandbox_code_run.txt; similarity_and_watermark.json; hooks.txt; keywords.json; cover.png; caption_seo.txt; first_comment.txt)
- 54.6s, 1080x1920 H.264/AAC 30fps. Loudness -14.6 LUFS, TP -1.5 dBFS. 0 black, 0 freezes >=2s.
- Style: quiz (v4 versus/redteal) — previous IG Reel was code (Python list copy), previous Reel overall whiteboard (var loop). Kokoro af_heart 0.82.
- Frame 0: "Java: 128 == 128 prints false" + kicker "Interview Question #21" (names Java, concrete false on frame 0, no fade-in). Sub "but 127 == 127 is true" at ~1.8s. Demo starts 5.58s; real output true / false visible ~6.3s.
- Order: hook -> real output -> hotel-with-ready-rooms analogy -> == compares objects -> cache -128..127, 128 makes two new objects -> fix .equals() (true) -> == vs .equals() recap -> CTA (recap text on screen) -> loop. Line 2 opens on the proof ("Run it: 127 prints true. 128 prints false.").
- Code check C1: PASS. Temurin 17.0.20.1, assets/run_demo.sh compiles+runs assets/CacheDemo.java (every shown line is in it, real System.out.println, no helper): true / false / true. Facts: JLS 17 §5.1.7 (boxing cache -128..127 guaranteed), Integer.valueOf javadoc, JLS §15.21.3; note in sources: upper bound can be raised with -XX:AutoBoxCacheMax, Reel states the default.
- Known cosmetic: hook card stamp "WHY 128?" overlaps the sub line at ~3.4-5.6s (same versus Big layout as the approved 2026-10-20 SQL COUNT Reel).
- Cover: JAVA INTEGER CACHE TRAP (custom out/cover.png, generic Lucide icon, no vendor logos, no watermark).
- Caption:
  Java Integer cache: why 127 == 127 is true but 128 == 128 is false (Interview Question 21)
  Okay, this one looks like a Java bug, but it isn't. == checks if two Integers are the same object, and Java only reuses cached objects from -128 to 127. Compare values with .equals().
  Send this to the Java dev who compares IDs with ==. One word: equals or ==?
  
  Full deep dive on YouTube: https://youtu.be/EqL0rSYmgjo
  
  #programming #coder #softwaredeveloper #learntocode #100daysofcode
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/EqL0rSYmgjo
- First comment: Quick one: equals or ==? Answer in one word 👇 / Save this for your next interview and send it to a dev friend.
- Hook (auto-picked stakes_address, 5 scored variants in hooks.txt): "Your Java ID check passed tests, then failed at 128. Why?" (62, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame_check PASS, early_payoff_check PASS, growth.retention PASS, C4 variety PASS, safe zone PASS, sync PASS. AI voice: AI label on at publish.
Please reply APPROVE / REVISE / BLOCK for sha256 be588054bd8da818fa6d08ea8c783b37a29f259fe97fc4adf305fc3576273418.

## MESSAGE 2 — fb_10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-21 10:30 PKT. NOT published; holding for your verdict.
- Title: What HTTP 429 and Retry-After mean for your API (Interview Question #22)
- MP4: /workspace/instagram/reels/reel-http-429-retry-after/out/reel.mp4
- sha256: bcc01ba12bb2d54e6b45e663b926b73d5b6eec3f91e4c8fb204aeacef32cf1f8
- Evidence folder: /workspace/instagram/reels/reel-http-429-retry-after/evidence/ (EVIDENCE_PACK.json + README.md; required_ok true; frames t0.0s/t1.0s/t6.0s + 0-3s, segment mids, scene changes, last; ffprobe; ebur128; black/freezedetect; transcript + whisper words + SRT; scene cuts; sandbox_code_run.txt; similarity_and_watermark.json; hooks.txt; keywords.json; cover.png; caption_seo.txt; first_comment.txt)
- 54.9s, 1080x1920 H.264/AAC 30fps. Loudness -14.5 LUFS, TP -1.2 dBFS. 0 black, 0 freezes >=2s.
- Style: code (v4 full-screen IDE, dark) — previous FB Reel whiteboard (var loop), previous Reel overall = today's IG quiz. Kokoro af_heart 0.82.
- Frame 0: "HTTP 429: 3 calls blocked" + kicker "HTTP · Interview Question #22" (no fade-in). Sub "429, 429, 429" at ~1.9s. Demo starts 5.40s; terminal output 200 / 429 typing from ~5.9s (on screen at the 6.0s frame).
- Order: hook -> real output (200 429 429 429) -> ticket-counter analogy -> 429 = Too Many Requests, this API allows 1/s -> reply says Retry-After: 1, retry sooner = 429 again -> fix: sleep Retry-After then retry (200 x4) -> retry now vs wait recap -> CTA (recap on screen) -> loop.
- Code check C1: PASS. Node v20.19.2, assets/run_demo.mjs runs demo.mjs + fix.mjs against a real local http server (assets/server.mjs: 1 request/s, 429 + Retry-After: 1): 200 429 429 429 / 200 200 200 200. All shown lines are in assets/all_shown.mjs (demo.mjs + fix.mjs); sleep is defined on screen by the comment line "// sleep: node:timers/promises" (fix.mjs imports setTimeout as sleep from node:timers/promises). Facts: RFC 6585 §4, RFC 9110 §10.2.3 (Retry-After = seconds or HTTP-date), MDN 429; scope note: demo API limit is ours, real APIs vary.
- Cover: HTTP 429 RETRY-AFTER (custom out/cover.png, generic Lucide icon, no vendor logos, no watermark).
- Caption:
  429 Too Many Requests: why retrying right away keeps failing (Interview Question 22)
  The API allows 1 call per second. The 429 reply has a Retry-After header that says how long to wait. Wait that long, then retry.
  Comment one word: when your API gets a 429, retry or wait?
  
  Full deep dive on YouTube: https://youtu.be/0YzZpwNnViw
  
  #coding #developer #webdeveloper #softwareengineer #technology
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/0YzZpwNnViw
- First comment: Quick one: retry or wait? Answer in one word 👇 / Save this for your next interview and send it to a dev friend.
- Hook (auto-picked specific_problem, 5 scored variants in hooks.txt): "Your app retried a 429 instantly and failed again. Why?" (61, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame_check PASS, early_payoff_check PASS, growth.retention PASS, C4 variety PASS, safe zone PASS, sync PASS. AI voice: AI label on at publish.
Please reply APPROVE / REVISE / BLOCK for sha256 bcc01ba12bb2d54e6b45e663b926b73d5b6eec3f91e4c8fb204aeacef32cf1f8.

## MESSAGE 3 — fb_14:00 (hold deadline ~13:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_14:00 (Facebook only), scheduled 2026-10-21 14:00 PKT. NOT published; holding for your verdict.
- Title: Why your SQL index isn't used (function on the column) (Interview Question #23)
- MP4: /workspace/instagram/reels/reel-sql-index-function-on-column/out/reel.mp4
- sha256: ea226fa2958799dd47c9918711a3dd310b53f59b79c2a6c29a87978fc8e30a15
- Evidence folder: /workspace/instagram/reels/reel-sql-index-function-on-column/evidence/ (EVIDENCE_PACK.json + README.md; required_ok true; frames t0.0s/t1.0s/t6.0s + 0-3s, segment mids, scene changes, last; ffprobe; ebur128; black/freezedetect; transcript + whisper words + SRT; scene cuts; sandbox_code_run.txt; similarity_and_watermark.json; hooks.txt; keywords.json; cover.png; caption_seo.txt; first_comment.txt)
- 53.5s, 1080x1920 H.264/AAC 30fps. Loudness -14.6 LUFS, TP -1.4 dBFS. 0 black, 0 freezes >=2s.
- Style: whiteboard (v4 doodle/grid) — previous FB Reel = same-day fb_10:30 code; previous Reel overall code, so no whiteboard twice. Kokoro af_heart 0.82. Day's 3 Reels = quiz / code / whiteboard.
- Frame 0: "SQL index skipped: 100,000 rows read" + kicker "Interview Question #23" (names SQL + a concrete number). Sub "plan: SCAN users" at ~2s. Demo starts 5.60s; real plan SCAN users in the demo.
- Order: hook -> real plan (SCAN users) -> phone-book analogy -> index stores plain email -> lower(email) is a new value, every row checked -> fix: index on lower(email) -> SEARCH users USING INDEX idx_lower -> scan vs search recap -> CTA (recap on screen) -> loop.
- Code check C1: PASS. Python sqlite3 (SQLite 3.46.1), assets/run_demo.py: users table, 100,000 rows, idx_email; broken.sql -> SCAN users; plain email = -> SEARCH ... COVERING INDEX idx_email; fixed.sql (CREATE INDEX idx_lower ON users(lower(email))) -> SEARCH users USING INDEX idx_lower (<expr>=?). Facts: SQLite expridx + eqp docs, PostgreSQL 11.7 indexes on expressions, MySQL 8.0.13+ functional key parts.
- Cover: SQL INDEX IGNORED (custom out/cover.png, generic Lucide icon, no vendor logos, no watermark).
- Caption:
  SQL index not used? Why lower(email) makes your query scan every row (Interview Question 23)
  The index stores email as written. lower(email) is a new value it never stored, so SQL reads every row. Index the same expression instead.
  Send this to whoever owns your login query: does it scan or search?
  
  Full deep dive on YouTube: https://youtu.be/EQ4_VQ7Ktyc
  
  #codinglife #programmer #computerscience #tech #developer
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/EQ4_VQ7Ktyc
- First comment: Quick one: scan or search? Answer in one word 👇 / Save this for your next interview and send it to a dev friend.
- Hook (auto-picked specific_problem, 5 scored variants in hooks.txt): "Your query wraps email in lower, and the SQL index stops working. Why?" (58, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame_check PASS, early_payoff_check PASS, growth.retention PASS, C4 variety PASS, safe zone PASS, sync PASS. AI voice: AI label on at publish.
Please reply APPROVE / REVISE / BLOCK for sha256 ea226fa2958799dd47c9918711a3dd310b53f59b79c2a6c29a87978fc8e30a15.
