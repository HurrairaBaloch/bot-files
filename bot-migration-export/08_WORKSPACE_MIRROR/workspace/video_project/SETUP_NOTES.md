# ai-yotube video studio: setup notes (box, 2026-11-12)

Source: Waqas's zip (`C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\uploads\video_project.zip`, via his Google Drive link), extracted to
`C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\video_project\ai-yotube\`. From now on this is the **creation** pipeline for both bots (YT Shorts/long + IG/FB Reels).
The existing YouTube upload skills/tools are kept for **posting only**.

## What it is
A code-generated motion-graphics studio: script JSON -> TTS voice + word timings -> Remotion (React) scenes -> MP4.
- `05_scripts/<id>.script.json`: scenes of narration; `*word*` = accent/key word (coloured in captions).
- `05_scripts/new_video.py`: runs `make_voiceover.py` (edge-tts per scene -> stitched VO -> faster-whisper word timestamps
  aligned to script words -> `src/videos/<id>/data.json` + `public/audio/<id>-vo.mp3`), scaffolds `src/videos/<id>/`, registers the composition.
- `04_projects/remotion-studio/src/`: shared `brand.ts` (themes, fonts, safe zones), `ui.tsx` (Background, TopBar with
  segmented progress, SceneTitle sans + serif-italic accent, word-synced Captions pill), `shared/VideoShell.tsx` (voice + music bed
  + SFX + captions), per-video scenes anchored to spoken words via `wf(scene, word)`.
- `05_scripts/finalize_video.py`: yuv420p TV-range BT.709 + two-pass loudnorm to -14 LUFS, AAC 192k, faststart.
- `hyperframes-studio/`: alternative HTML/GSAP renderer (not set up here; not needed).

## Voice (do not change)
Engine **edge-tts** (Microsoft neural TTS, no API key, needs internet), voice **`en-US-AndrewNeural`**, rate **`+8%`**,
scene gap 0.25-0.3 s — exactly as in the project's `hash-table.script.json`. Whisper model `small` (already cached on the box).

## Setup on the box (done)
- Node 24.22 / npm 11.21, ffmpeg 7.1, Chrome at `C:\Program Files\Google\Chrome\Application\chrome.exe`, Python 3.13.
- `cd 04_projects/remotion-studio && npm install` (252 packages, OK).
- Python: venv `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\video_project\.venv` (`--system-site-packages`, reuses faster-whisper 1.2.1/numpy) with
  **edge-tts 7.3.1**. The system edge-tts 7.2.8 fails with HTTP 403 (the project docs warn about this) — always use the venv python.
- Brand placeholders replaced: `brand.ts` + `00_brand-kit/brand.json` -> name "ByteCode Media", handle "@bytecodemedia".
- Smoke test: `remotion still HashTable --frame=1042` and a 150-frame render both OK (`03_exports/_frames/`).

## How to make a video
```powershell
cd "C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\video_project\ai-yotube"
..\.venv\Scripts\python.exe 05_scripts\new_video.py 05_scripts\<id>.script.json      # voice + timings + scaffold
# build topic scenes in 04_projects/remotion-studio/src/videos/<id>/ (see hash-table/ and bloom-filter/)
cd 04_projects\remotion-studio
npx tsc --noEmit -p .
npx remotion still src/index.ts <Id> $env:TEMP\x.png --frame=600 --scale=0.5 --browser-executable="C:\Program Files\Google\Chrome\Application\chrome.exe"
npx remotion render src/index.ts <Id> ../../03_exports/shorts/<id>_raw.mp4 --codec=h264 --crf=18 --concurrency=4 --browser-executable="C:\Program Files\Google\Chrome\Application\chrome.exe"
cd ..\..; ..\.venv\Scripts\python.exe 05_scripts\finalize_video.py 03_exports/shorts/<id>_raw.mp4 03_exports/shorts/<id>.mp4
```
Render speed on the box: ~71 s of 1080x1920 in roughly 4-5 min at concurrency 4. The box has only ~2 GB free RAM; don't go above 4.

## What the references teach (project's own analysis: `08_docs/REFERENCE_ANALYSIS.md`, `STYLE_GUIDE.md`)
11 Instagram reels + 5 YouTube refs (2 Shorts). Waqas says the code already follows them, so the templates are the source of truth.
Common pattern: one persistent animated canvas (0-5 cuts), voice-led at ~3 words/s, word-synced captions with accent key words,
dark base + ONE neon accent (red/amber/alt colours only semantic), sans headline + serif-italic accent word, mono labels,
numbered progress (kicker `01 / ...`, segmented top bar), hook -> problem/fix chain -> twist -> "N things" recap -> question + action.
Notable: #11 system-design six problems (mint, numbered cards, "comment the number"), #09 DDoS (live meters, red flash),
#05 7 levels of APIs (level counter, each fix creates the next problem), #10 passwords (analogy-first ladder),
#02 WeChat (isometric layers), #04 light theme + "Comment WORD" lead magnet, #07 URL pipeline (paper theme, recap of N questions).
My own fps=1/3 contact sheets: `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\video_project\ref_sheets\`.

## Project vs our older house rules (Waqas: follow the project; listed for awareness only)
| Area | Project | Old house rule |
|---|---|---|
| Safe area | x 60-1020, top bar at y 118, keep out of top 230 / bottom 420 | x 40-940, y 285-1635 |
| Frame 0 | scenes fade in over ~10 frames -> frame 0 is near-black | readable at 180 px |
| End card | Save / Share / Follow icons + handle in the CTA scene | animated ByteCode logo + SUBSCRIBE button |
| Palette | 6 themes picked by topic (system design -> mint) | unique palette per topic, adjacent videos differ |
| Voice lead | 0.35 s silence before first word | voice at 0.00 s (YT rule) |
| Captions | 66 px pill, 2-5 words, upcoming words dimmed 32 % | one caption line >= 64 px, unspoken words hidden |
Compatible: word-synced captions with key terms highlighted, motion mirrors the concept, ~3 w/s, checkable facts, 1080x1920.

## Nov 27, 2026: Reel upgrades (from Waqas's 4 reference Reels)
New Reels use `ReelShell` from `ai-yotube/04_projects/remotion-studio/src/shared/ReelUpgrades.tsx` (keyword captions, INTERVIEW PREP
badge, ducked/looped music, `click` SFX, HookStage, AnalogyCard, Camera/PushIn/Drift, SaveForInterview, CliffhangerCard).
How-to: `ai-yotube/08_docs/REEL_UPGRADES_2026-11-27.md`. Script pattern: `ai-yotube/05_scripts/TEMPLATE_reel_1127.script.example.json`.
Loudness check after finalize: `..\.venv\Scripts\python.exe 05_scripts\check_loudness.py <final.mp4>`.


## Tech expert build nits (Dec 6-8 approvals), apply to all future Reels
- Fix caption capitalisation mid-line (e.g. "Sweep Any object" should be "Sweep any object").
- Never leave the lower half empty on short scenes like "Save this"; fill it.
- Make small board text bigger so it reads on phones.
- Drop the lone first caption word: a phrase must never show its first word alone (e.g. "to" before "bucket 6"); reveal 2-3 words together.
- (Dec 9 approval) Aim for true peak around -1.8 dBTP, not right at the -1.5 limit.
- Popping caption words must never overlap their neighbour, even for a few frames (e.g. "every30").

## NEW REEL RULES from Waqas (via tech expert, Dec 9 12:13 PKT), applying from the Dec 10 Reel. These OVERRIDE the routine's topic list.
1. Topics: everyday tech anyone uses (Wi-Fi, QR codes, GPS, Bluetooth, contactless payment, how YouTube loads so fast, etc.) with a big-number hook like the winners (routing 1.8k, JPEG 1.7k, load balancer 1.2k, DB index 1.1k). NO developer/interview-only topics (GC, hash maps, JWT, etc.). Still check against past Reels (PUBLISHED records + IG grid topics: routing, JPEG, cookies, WiFi, DB index, load balancer, CDN, JWT, GC, caching, hash map, 2FA) so nothing repeats.
2. Post 10:30 AM PKT sharp daily, no skipped days.
3. First frame: replace the grey single word with a real-life scene or scenario line (e.g. "your phone just did this 40 times").
4. End with a simple comment-bait question (e.g. "Guess how many…").
Keep the current length and template otherwise.

## Dec 10 nits (tech expert): spell NFC so captions do not read "an FC" (force caption text "NFC"); fill the empty lower half on the edge-case screen.

## Dec 11 nits (tech expert)
- Fix chunk concat so no frames drop.
- Fill empty lower half of frames.
- No developer framing in captions (no "Save this for your next interview").
