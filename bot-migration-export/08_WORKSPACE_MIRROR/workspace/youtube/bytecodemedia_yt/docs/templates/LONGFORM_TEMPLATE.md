# Long-video template (ByteCode Media) - reference build: longform/backend-map/
Copy render.py, voice3.py, align3.py, build_audio.py, thumbs.py, pipeline_audio.py from the latest longform folder.

## Rules added 2026-10-29 (tech expert), apply to every long video from now on
1. WATCH NEXT box is never empty: render.py bakes the target video's real live thumbnail into the left end-card box (END_THUMB path, env var or constant) with a small "TAP TO WATCH" label (END_LABEL). Box positions stay 120-900 x 300-800 (watch next) and 1020-1800 x 300-800 (subscribe).
2. Mid-video ask at ~60-70% of runtime: one ~10-word af_heart sentence at a natural section break (end of a section), e.g. "If this map is helping, hit like and subscribe for more." Add it to script.txt at the end of that section; voice3.py only synthesizes changed/new sentences (cache by file+text), then rerun align3.py, render.py, build_audio.py; all later timings shift automatically.
3. Spoken subscribe line over the end card (last scene), e.g. "And subscribe, so you never miss the next map."
4. End card starts at the start of the last scene (end_alpha in render.py); keep the last scene >= 20 s so the YouTube end-screen elements (last 20 s) fit. Then regenerate captions.srt and chapters (chapters.txt, description.txt, pinned_comment.txt) and end_screen.txt from tl.
5. Keep -14 LUFS (2-pass loudnorm in build_audio.py) and ~155 wpm overall (Kokoro speed 0.86 with the 0.24 s sentence gap / 0.35+0.75 s scene lead/tail).
6. SUBSCRIBE box (1020-1800 x 300-800) is never empty: render.py draw_sub() bakes the channel avatar (SUB_LOGO, default /workspace/youtube/bytecodemedia_yt/avatar_800.png, circle-cropped, centred horizontally at 40% of box height) + channel name + red SUBSCRIBE pill + bell icon underneath, so the card looks complete without YouTube's overlay. Box position stays fixed (SUB_BOX).

## Presentation rules (Waqas via tech expert, 2026-10-31 02:47 PKT; new videos only)
Source: /workspace/research/cloudxberry/PRESENTATION_STUDY_2026-10-30.md (+ study_1030/). Own visuals/wording only.
Keep: Inter/clean font, 60fps ease-out, -14 LUFS, safe box x40-940 y285-1635, animated logo+SUBSCRIBE end card (Shorts/Reels); long: spoken like/sub ask + real-thumbnail end screen.
1. Long: one running concrete scenario (made-up product/company) carries every concept.
2. Hook: 2-3 questions in viewer's confusion; wrong idea struck red by 0:08. Long: numbered 3-item "you'll understand" card by 0:20. Shorts: frame 0 has question caption (1 accent word) + 1 icon card.
3. One top caption 4-7 words, 1-2 accent keywords, no clutter. Visual change every 2-4s (long) / 1.5-2s (Shorts).
4. Camera mostly static; pop/slide/draw-on/grow in place. No long pans.
5. Patterns (2-4 per video, arrow flow max once): wrong-struck-then-right, giant mono number + unit, dot grid counts, A + ? = B stack, ticking checklist + progress bar, real table w/ key column highlighted, cards onto numbered rail.
6. Code: 4-8 line card, key line band, bad swaps to good in place, never scroll.
7. Light themes allowed per topic.
8. Long >8 min: top-right chapter pill + progress bar; end on row-by-row recap table then one-line takeaway.
9. Optional 16-20s music-only cited data-race Short: propose to tech expert before building.

## Per-topic look (2026-10-31 19:40 PKT, Waqas)
- Every NEW video: distinct background (dark/light/gradient/tinted), accent palette, text + keyword colours per topic.
- No two consecutive videos share background or palette; check the previous build first.
- Topic colours: security navy/teal, AI purple, databases green, career amber.
- Font, caption style, smoothness unchanged. Reposted fb-in Reels unaffected.

## Motion toolkit (2026-10-31 20:00 PKT, Waqas)
Reference: /workspace/scratch/mg_test/mg_test.mp4, code src/MG.tsx (copy, never edit). Components: /workspace/research/smooth_ref/pilot/app/src/toolkit/.
- Spring word pop-ins (titles, keywords)
- Self-drawing graph/line with tracing dot
- Typing terminal/code window with blinking cursor
- Dot-grid wave (data)
- Glowing rolling counter
- Shine/metallic text (recap keywords)
- Rotating 3D dot sphere (distributed/global)
- Slice and zoom transitions, sparingly
Sync to narration at normal pace. Shorts use 2-3; long videos more. Font, smoothness, captions, safe box, end card and per-topic themes unchanged.

## Concept motion + dynamic captions + Shorts funnel (2026-10-31 21:36 PKT, Waqas)
- Motion literally mirrors the concept (stack = items pile up, queue = line up). No generic floating shapes; vary the motion set per video.
- One top caption, words revealed in sync with the voice; key programming terms light up in topic accent. No static bottom subtitles.
- Every Short: Related video = matching long video. Short in top 10% of 7-day views -> propose a long-video deep dive to tech expert.
- Shorts formats include: guess-the-output bugs, code hacks, X explained in 30 seconds.
