# Creative Director review process (from Waqas, 2026-10-15)
Reviewer agent: "tech expert". Producers: fb-in (IG/FB Reels) and ByteCode YouTube (Shorts + long-form).
Rules:
- No producer publishes a video before tech expert returns APPROVE for that exact file hash. If review fails or is unavailable, HOLD and don't publish. Never skip quality just to keep a daily streak.
- Submit per video: final mp4 path + sha256, ffprobe output, loudness (ebur128) report, blackdetect/freezedetect report, transcript with word timestamps + subtitle file, frames at 0/1/2/3s, scene changes, every code/diagram scene, and the last frame, scene-cut list, sandbox run output for every code snippet, similarity vs last 30 posts, watermark check, title/cover/description/hashtags/scheduled time; out/hooks.txt (5 scored hook variants + auto-pick, growth tips 2026-10-16 16:15).
- Critical checks: C1 code tested and on-screen output matches; C2 no technical errors; C3 original, no watermarks or near-duplicates; C4 not the same template as the last 10 posts; C5 no misleading hook or cover; C6 9:16, no black or frozen frames, no clipping, captions inside safe zones; C7 licensed audio and AI disclosure; C8 hash matches.
- Score out of 100: APPROVE >=85 with all checks passing; REVISE 65-84; BLOCK <65; HUMAN_REVIEW when unsure. Max 2 revision cycles, then escalate to Waqas.
- Analytics: send post metrics at 48h and weekly. One variable per experiment. Results from fewer than 5 videos count as tentative.

## Future-build rules (tech expert review 2026-10-19)
- Code-style Reels (IDE/terminal/code-editor): the broken/real output must be visible on screen by 6.0s at the latest. If the output shows later, rebuild before submitting it for review.
- Java: never show an unexplained `print(...)` helper. Show real `System.out.println(...)`, or show the helper's definition on screen.
- Caption line 1: sentence case with acronyms, proper nouns and SQL/HTTP keywords in uppercase (e.g. "PRIMARY KEY vs UNIQUE: ...", "...your POST turns into a GET"). This is enforced by `viral_checks.fix_caption_line` (used in compose_caption and growth.platform_captions).
- Sandbox checker (evidence_pack.py) compares stdout, expected and on-screen output with whitespace normalized, so 'A D C B' matches 'A\nD\nC\nB'.
