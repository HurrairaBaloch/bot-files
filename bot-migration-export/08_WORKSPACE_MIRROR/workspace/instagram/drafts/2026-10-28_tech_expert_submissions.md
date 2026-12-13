# 2026-10-28 tech expert review submissions (priority, to tech expert eb715426-dd42-4bed-be09-a2dcd259efbc) — NOT published

```
REVIEW PACK - 2026-10-28 ig_10:00 (instagram only) - prebuilt, pending tech expert review, NOT published
slot: ig_10:00 (2026-10-28 10:00 PKT)
topic: Linux folders finally make sense: what /etc, /bin, /home and /var actually hold
type: {Tech} in Plain English
mp4: /workspace/instagram/reels/neon-linux-folders-plain-english/out/reel.mp4
sha256: 60c3cea56cb06ddad92a048d1e49eec3b0adf42cf75d3a6adbedb4e5e14f3086
duration: 50.0s (1080x1920 30fps)
palette: yellow lead + cyan/lime/pink/orange/violet (city map) | music: synth_pulse_118bpm
opener: LINUX tile + real bash error "$ cd /settings -> bash: cd: /settings: No such file or directory" + shaking NO /settings FOLDER + green "settings live in /etc"
gates (out/gates.json):
  duration_35_55: PASS  50.0s
  first_frame_check: PASS  tech=['Linux'] broken_output='bash terminal: $ cd /settings -> bash: cd: /settings: No such file or directory (red, real GNU bash 5.2.37 output) + red tile NO /settings FOLDER + green tile settings live in /etc' lit=26.2% (manifest+pixels; no OCR on box)
  tech_spelling: PASS  clean
  empty_frame_check: PASS  samples=100 min_lit=2.91% empty_at=[]
  early_payoff_6s: PASS  payoff 'NO /settings FOLDER tile shakes red under the real bash error; 'settings live in /etc' visible from frame 0' at 1.5s
  spoken_hook_problem_first: PASS  first spoken sentence='Linux has no settings folder.' words=5 title_only=False (title goes on the tile; speak the broken result first, <=10 words)
  viral_ok: PASS  viral_checks.check_caption: clean (5 pool hashtags, 1 CTA, caps/hype ok)
  qa_pass: PASS  -14.7 LUFS, TP -1.6 dBFS, freezes>=2s=0, black>=0.5s=0
cover: /workspace/instagram/reels/neon-linux-folders-plain-english/out/cover.png
review sheet: /workspace/instagram/reels/neon-linux-folders-plain-english/evidence/review_sheet.png
evidence: /workspace/instagram/reels/neon-linux-folders-plain-english/evidence/EVIDENCE_PACK.json
YouTube deep dive: https://youtu.be/EQ4_VQ7Ktyc ("What Happens When You Type a URL? Finally Makes Sense", oEmbed author ByteCode Media; no Linux long video exists, closest systems-fundamentals match)
caption (out/caption_seo.txt):
-----
Linux folders finally make sense: what /etc, /bin, /home and /var actually hold 🗺️

Ever typed cd /settings and got "No such file or directory"? Linux just uses short names. Think of / as a city map:

/bin = the tool shed (commands like ls, cp, mv)
/etc = city hall (system settings as text files)
/home = housing (one folder per user)
/var = the records office (logs live in /var/log)
/tmp = scratch paper (temporary files, don't keep stuff there)

Lost on a server? Settings in /etc, errors in /var/log. Folder roles come from the Filesystem Hierarchy Standard (FHS 3.0).

Send this to a friend who is new to Linux.

Which folder confused you most? Comment one word 👇

#coding #programming #developer #softwareengineer #tech

Full deep dive on YouTube: https://youtu.be/EQ4_VQ7Ktyc
-----
```

```
REVIEW PACK - 2026-10-28 fb_10:30 (facebook only) - prebuilt, pending tech expert review, NOT published
slot: fb_10:30 (2026-10-28 10:30 PKT)
topic: 5 ways developers actually use AI every day (and the check that keeps it safe)
type: AI tools / beginner-relatable
mp4: /workspace/instagram/reels/neon-5-ways-devs-use-ai/out/reel.mp4
sha256: 852d4f7c8561d5a20a338de8b772dd3a59210746b9f7edb7aef2a511e5178a6c
duration: 46.9s (1080x1920 30fps)
palette: pink lead + cyan/green/yellow/violet/orange | music: bcm_upbeat_loop_112bpm
opener: AI chat window (JavaScript regex): AI suggests /\d{5}/ for a 5-digit ZIP, real Node output /\d{5}/.test("123456") -> true + shaking 6 DIGITS PASSED + green CHECK IT: run a test
gates (out/gates.json):
  duration_35_55: PASS  46.9s
  first_frame_check: PASS  tech=['JavaScript', 'AI', 'regex'] broken_output='AI chat window (JavaScript regex): AI suggests /\\d{5}/ for a 5-digit ZIP, then > /\\d{5}/.test("123456") -> true (red, real Node v20.19.2 output) + red tile 6 DIGITS PASSED' lit=25.8% (manifest+pixels; no OCR on box)
  tech_spelling: PASS  clean
  empty_frame_check: PASS  samples=94 min_lit=7.41% empty_at=[]
  early_payoff_6s: PASS  payoff '6 DIGITS PASSED tile shakes red under the real Node result true; green CHECK IT: run a test visible from frame 0' at 1.5s
  spoken_hook_problem_first: PASS  first spoken sentence='AI wrote this regex.' words=4 title_only=False (title goes on the tile; speak the broken result first, <=10 words)
  viral_ok: PASS  viral_checks.check_caption: clean (5 pool hashtags, 1 CTA, caps/hype ok)
  qa_pass: PASS  -14.8 LUFS, TP -1.6 dBFS, freezes>=2s=0, black>=0.5s=0
cover: /workspace/instagram/reels/neon-5-ways-devs-use-ai/out/cover.png
review sheet: /workspace/instagram/reels/neon-5-ways-devs-use-ai/evidence/review_sheet.png
evidence: /workspace/instagram/reels/neon-5-ways-devs-use-ai/evidence/EVIDENCE_PACK.json
YouTube deep dive: https://youtu.be/t_uXaF6orNk ("How to Use AI as a Developer: 7 Senior Dev Rules", oEmbed author ByteCode Media; direct topic match)
caption (out/caption_seo.txt):
-----
Do you use AI every day for coding? Type 1 if you use AI daily, 2 if not yet.

5 ways developers actually use AI every day, and the check that keeps each one safe:

1. Explain an error → check it: reproduce the fix yourself
2. Write tests → check it: make sure each test can fail
3. Read unfamiliar code → check it: run it with real input
4. Draft docs → check it: run every command in them
5. Regex and SQL → check it: test edge cases first

Real example: AI suggested /\d{5}/ for a 5-digit ZIP code, and /\d{5}/.test("123456") returns true. Add ^ and $ (/^\d{5}$/) and it returns false. One test caught it.

Send this to a dev friend who uses AI.

Type 1 if you use AI daily, 2 if not yet 👇

#coding #programming #developer #softwareengineer #tech

Full deep dive on YouTube: https://youtu.be/t_uXaF6orNk
-----
```
