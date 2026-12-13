# 2026-10-23 tech expert submissions (ready to send; the prebuild executor does not send them — parent agent sends each to the tech expert agent)

## MESSAGE 1 — ig_10:00 (hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-23 10:00 PKT. NOT published; holding for your verdict.
- Title: Python round(2.5) gives 2, not 3 (banker's rounding)
- Topic type: code gotcha (~1 in 4)
- MP4: /workspace/instagram/reels/neon-python-round-2-5-bankers/out/reel.mp4
- sha256: d852ce922a65b79eea7e31fc3eb11ca6fed22f0a6315ce4566398f17023fbdbc
- Duration: 44.93s, 1080x1920 H.264/AAC 30fps
- Loudness: -14.3 LUFS integrated, true peak -1.0 dBFS. Black: none. Freezes >=2s: none.
- Gates (pipeline/gates/run_all.sh): ALL PASS — duration_35_55 PASS, first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS, spoken_hook_problem_first PASS
- Evidence folder: /workspace/instagram/reels/neon-python-round-2-5-bankers/evidence/ (EVIDENCE_PACK.json + README.md, required_ok true; frames t0.0s/t1.0s/t2.0s/t3.0s/t6.0s + every 4s + last; ffprobe.json; loudness_ebur128.txt; blackdetect.txt; freezedetect.txt; scene_cuts.txt; scene_timeline.txt; transcript.txt; hooks.txt; sandbox code + sandbox_code_run.txt; cover.png; caption_seo.txt; gates.json; sha256.txt)
- Cover: /workspace/instagram/reels/neon-python-round-2-5-bankers/out/cover.png (PYTHON / round(2.5) / own '2.5 = 2' glow tile / NOT 3?!; no logos, no watermark)
- Style: neon_motion v3, cyan/pink lead, marimba_bounce_100bpm (IG 10-22 Kafka was violet/synth_pulse with a statement opener). This is the spare template build from 2026-10-21, never submitted; rebuilt today with the same script/voice, adding 3 motion elements to remove 3 freezes of 2.1-2.4s. Note: the 'try it' mock window (python3 REPL) is inside the hook scene (0-6s), not a separate scene.
- Frame 0: caption 'round(2.5) is NOT 3', PY tile + PYTHON, python3 REPL '>>> round(2.5)' -> 2 (big); 'EXPECTED 3' turns red + 'got 2 ?!' at 1.7s.
- Code check C1: PASS, Python 3.13.5, sandbox/demo.py: round(2.5)=2, round(3.5)=4, round(4.5)=4; [0.5,1.5,2.5,3.5] -> [0,2,2,4] sum 8 (raw sum 8.0); half-up [1,2,3,4] sum 10; Decimal('2.5').quantize(Decimal('1'), rounding=ROUND_HALF_UP) = 3. Facts: Python docs round() (ties go to the even choice), decimal ROUND_HALF_UP.
- Caption (IG conversational; file /workspace/instagram/reels/neon-python-round-2-5-bankers/out/caption_seo.txt):
  Python's round(2.5) gives you 2, not 3 😅
  
  Okay, this one surprised me too. It's not a bug: when a number sits exactly halfway, Python rounds to the nearest EVEN number (banker's rounding). So round(2.5) = 2, but round(3.5) = 4. Over lots of numbers the ups and downs cancel out, so your totals don't drift.
  
  Need classic half-up rounding? Use decimal:
  Decimal('2.5').quantize(Decimal('1'), rounding=ROUND_HALF_UP)  # 3
  
  Send this to the friend who rounds prices in Python 👀
  
  Did you know this one before today? Comment YES or NO 👇
  
  #coding #programming #developer #softwareengineer #python
  
  Full deep dive on YouTube: https://youtu.be/NS1a8GLcyao
- YT deep-dive URL: https://youtu.be/NS1a8GLcyao (rotation link, no Python rounding long video; previous IG/FB posts used the channel URL)
- AI voice: Kokoro af_heart 0.85 -> AI label on at publish.
Please reply APPROVE (with score) or the fixes needed, bound to sha256 d852ce922a65b79eea7e31fc3eb11ca6fed22f0a6315ce4566398f17023fbdbc.

## MESSAGE 2 — fb_10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-23 10:30 PKT. NOT published; holding for your verdict.
- Title: JavaScript vs Python: why [1, 10, 2].sort() isn't sorted
- Topic type: X vs Y comparison (JavaScript vs Python)
- MP4: /workspace/instagram/reels/neon-js-vs-python-sort/out/reel.mp4
- sha256: 00786186150527d1ee03d75ff61634118e049cc7ec45848875278a4ece57a89c
- Duration: 52.77s, 1080x1920 H.264/AAC 30fps
- Loudness: -14.4 LUFS integrated, true peak -1.4 dBFS. Black: none. Freezes >=2s: none.
- Gates (pipeline/gates/run_all.sh): ALL PASS — duration_35_55 PASS, first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS, spoken_hook_problem_first PASS
- Evidence folder: /workspace/instagram/reels/neon-js-vs-python-sort/evidence/ (EVIDENCE_PACK.json + README.md, required_ok true; frames t0.0s/t1.0s/t2.0s/t3.0s/t6.0s + every 4s + last; ffprobe.json; loudness_ebur128.txt; blackdetect.txt; freezedetect.txt; scene_cuts.txt; scene_timeline.txt; transcript.txt; hooks.txt; sandbox code + sandbox_code_run.txt; cover.png; caption_seo.txt; gates.json; sha256.txt)
- Cover: /workspace/instagram/reels/neon-js-vs-python-sort/out/cover.png (JS SORT / JavaScript vs Python / own '1, 10, 2 / 10 < 2 ?' glow tile / WRONG ORDER?!; no logos, no watermark)
- Style: neon_motion v3, yellow JS + cyan Python, lofi_chill_86bpm (FB 10-22 Every API style used quiz_pizzicato). Opener = comparison split windows; browser-console try-it; house-numbers analogy; numbers -> text -> first-character diagram with chips 1/2/3; fix in console; 3-chip recap. Replaces a Git merge vs rebase build that was dropped as a duplicate (published IG 2026-10-09).
- Frame 0: caption 'JS vs PYTHON sort', JS tile + 'SORT BUG', node window [1,10,2].sort() -> [1, 10, 2] in red next to python3 sorted([1,10,2]) -> [1, 2, 10] in green; 'NOT SORTED!' red + shake at 1.5s.
- Code check C1: PASS, Node v20.19.2 + Python 3.13.5 (sandbox/demo.js, demo.py): [1,10,2].sort() -> [1,10,2]; [5,25,100].sort() -> [100,25,5]; [1,10,2].sort((a,b)=>a-b) -> [1,2,10]; "10" < "2" true; sorted([1,10,2]) -> [1, 2, 10]. Facts: ECMAScript/MDN Array.prototype.sort (no compareFn: converted to strings, UTF-16 code unit order); Python sorted(). On-screen console arrays add spaces after commas; JetBrains Mono renders => as a ligature.
- Caption (FB direct, question-based; file /workspace/instagram/reels/neon-js-vs-python-sort/out/caption_seo.txt):
  Why does JavaScript sort [1, 10, 2] as [1, 10, 2] while Python gives [1, 2, 10]?
  
  JavaScript's default sort() turns every item into text and compares it character by character. "10" starts with "1", so it lands before "2". That's also why [5, 25, 100].sort() returns [100, 25, 5].
  
  Python's sorted() compares the real numbers.
  
  Fix in JavaScript: pass a compare function.
  [1, 10, 2].sort((a, b) => a - b)  // [1, 2, 10]
  
  Did this ever break your code? Answer YES or NO 👇
  
  #coding #programming #developer #softwareengineer #javascript
  
  Full deep dive on YouTube: https://youtu.be/t_uXaF6orNk
- YT deep-dive URL: https://youtu.be/t_uXaF6orNk (rotation link, no JS sort long video; differs from today's IG link and the previous posts' channel URL)
- AI voice: Kokoro af_heart 0.85 -> AI label on at publish.
Please reply APPROVE (with score) or the fixes needed, bound to sha256 00786186150527d1ee03d75ff61634118e049cc7ec45848875278a4ece57a89c.
