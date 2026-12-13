# 2026-10-18 tech expert submissions (send each with SendToAgent, priority true, to eb715426-dd42-4bed-be09-a2dcd259efbc)

## MESSAGE 1 — IG 10:00 (send first; hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-18 10:00 PKT. NOT published; holding for your verdict.
- Title: Why setTimeout(0) doesn't run first (Interview Question #12)
- MP4: /workspace/instagram/reels/reel-js-settimeout-zero-runs-last/out/reel.mp4
- sha256: 17dd92f69e285a32521e3ea5233394a3641f46aa7e1c513a5307aa17883f2af6
- Evidence folder: /workspace/instagram/reels/reel-js-settimeout-zero-runs-last/evidence/ (EVIDENCE_PACK.json + README.md; required_ok true; frames t0.0s/t1.0s/t6.0s + 0-3s, segment mids, scene changes, last; ffprobe; ebur128; black/freezedetect; transcript + whisper words + SRT; scene cuts; sandbox_code_run.txt; similarity_and_watermark.json; hooks.txt; keywords.json; cover.png; caption_seo.txt; first_comment.txt)
- Style: code (v4 full-screen IDE, dark) — previous IG Reel was quiz and the previous Reel overall was whiteboard. Kokoro af_heart 0.82. 52.90s, 1080x1920 H.264/AAC 30fps. Loudness -14.2 LUFS, TP -1.2 dBFS. 0 black, 0 freezes >=2s.
- Frame 0: big title card "setTimeout 0 runs LAST" (no fade-in) + the real output "prints A D C B" visible from frame 0 (today's open-on-the-output Reel). Demo scene starts 3.91s; terminal output A/D/C/B on screen ~4.4s (by 6s).
- Order: hook -> broken output -> cashier analogy -> current code -> promise queue then timer queue -> fix (queueMicrotask / 0 ms = at least 0 ms) -> setTimeout-vs-promise versus recap -> CTA -> loop. No hook2/restated question.
- Code check C1: PASS. Node v20.19.2: assets/demo.js (exact 6 lines shown) -> A D C B; assets/fix.js -> sync, microtask, timer. On-screen output is a verbatim in-order subset of stdout.
- Cover: SETTIMEOUT 0 RUNS LAST (4 words, generic Lucide timer icon, graphite_orange; differs from previous IG cover ink_emerald). No vendor logos, no watermark.
- Caption (IG conversational):
  javascript event loop: why setTimeout(0) doesn't run first (Interview Question 12)
  You'd think a zero delay means right now, right? Your promise still beats it, every time.
  Save this for your next JavaScript interview.
  Full deep dive on YouTube: https://youtu.be/EqL0rSYmgjo
  #programming #coder #learntocode #100daysofcode #computerscience
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/EqL0rSYmgjo (rotation pick; differs from the previous post's 0YzZpwNnViw)
- Spoken CTA: "Save this before your next JavaScript interview. Quick test: what prints last, B or C?" First comment: "Quick one: B or C? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked, 5 scored variants in hooks.txt): "Your interviewer asks what prints first with setTimeout zero. Most people say the timer. Do you know?" (48 WEAK, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame_check PASS, early_payoff_check PASS (0 warns), growth.retention PASS, C4 variety PASS (max trigram 0.0), safe zone PASS, sync PASS (max 0.047s), keywords HIGH ("javascript event loop").
Please reply APPROVE / REVISE / BLOCK for sha256 17dd92f69e285a32521e3ea5233394a3641f46aa7e1c513a5307aa17883f2af6.

## MESSAGE 2 — FB 10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-18 10:30 PKT. NOT published; holding for your verdict.
- Title: Why LEFT JOIN + WHERE becomes an INNER JOIN (Interview Question #13)
- MP4: /workspace/instagram/reels/reel-sql-left-join-where-inner/out/reel.mp4
- sha256: b11337efc035b30138f7c05b3a0e6356ee649ccb81a26b414e35522d78ee9bda
- Evidence folder: /workspace/instagram/reels/reel-sql-left-join-where-inner/evidence/ (full pack, required_ok true, frames t0.0s/t1.0s/t6.0s included)
- Style: quiz (v4 versus/redteal) — calendar said whiteboard, overridden because the previous FB Reel (10-17 14:00) was whiteboard. af_heart 0.82. 53.70s. Loudness -14.5 LUFS, TP -1.5 dBFS. 0 black, 0 freezes.
- Frame 0: big title "your LEFT JOIN lost rows" (no fade-in) + "3 users in, 1 row out". Demo starts 3.51s; real result "Ana|50" on screen ~4.5s.
- Code check C1: PASS. sqlite3 3.50.4, assets/run_demo.sh runs assets/queries.sql (the exact lines shown) on an in-memory DB from assets/setup.sql: WHERE -> Ana|50; ON -> Ana|50, Bilal|NULL, Zoya|NULL; users in table 3. On-screen output is a verbatim in-order subset of stdout.
- Cover: LEFT JOIN DROPS USERS (4 words, generic database icon, slate_amber; differs from previous FB cover plum_lilac).
- Caption (FB direct, ends with a question):
  sql left join: why a where filter turns it into an inner join (Interview Question 13)
  Put a right-table filter in where and the unmatched rows are dropped. Put it in on and every row stays.
  Comment below: which clause gets your filter, where or on?
  Full deep dive on YouTube: https://youtu.be/t_uXaF6orNk
  #developer #softwaredeveloper #tech #codinglife #programmer
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/t_uXaF6orNk (rotation pick; differs from the previous post's EqL0rSYmgjo / previous FB post's 0YzZpwNnViw)
- Spoken CTA: "Tag the teammate whose report is missing customers. Which clause gets the filter: where, or on?" First comment: "Quick one: WHERE or ON? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked): "Your left join returns 1 row instead of 3. Why did the where clause delete your users?" (52 WEAK, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame PASS, early_payoff PASS, retention PASS, C4 variety PASS (max 0.016), safe zone PASS, sync PASS (0.047s), keywords HIGH ("sql left join").
Please reply APPROVE / REVISE / BLOCK for sha256 b11337efc035b30138f7c05b3a0e6356ee649ccb81a26b414e35522d78ee9bda.

## MESSAGE 3 — FB 14:00 (hold deadline ~13:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_14:00 (Facebook only), scheduled 2026-10-18 14:00 PKT. NOT published; holding for your verdict.
- Title: When to use PUT vs PATCH for one field (Interview Question #14)
- MP4: /workspace/instagram/reels/reel-http-put-vs-patch-one-field/out/reel.mp4
- sha256: 2c26a7286712d571415a67a28d07565721e271cbe8bc23c7224b4918a5ab8655
- Evidence folder: /workspace/instagram/reels/reel-http-put-vs-patch-one-field/evidence/ (full pack, required_ok true, frames t0.0s/t1.0s/t6.0s included)
- Style: whiteboard (v4 doodle/grid) — differs from same-day fb_10:30 quiz; previous Reel is quiz, so no whiteboard twice in a row. af_heart 0.82. 52.10s. Loudness -14.5 LUFS, TP -1.4 dBFS. 0 black, 0 freezes.
- Frame 0: big title "PUT wiped other fields" (no fade-in). Demo starts 4.53s; real server output (start state + PUT result in red) on screen ~5.4s.
- Code check C1: PASS. assets/run_demo.py (CPython 3.13): real http.server on 127.0.0.1 (PUT replaces the stored user, PATCH merges) + urllib client: start {"name":"Ana","city":"Rome"} -> PUT {"city":"Oslo"} gives {"city":"Oslo"}; PATCH gives {"name":"Ana","city":"Oslo"}. On-screen output == stdout. Facts: RFC 9110 9.3.4, RFC 5789, RFC 7396.
- Cover: PUT OR PATCH UPDATE (4 words, generic Lucide file-pen icon, obsidian_lime; differs from fb_10:30 cover slate_amber).
- Caption (FB direct, ends with a question):
  put vs patch: why a put with one field wipes the rest (Interview Question 14)
  Put replaces the whole resource. Patch changes only the fields you include.
  Send this to your API teammate: which do you use to update one field?
  Full deep dive on YouTube: https://youtu.be/EQ4_VQ7Ktyc
  #coding #webdeveloper #softwareengineer #technology #learntocode
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/EQ4_VQ7Ktyc (keyword match: HTTP/URL long video; differs from previous post's t_uXaF6orNk)
- Spoken CTA: "Send this to whoever builds your update endpoint. Which would you ship: put, or patch?" First comment: "Quick one: PUT or PATCH? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked): "You sent put to change one field, and your user lost their name. Why did the server wipe it?" (57 WORKABLE, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame PASS, early_payoff PASS, retention PASS, C4 variety PASS (max 0.01), safe zone PASS, sync PASS (0.057s), keywords HIGH ("put vs patch").
Please reply APPROVE / REVISE / BLOCK for sha256 2c26a7286712d571415a67a28d07565721e271cbe8bc23c7224b4918a5ab8655.
