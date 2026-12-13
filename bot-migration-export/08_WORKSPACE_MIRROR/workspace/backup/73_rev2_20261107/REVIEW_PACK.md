# REVIEW PACK — YouTube Short #73, revision 2
Status: REVISED / NOT UPLOADED. New exact hash requires tech expert approval; no APPROVE issued by producer.
Due: Nov 8 2026, 18:00 PKT. Planned publish: 2026-11-09 15:00 PKT.

## Deliverable
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/73-remotion-json-vs-jsonl/reel.mp4
- Byte-identical copy: /workspace/youtube/bytecodemedia_yt/shorts_queue/73-remotion-json-vs-jsonl/out/reel.mp4
- SHA256: `c2815b4f16d67a96e42bd19828eca27ef888d5e4f3e34e6f03ebe3d52663f455`
- Video runtime: 34.400s; muxed container 34.500000s (audio padding may differ slightly).
- 1080×1920, H.264, 60/1 fps; AAC 48kHz stereo.
- formatId: **quiz**; themeId: db-green.

## Changes requested by tech expert
- All top captions are full one-line 4–7-word phrases, including “AI datasets often use JSONL”. Reveal shows “One object per line” immediately rather than a lone “One”.
- Removed quiz question/accent overlay that left the stray orange “streams” behind; topic now lives in the top caption and the unanswered A/B quiz.
- `head -n 2 train.jsonl` shows two short valid objects, each on one physical line: {"prompt":"Hi"} and {"prompt":"Bye"}. Adaptive mono sizing and nowrap prevent mid-word breaks.
- Replaced horizontal overlapping/clipped queue with a clean vertical three-line terminal/list, {"prompt":"Hi"}, {"prompt":"Bye"}, {"prompt":"Next"}. Verified 19.8–21s. `evidence/sandbox.txt` records actual head/cat output and JSON validation.
- Same script and cached narration/word timestamps retained. Reassembled voice padding yields a shorter runtime than rev1; last spoken word at 31.27s precedes the end card at 32.6s, so nothing is cut off.

## QC and evidence
- Official content-area hold scan: **PASS**, maximum 0.883s from 25.150s. Filter: crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=64*12:lo=64*5:frac=0.33. `evidence/official_holds.json` and full log. Earlier alternate-crop 4.25/3.75s warnings are superseded, not reused.
- Caption bounds: **PASS** (10fps rendered-pixel official per-row method): top min y=332, bottom max y=1588, allowed y285–1635. Meaningful text visually checked inside x40–940. `evidence/top_caption_fit.json`: all headings 4–7 words and fit one line.
- Integrated loudness: **-14.2 LUFS**, true peak -1.4 dBFS. Full `evidence/ebur128.txt`.
- Blackdetect: None.
- Freezedetect: raw log in `evidence/freezedetect.txt`; the official content-area scan above is the specified hold gate.
- Word alignment match: 0.920; `evidence/words.json`, captions.srt, transcript.txt. Normal narration, spoken bottom chips remain word-timed. Top phrases appear at phrase start per reviewer instruction, with timed keyword illumination.
- Animated ByteCode logo + SUBSCRIBE → SUBSCRIBED retained (last 1.8s).
- `frames/rev2_contact_sheet.jpg`: frame 0/1/2/3, scene entries, reviewer timestamps, terminal/diagram/code beats and final frame. Exact second PNGs alongside. `evidence/scene_cuts.txt`: detector scene transitions.
- Frame-0 180px preview: `frames/feed_180.png`; comparison vs previous #72: `frames/compare_180_vs_72.png`. Visually distinct silhouettes: previous dark terminal versus bright unanswered A/B quiz.
- Same-day formats remain **terminal + quiz**, distinct; no centered icon-tile hero. Source primary-reference notes: `evidence/primary_sources.md`.
- Similarity: `evidence/similarity_last30.json` gives descriptive image-hash distances; it is not a claim of semantic originality. No borrowed logos/watermarks/footage added; existing ByteCode brand end card retained.

## Metadata / SEO
- Title: JSON vs JSONL: Why AI Datasets Prefer One Object Per Line
- Playlist: AI for Developers: LLMs, RAG & Agents
- Related: 52Esovl-QW4. 
- Description, pinned comment, tags: current files and `SEO.md`. Subscribe link retained; no IG/FB follow line; no angle brackets in description.
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Not made for kids; Altered content No.

## Reproduction and backup
- Isolated local engine: /workspace/scratch/revise72_73/engine (no repository; shared original engine not modified).
- Build helper: /workspace/scratch/revise72_73/build.py. Current props: work/props.json. Raw render and normalization logs under /workspace/scratch/revise72_73/.
- Immediate render backup and refreshed complete pack: /workspace/backup/73_rev2_20261107/; hash manifest included.
- Original review and rev1 artifacts are historical, not approval for this SHA. No uploads, external sends, or account access performed.

## Remaining review notes
- Pending independent tech expert approval for this new SHA.
- JSON Lines permits any JSON value; objects here are the dataset example. Suitable incremental parsers can also stream JSON arrays; narration says typically loaded whole.
