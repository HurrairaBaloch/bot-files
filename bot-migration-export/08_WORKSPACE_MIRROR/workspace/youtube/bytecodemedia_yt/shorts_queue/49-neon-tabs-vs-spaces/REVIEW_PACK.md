# REVIEW PACK — YouTube Short #49 (repost of approved fb-in Reel) — 2026-10-26
Status: STAGED, NOT UPLOADED. Waiting for tech expert APPROVE bound to the sha below.

## File
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/49-neon-tabs-vs-spaces/reel.mp4
- sha256: fafac8a67b9ec59b6a4095eabdae55dd20cab81edec38703631ca522c29d151f (byte-identical to your APPROVE 86 in /workspace/instagram/reels/neon-tabs-vs-spaces/out/APPROVE.json). As-is repost, metadata only, no re-cut.
- Store copy: /cursor/stores/store-c142bea7-8ac6-4906-a03f-baea4a84b247/queued/tabs_short.mp4 (same sha)
- Source Reel: FB 2026-10-26 10:30 PKT https://www.facebook.com/reel/1117731544237734 (url_verified by watchdog 10:40 PKT)
- ffprobe: 49.47s, 1080x1920 H.264 30fps + AAC, 9:16
- Loudness (ebur128): -14.7 LUFS integrated, true peak -1.5 dBFS, LRA 2.1 LU
- blackdetect (d>=0.3s, pix_th 0.10): none
- freezedetect (>=2s, n=0.003): none
- Scene cuts (scene>0.25): none (neon_motion animated builds, no hard cuts)
- fb-in gates: duration_35_55 PASS, first_frame_check PASS, tech_spelling PASS, empty_frame_check PASS, early_payoff_6s PASS (1.5s), spoken_hook_problem_first PASS, viral_ok PASS, qa_pass PASS
- Facts check: fb-in sandbox run (evidence/code_run_output.txt) reproduces the real TabError on line 3 with Python 3.13.5; gofmt output indents with a tab. Sources: PEP 8 "Use 4 spaces per indentation level" / "Python disallows mixing tabs and spaces"; gofmt "uses tabs for indentation".
- Evidence: evidence/ (sha256.txt, ffprobe.json, loudness_ebur128.txt, blackdetect.txt, freezedetect.txt, scene_cuts.txt)

## Key frames (frames/: f_0s, f_1s, f_2s, f_3s, f_last; contact sheet frames/sheet.png = 0s, 1s, 3s, last)
- 0s: 'TABS vs SPACES' title, terminal 'python3 total.py' with File "total.py", line 3 / red 'TabError: inconsistent use of tabs and spaces in indentation', red 'PYTHON CRASHED' tile, 'TAB 1 character' and '4 SPACES 4 characters' tiles. Topic named at 0s.
- 1s / 2s: same composition held (hook line playing, crash tile shake)
- 3s: 'Spot the TAB' scene; total.py editor, line 1 def total(items):, line 2 with visible space dots, 'LINE 3 = TAB' chip (lines still building in)
- last: 'Pick a TEAM', 'TEAM TABS OR SPACES?', '1 tabs' / '2 spaces' tiles, 'type 1 or 2 below', 'send this to your tabs friend'

## Transcript (transcript.txt; captions.srt timed from fb-in scene_timeline.txt)
One tab crashed this Python script. / Line three starts with a tab. Every other line uses four spaces. / On screen they look the same. Python sees different characters. / Think of stairs: a tab is one big step, spaces are small steps. / One: Python's style guide, PEP 8, prefers spaces. Four per level. / Quick vote: type 1 for tabs, or 2 for spaces. / Two: Go's formatter, gofmt, indents with tabs. / Three: Python 3 refuses to mix them in one block. That's the TabError. / Fix: convert indentation to spaces in your editor, then run it again. / Never mix them. Python likes spaces. Go likes tabs. / So, team tabs or team spaces? Type 1 or 2 in the comments.

## Similarity vs recent uploads
Recent YT Shorts: #40 Python round(2.5), #41 Kafka, #42 Every API style, #43 JS vs Python sort, #44 NGINX, #45 Monolith vs microservices, #46 .env (Node.js), #47 Git vs GitHub (10-28 11:00), #48 Java 'a'+'b' (10-28 15:00). No indentation, code-style or formatter topic in any upload. Python appears in #40 (rounding) and #43 (sort), different concepts. X vs Y debate format like #47, but different domain (code style vs tooling); magenta/lime palette differs from #47 orange/violet/cyan and #48. Not a duplicate.

## Metadata
- Title: Tabs vs Spaces: Why One Tab Crashes Python (42 chars). Every claim is spoken: "One tab crashed this Python script."
- Alt titles (scored in title_candidates.txt): Tabs or Spaces? Python Already Picked a Side (84) | Python TabError Explained: Tabs vs Spaces (80) | Tabs vs Spaces: Python Says Spaces, Go Says Tabs (78) | One Invisible Tab Broke This Python Script (72)
- Thumbnail: cover.png (fb-in's approved cover, byte-identical)
- Description: description.txt (no angle brackets, grep '[<>]' = 0; checkable facts only; Watch next link; IG + FB follow links; subscribe link; hashtags; one-word comment question)
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Tags (15): tabs vs spaces, tabs or spaces, python taberror, taberror inconsistent use of tabs and spaces in indentation, python indentation, python indentation error, pep 8, gofmt, python tutorial for beginners, learn python, python tips, coding tips, clean code, programming, software engineer
- Pinned comment: Team tabs or team spaces? One word in the comments: TABS or SPACES.
- Related video: BA7OF6SRzf0 "Python round(2.5) Gives 2, Not 3: Here's Why" (Public since 2026-10-23, ByteCode Media per oEmbed). No indentation / code-style / formatter video exists on the channel; this is the closest: same language (Python), same beginner "Python surprises you" angle, same neon series. Runner-up: nyizRU9EinU Python mutable default argument.
- Playlist: none (no matching playlist)
- Not made for kids, Altered content No, Science & Technology, English
- vidIQ: not checked this run (no browser step); will verify title/tags on vidIQ search results pages before upload
- Planned publish: 2026-10-29 11:00 PKT (Studio: Yekaterinburg GMT+5; box browser shows 2026-10-28 23:00 GMT-7)

Upload only after APPROVE bound to sha fafac8a6…151f.
