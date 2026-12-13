# REVIEW PACK — YouTube Short #74, revision 1
Status: BUILT / NOT UPLOADED. Producer QC only; needs tech expert APPROVE bound to this sha. Studio not opened, nothing sent.

## Deliverable
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/74-remotion-design-patterns-plain-english/reel.mp4 (byte-identical copy in out/reel.mp4)
- SHA256: `b583ae104f6ce096d1a470597be43b7ae8555d78588effe7dfcf76f0e2bf9813`
- Length: 47.633s video (container 47.700s, AAC padding). Speech 0.00–45.3s, payoff to 45.83s, end card 45.83–47.63s.
- 1080×1920, H.264 yuv420p CRF 17, 60/1 fps; AAC 192k 48kHz stereo.
- Topic: plan #74 "Design Patterns in Plain English (5 You Actually Use)", area SE.
- **formatId: split** (F4) as the opening grammar + chrome only (R1). #73 = quiz, #72 = terminal, so adjacent formats differ.
- themeId career-amber as accent; stage is dark #07090D per R8 (no pastel). Semantic colour: red = textbook "fluff?"/legacy, green = fix/works, amber = key/number, cyan = flow, violet = notifications.

## Rules applied (ANALYSIS.md R1–R15, 2026-11-10) + exceptions
- R1/R2: **15 beats**, 2.16–3.64s each, every beat its own layout and hero; no layout >4s (max 3.64s). Layout gate (1fps, 108×192, caption/chrome band y<480 masked): **3.96 beats/10s** (≥3.0), longest window without a beat **4s** (≤5). PASS. `evidence/beats.txt`.
- R3: hero objects 50–70% of frame width on 13/15 beats (see table; split hook is full-bleed by F4 design; adapter assembly ~78%; observer listener row 860). Headlines 76px; content labels and all code/mono ≥40px; only chrome kicker 34px and notification header 38px are smaller; nothing under 34px. Max 3 code lines visible. Big numbers ≥200px (price 200px, 23 at 260px, 5 at 360/420px, Config "1" at 220px).
- R4 (exception applied): **one caption system** = one top headline per beat, one line, 76px Inter 900, 3–4 words, 1 amber keyword; no bottom chips. `evidence/top_caption_fit.json`: all 15 fit one line at 76px (max width 834px of 860).
- R5: voice hook at **0.00s**; **2.96 words/s** (134 words / 45.28s, energy VAD) and 2.96 w/s by whisper on the final file; no silence >0.35s (max 0.21s); silence 11.1% of runtime (≤12%), all under the music bed.
- R6: hook = plausible-wrong/contrarian question naming the topic ("Think design patterns are just textbook fluff?"); beat-1 hero (split + giant 5) fully on frame 0.
- R7: every beat's motion enacts its sentence (table). R8 dark stage + glow outlines. R9 real props: code editors, phone lock screen with notification, map app with mode tabs, shipping toggle, comment box, book.
- R10 (exception): ends on payoff — recap stack of all 5 (b14) then comment-quiz panel (b15) — then the **existing animated logo + SUBSCRIBE end card (1.8s)**.
- R11: series kicker "DESIGN PATTERNS · 5 YOU USE", progress bar, chapter kicker (01 / SINGLETON … 05 / ADAPTER). R12: CC0 self-made synth bed ~−30 dBFS (ducked −6 dB under voice, −36 under speech) + 56 CC0 SFX (whoosh per beat change, pops/ticks on motion cues, peaks ≤−22.6 dBFS pre-norm); `evidence/audio_mix.json`. R13: 47.6s (35–55). R14: beats.txt, wps.txt, min text, 1 caption/beat, 180px comparison, 1fps contact sheet all included. R15: n/a (REDESIGN F3 already fixed per tech expert).
- Standing: no centered icon-tile Cover; no struck/red-x hook; safe area x40–940 y285–1635; no IG/FB line in description.

## Beat sheet
| id | t | len | layout | hero (width) | motion | headline |
|---|---|---|---|---|---|---|
| b01 | 0.00 | 2.43 | split_hook | F4 split columns: TEXTBOOK UML stack vs YOUR CODE giant 5 (full-bleed 490 + 590 columns) | puff (UML classes float away on "fluff") | Patterns = fluff? |
| b02 | 2.43 | 2.16 | count5 | counter 0-5 + 5 lettered slots + progress bar (752px (70%)) | count | You ship 5 already |
| b03 | 4.59 | 3.29 | singleton_routes | Config object card (instances: 1) fed by api/worker/cli (540px (50%)) | travel (3 dots converge on one object) | Singleton: one object |
| b04 | 7.88 | 2.97 | editor_same | code editor app.py: a/b = Config.get() -> same address, a is b True (760px (70%)) | type + stamp True | Same copy everywhere |
| b05 | 10.85 | 3.17 | factory_machine | PaymentFactory machine with gears (740px (69%)) | drop "card" in, gears spin, CardPayment pops out | Factory builds it |
| b06 | 14.01 | 2.47 | editor_checkout | code editor checkout.py (760px (70%)) | swap m value card/paypal/upi while line 3 stays highlighted | Checkout stays simple |
| b07 | 16.48 | 3.23 | observer_fanout | OrderPlaced event pill + 3 listeners (600px pill (56%) + 860 row) | fan out (rings + dots, listeners light green) | One event, many react |
| b08 | 19.71 | 3.51 | phone_notify | subscriber phone lock screen (real prop) + 2 ghost phones (540px (50%)) | press Upload, notifications drop | Upload, notify all |
| b09 | 23.23 | 3.14 | strategy_toggle | shipping strategy card: segmented toggle + price (760px (70%)) | flip toggle twice, price counts 4.99 -> 14.99 -> 0 | Strategy: swap logic |
| b10 | 26.36 | 2.87 | maps_route | map app card with Drive/Walk/Bike tabs (760px (70%)) | route redraws per mode, ETA changes | Same app, new route |
| b11 | 29.24 | 2.95 | adapter_plug | Legacy plug -> Adapter -> New socket (~840px assembly (78%)) | slide plug into adapter, adapter into socket, socket lights | Adapter: make it fit |
| b12 | 32.18 | 3.64 | xml_to_json | LegacyERP XML card -> OrderAdapter -> JSON card (760px (70%)) | packet travels and XML becomes JSON (typed) | Old API, new shape |
| b13 | 35.82 | 3.45 | book_dots | Design Patterns 1994 book prop + 23-dot grid (734px grid (68%)) | count 0-23, our 5 dots light green | All 5 from 1994 |
| b14 | 39.27 | 3.27 | summary_stack | 5-row recap stack (payoff) (760px (70%)) | grow 1 -> 5 rows with ticks | The 5 to know |
| b15 | 42.54 | 3.29 | poll_quiz | comment panel prop + 5 pattern chips (quiz ending) (760px (70%)) | chip flies into comment box, types, Comment -> Posted | Which did you use? |
| end | 45.83 | 1.80 | end card | ByteCode logo + SUBSCRIBE→SUBSCRIBED | existing animation | — |

## QC
- Official content hold scan (crop 1080×1350 @285, mpdecimate): max hold **0.417s** — PASS.
- Safe area (10fps, bright px outside x40–940/y285–1635): **0 frames flagged**; bright bbox x40–939, y289–1637 (1–2px of divider glow at the bottom edge of the split columns). PASS. `evidence/safe_area.json`.
- Loudness **-14.0 LUFS** integrated, true peak **-1.3 dBFS**. `evidence/ebur128.txt`.
- blackdetect: none. freezedetect (2s): none.
- Whisper medium.en on final audio: word match **0.985** vs script; first word 0.00s. Diffs: "caller" heard as "collar" (near-homophones; the isolated voice segment transcribes "caller"), "a" in "ask for a payment" not heard. `evidence/whisper_final.json`.
- Frame 0 / 180px: `frames/feed_180.png`; comparison **`frames/compare_180_vs_73.png`** (#72 terminal, #73 quiz, #74 split). #74 reads as red|green split with a giant amber 5 and "FLUFF?"; #73 is a pastel-mint quiz card (mean luma 207.5 vs 30.7; avg-hash distance 188/256).
- Contact sheet 1fps: `frames/contact_sheet_1fps.jpg`; per-second PNGs in frames/.

## Metadata
- Title: Design Patterns in Plain English (5 You Actually Use)
- Description / tags / pinned comment: description.txt, tags.txt, pinned_comment.txt, SEO.md. Subscribe link present; no IG/FB; no angle brackets.
- Playlist: System Design & Backend, Explained. Related: _VLi0aG-BO4 (oEmbed public "Backend Finally Makes Sense: Every Layer in One Map", checked today). After the Nov 16 Design Patterns long goes live, switch Related to it (plan).
- Not made for kids; Altered content No. Planned slot: next open Short slot after APPROVE (the plan's Nov 10 11:00 PKT had already passed at build time).

## Facts
`evidence/primary_sources.md`: GoF book 1994 (Oct 1994, ©1995), Gamma/Helm/Johnson/Vlissides, 23 patterns; Singleton, Adapter, Observer, Strategy are catalog entries; "Factory" is said generically — the demo is the parameterized factory-method ("simple factory") form. Product analogies (YouTube notifications, map modes, travel plug) are teaching analogies, not claims about how those products are built. Code/prices/ETAs/address are illustrative.

## Reviewer notes / known trade-offs
- Adapter assembly runs ~78% width and the split hook is full-bleed (F4); all other heroes 50–70%.
- One whisper misread ("collar") — please listen at 0:25.9; I can respell the TTS and re-render quickly if it sounds off.
- Ghost phones in b08 carry no text (only a notification bar) so nothing small is readable there.

## Reproduction / backup
- Engine: /workspace/scratch/yt_shorts_engine, composition `Beats` (src/Beats.tsx, new; Root.tsx registers it; backup Root.tsx.bak_20261110_beats). Scripts: tts74.py, squeeze74.py, align74.py, wps74.py, props74.py, mix74.py, stills74.mjs in the engine dir; qc74.py, finalize74.py in /workspace/scratch/build74/.
- Props: work/props.json; words: work/words.json; mix: work/mix.wav.
- Backup: /workspace/backup/74_rev1_20261110/ (pack + engine src + scripts, MANIFEST.sha256).
