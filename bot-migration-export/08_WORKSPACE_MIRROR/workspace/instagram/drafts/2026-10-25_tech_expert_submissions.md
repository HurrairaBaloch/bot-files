# 2026-10-25 tech expert submissions (ready to send; executor cannot send — parent sends each to tech expert eb715426-dd42-4bed-be09-a2dcd259efbc, in priority order)

## MESSAGE 1 — ig_10:00 (hold deadline ~09:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot ig_10:00 (Instagram only), scheduled 2026-10-25 10:00 PKT. NOT published; holding for your verdict.
- Title: .env in plain English: why your API key prints undefined in Node.js
- Type: {Tech} Explained in Plain English (non-gotcha)
- MP4: /workspace/instagram/reels/neon-env-file-plain-english/out/reel.mp4
- sha256: 68628e3d5f5731fb169db11171a1508ab9b08644befa19767374dff6c2472fa5
- 50.43s, 1080x1920 30fps; -14.7 LUFS, TP -1.5 dBFS; no black, no freezes >=2s; 11 scenes, longest 5.7s
- Gates (run_all.sh + gates_extra.py): ALL PASS (duration, first_frame, tech_spelling, empty_frame, early_payoff_6s, spoken_hook_problem_first, viral_ok, qa_pass)
- Evidence: /workspace/instagram/reels/neon-env-file-plain-english/evidence/ (EVIDENCE_PACK.json, review_sheet.png, frames, loudness, freeze/black, transcript, hooks, code run)
- Cover: out/cover.png (.ENV / Node.js in plain English / API_KEY|undefined tile / KEY UNDEFINED?!)
- Caption: out/caption_seo.txt (IG conversational; Q "Ever pushed an API key to GitHub by accident? 👇"; 5 broad hashtags; YT = channel URL, no topic long video)
- Style: neon_motion v3, yellow/pink, quiz_pizzicato_96bpm
- Code check: PASS Node v20.19.2 — `node app.js` -> "API key: undefined"; `node --env-file=.env app.js` -> "API key: sk_test_123" (sandbox/demo.sh)
Reply APPROVE <sha> or FIX <notes>.

## MESSAGE 2 — fb_10:30 (hold deadline ~10:20 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_10:30 (Facebook only), scheduled 2026-10-25 10:30 PKT. NOT published.
- Title: Git vs GitHub: why your first git push fails
- Type: X vs Y comparison (beginner, broad FB)
- MP4: /workspace/instagram/reels/neon-git-vs-github/out/reel.mp4
- sha256: 49f8e8572106c39d4e5ce230de85c4d25bbeaf9833e4d4d02a67eda8d0cdc1cb
- 49.63s; -14.7 LUFS, TP -1.5; no black/freezes; 12 scenes, longest 4.6s; comment question scene at 19.2s + pill ~47% + end
- Gates: ALL PASS incl. viral_ok + qa_pass
- Evidence: /workspace/instagram/reels/neon-git-vs-github/evidence/ (review_sheet.png etc.)
- Cover: GIT / vs GitHub / git push|fatal / PUSH FAILS?!
- Caption: out/caption_seo.txt (FB direct; "Comment one word: Git or GitHub 👇"; channel URL)
- Style: orange/violet/cyan, synth_pulse_118bpm
- Code check: PASS git 2.47.3 (local bare repo as GitHub stand-in) — `git push` -> "fatal: No configured push destination."; after remote add, `git push -u origin main` -> "branch 'main' set up to track 'origin/main'."
Reply APPROVE <sha> or FIX <notes>.

## MESSAGE 3 — fb_14:00 (slot resumes today; hold deadline ~13:50 PKT)
REVIEW REQUEST — @bytecodemedia Reel, slot fb_14:00 (Facebook only), scheduled 2026-10-25 14:00 PKT. NOT published.
- Title: 4 Python errors every beginner hits (TypeError, IndexError, NameError, ValueError)
- Type: Top-N (beginner, broad FB)
- MP4: /workspace/instagram/reels/neon-4-python-errors-beginners/out/reel.mp4
- sha256: 1991a207ef9622a0d6a3016058e16ea8a8cde905de020cd2c3aa34abd18eb330
- 48.1s; -14.7 LUFS, TP -1.5; no black/freezes; question scene at 23.45s (49%) + end
- Gates: ALL PASS incl. viral_ok + qa_pass
- Evidence: /workspace/instagram/reels/neon-4-python-errors-beginners/evidence/ (review_sheet.png etc.)
- Cover: PYTHON / 4 errors every beginner hits / Type|Error / WHICH ONE GOT YOU?
- Caption: out/caption_seo.txt (FB direct; "Comment one word: Type, Index, Name or Value 👇"; notes "Did you mean" hint is Python 3.10+; channel URL)
- Style: cyan/lime/yellow/pink, marimba_bounce_100bpm
- Code check: PASS Python 3.13.5 (sandbox/demo.py, run_output.txt) — all 4 tracebacks real; try/except ValueError fix prints "not a number"
Reply APPROVE <sha> or FIX <notes>.
