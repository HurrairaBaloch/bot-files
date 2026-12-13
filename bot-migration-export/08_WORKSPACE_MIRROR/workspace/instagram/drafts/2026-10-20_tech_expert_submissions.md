# 2026-10-20 tech expert submissions (send each with SendToAgent, priority true, to eb715426-dd42-4bed-be09-a2dcd259efbc)

## MESSAGE 1 — IG 10:00 (send first; hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-20 10:00 PKT. NOT published; holding for your verdict.
- Title: Why b = a doesn't copy your Python list (Interview Question #18)
- MP4: /workspace/instagram/reels/reel-python-list-copy-b-equals-a/out/reel.mp4
- sha256: 849397573a3f7cde293d653f70b76d34ff90fba07400280159d1e3aaabcf1d6a
- Evidence folder: /workspace/instagram/reels/reel-python-list-copy-b-equals-a/evidence/ (EVIDENCE_PACK.json + README.md; required_ok true; frames t0.0s/t1.0s/t6.0s + 0-3s, segment mids, scene changes, last; ffprobe; ebur128; black/freezedetect; transcript + whisper words + SRT; scene cuts; sandbox_code_run.txt; similarity_and_watermark.json; hooks.txt; keywords.json; cover.png; caption_seo.txt; first_comment.txt)
- Style: code (v4 full-screen IDE, dark) — previous IG Reel was quiz (HashMap key) and the previous Reel overall was whiteboard (302 redirect), so neither. Kokoro af_heart 0.82. 52.90s, 1080x1920 H.264/AAC 30fps. Loudness -14.5 LUFS, TP -1.3 dBFS. 0 black, 0 freezes >=2s.
- Frame 0: big title card "edit b, a changes" + kicker "Interview Question #18" (no fade-in). Demo scene starts 4.63s; real output [1, 2, 3, 4] in RED on the terminal from ~5.6s (on screen at the 6.0s frame).
- Order: hook -> broken output -> two-name-tags-on-one-box analogy -> b = a gives one list a second name -> append through b shows in a -> fix a.copy() (a stays [1, 2, 3]) -> nested lists: copy() is shallow, use copy.deepcopy() -> b = a vs a.copy() recap -> CTA -> loop. No hook2/restated question; line 2 opens on the proof ("Run it: a prints 1, 2, 3, 4.").
- Code check C1: PASS. CPython 3.13.5, assets/run_demo.py runs assets/demo.py (exact 4 lines shown) -> [1, 2, 3, 4]; assets/fix.py (exact 5 lines shown) -> [1, 2, 3] / [1, 2, 3, 4]; assets/deep.py -> shallow copy shares the inner list [[1, 9], [2]], deepcopy leaves a as [[1], [2]] (deepcopy is only named on screen, no code shown). On-screen output is a verbatim in-order subset of stdout. Facts: Python FAQ "Why did changing list y also change list x?", copy module docs, list.copy() docs.
- Cover: PYTHON LIST COPY TRAP (4 words, generic Lucide copy icon, charcoal_violet; differs from previous IG cover plum_lilac). No vendor logos, no watermark.
- Caption (IG conversational):
  Shallow copy vs deep copy Python: why b = a changes your original list (Interview Question 18)
  Honestly, this one gets everyone once. b = a just gives the same list a second name, so use a.copy(), or copy.deepcopy() for nested lists.
  Save this before your next Python interview. One word: does b = a copy the list, yes or no?
  Full deep dive on YouTube: https://youtu.be/t_uXaF6orNk
  #coding #learntocode #programmer #softwareengineer #computerscience
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/t_uXaF6orNk (no topic-specific long video exists; weak keyword/rotation pick; differs from the previous Reel's EQ4_VQ7Ktyc and the previous IG post's NS1a8GLcyao)
- Spoken CTA: "Save this for your next Python interview. One word: does b equals a copy?" First comment: "Quick one: yes or no? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked specific_problem, 5 scored variants in hooks.txt): "Your b equals a line never copied the list. So why did a change?" (55 WORKABLE, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame_check PASS, early_payoff_check PASS, growth.retention PASS (0 fails, 0 pacing warns), C4 variety PASS (max trigram 0.008 vs last 5; 0.015 vs last 30), safe zone PASS, sync PASS (max 0.03s), keywords OK ("shallow copy vs deep copy python"). AI voice: AI label on at publish.
Please reply APPROVE / REVISE / BLOCK for sha256 849397573a3f7cde293d653f70b76d34ff90fba07400280159d1e3aaabcf1d6a.

## MESSAGE 2 — FB 10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-20 10:30 PKT. NOT published; holding for your verdict.
- Title: Why COUNT(*) and COUNT(column) don't match (Interview Question #19)
- MP4: /workspace/instagram/reels/reel-sql-count-star-vs-column/out/reel.mp4
- sha256: 633241a74446ce074f10818d4467169d2f5ca946ecabdb713f2c14dfd5d58533
- Evidence folder: /workspace/instagram/reels/reel-sql-count-star-vs-column/evidence/ (full pack, required_ok true, frames t0.0s/t1.0s/t6.0s included)
- Style: quiz (v4 versus/redteal) — previous FB Reel (2026-10-19 fb_14:00) was whiteboard and the previous Reel overall is today's IG code, so neither. af_heart 0.82. 47.90s. Loudness -14.7 LUFS, TP -1.4 dBFS. 0 black, 0 freezes >=2s.
- Frame 0: big title "COUNT says 3, table has 5" + kicker "Interview Question #19" (no fade-in). Demo starts 4.68s; real SQLite results 5 and 3 on screen from ~5.7s (visible in the 6.0s frame).
- Order: hook -> broken output (5 vs 3) -> class-register analogy -> COUNT(*) counts every row -> COUNT(email) skips the 2 NULL emails -> fix (COUNT(*) for users, COUNT(*) - COUNT(email) = 2 missing) -> COUNT(*) vs COUNT(email) versus recap -> CTA -> loop. Line 2 opens on the proof ("Run it: count star says 5.").
- Code check C1: PASS. Python sqlite3 (SQLite 3.46.1), assets/run_demo.py builds an in-memory DB from assets/setup.sql (5 users, 2 NULL emails) and runs the exact lines shown: broken.sql -> 5 / 3; fixed.sql -> 5 / 2. On-screen output is a verbatim in-order subset of stdout. Facts: SQLite lang_aggfunc, PostgreSQL 9.21 aggregate functions, MySQL COUNT(expr) docs.
- Cover: COUNT(*) VS COUNT(COLUMN) (3 words, generic Lucide database icon, midnight_cyan; differs from previous FB cover forest_mint). "SQL COUNT SKIPS NULLS" variant rejected as over-general (COUNT(*) doesn't skip NULLs).
- Caption (FB direct, ends with a question):
  COUNT(*) vs COUNT(column): why your count says 3 when the table has 5 rows (Interview Question 19)
  COUNT(*) counts every row. COUNT(email) skips every row that has no email.
  Comment below: which one counts every user, count star or count column?
  Full deep dive on YouTube: https://youtu.be/0YzZpwNnViw
  #developer #softwaredeveloper #tech #codinglife #programming
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/0YzZpwNnViw (5 System Design Mistakes; database rotation pick; differs from the previous Reel's t_uXaF6orNk and the previous FB post's EQ4_VQ7Ktyc)
- Spoken CTA: "Send this to whoever builds your dashboards. One word: star, or column?" First comment: "Quick one: star or column? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked stakes_address, 5 scored variants in hooks.txt): "Your signup report just lost 2 users to one count query. Why?" (61 WORKABLE, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame PASS, early_payoff PASS, retention PASS, C4 variety PASS (max trigram 0.017 vs last 30), safe zone PASS, sync PASS, keywords OK ("count(*) vs count(column)").
Please reply APPROVE / REVISE / BLOCK for sha256 633241a74446ce074f10818d4467169d2f5ca946ecabdb713f2c14dfd5d58533.

## MESSAGE 3 — FB 14:00 (hold deadline ~13:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_14:00 (Facebook only), scheduled 2026-10-20 14:00 PKT. NOT published; holding for your verdict.
- Title: Why your for-loop with var prints the wrong value (Interview Question #20)
- MP4: /workspace/instagram/reels/reel-js-var-loop-prints-3/out/reel.mp4
- sha256: 3604074878e4d62a58a605648b5264486aac9fa856f69233928c092c745dda2b
- Evidence folder: /workspace/instagram/reels/reel-js-var-loop-prints-3/evidence/ (full pack, required_ok true, frames t0.0s/t1.0s/t6.0s included)
- Style: whiteboard (v4 doodle/grid) — differs from same-day fb_10:30 quiz (previous FB Reel); previous Reel overall is quiz, so no whiteboard twice in a row. Day's 3 Reels = code / quiz / whiteboard. af_heart 0.82. 49.10s. Loudness -14.8 LUFS, TP -1.4 dBFS. 0 black, 0 freezes >=2s (first build had a 2.07s freeze at 5.4s, fixed with extra demo beats before submitting).
- Frame 0: big title "loop prints 3, 3, 3" + kicker "Interview Question #20" (no fade-in). Demo starts 4.72s; real Node output 3 / 3 / 3 on screen from ~5.4s (visible in the 6.0s frame).
- Order: hook -> broken output -> one-shared-whiteboard analogy -> var = one i for the whole function -> timers run after the loop, i is 3 -> fix let (fresh i per pass, prints 0 1 2) -> var vs let versus recap -> CTA -> loop. Line 2 opens on the proof ("Run it in Node: 3, 3, 3.").
- Code check C1: PASS. Node v20.19.2, assets/run_demo.js runs assets/demo.js (exact 3 lines shown: const log = console.log; for (var i = 0; i < 3; i++) setTimeout(() => log(i));) -> 3 3 3, and assets/fix.js (same with let) -> 0 1 2. The log helper is defined on screen. On-screen output is a verbatim in-order subset of stdout. Facts: MDN var (function-scoped), MDN for statement (let gets a new binding per iteration), MDN setTimeout.
- Cover: VAR VS LET IN LOOPS (5 words, generic Lucide repeat icon, graphite_orange; differs from previous FB cover midnight_cyan). No vendor logos.
- Caption (FB direct, ends with a question):
  Let vs var JavaScript: why your for loop prints 3, 3, 3 instead of 0, 1, 2 (Interview Question 20)
  var gives the whole loop one shared i, and the timers read it after the loop ends. let makes a new i every pass.
  Comment below: which one prints 0, 1, 2, var or let?
  Full deep dive on YouTube: https://youtu.be/EQ4_VQ7Ktyc
  #webdeveloper #coder #100daysofcode #technology #softwareengineer
  @bytecodemedia
- YT deep-dive URL: https://youtu.be/EQ4_VQ7Ktyc (rotation pick, no JS-loop long video; differs from the previous Reel / previous FB post 0YzZpwNnViw)
- Spoken CTA: "Share this with the dev still writing var. One word: var, or let?" First comment: "Quick one: var or let? Answer in one word 👇 / Save this for your next interview and send it to a dev friend."
- Hook (auto-picked negative_contrast, 5 scored variants in hooks.txt): "Your loop should print 0, 1, 2, yet it prints 3, 3, 3. Why?" (52 WEAK, best of 5)
- Gates: qa_pass true, viral_ok true, first_frame PASS, early_payoff PASS, retention PASS, C4 variety PASS (max trigram 0.008 vs last 30), safe zone PASS, sync PASS, keywords OK ("let vs var javascript").
Please reply APPROVE / REVISE / BLOCK for sha256 3604074878e4d62a58a605648b5264486aac9fa856f69233928c092c745dda2b.
