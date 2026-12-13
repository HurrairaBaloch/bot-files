# Nov 8 review pack — #28: Is Java dead? Where Java still runs the world
Schedule: 2026-11-08 10:30 PKT, Facebook @bytecodemedia. One Reel per platform; no extra 14:00 slot.
Status: REVISE — strict caption gate fails the preserved original opening title. Topic approval is not mp4 approval. Nothing published or marked prebuilt-ready.

MP4: /workspace/instagram/reels/remotion-is-java-dead/out/reel.mp4
SHA256: fd1cb722fe33410d53505e227b73df633d5ca87054dbfc27144acb57d596609c
Format: terminal. Terminal avoids both possible #70 formats (whiteboard/split) and #71 editor; IG uses quiz, so the two Reels differ.
Theme: java-rust; bg #66300A; accent #FFD18A; accent2 #FDC6B9.
Custom cover: /workspace/instagram/reels/remotion-is-java-dead/out/cover.png
180px frame-0 comparison: /workspace/instagram/reels/remotion-is-java-dead/out/frame0_comparison_180.png
The left image is a same-topic old-template reference generated only for comparison, not an old published Reel and not a proposed upload. The right image is the actual final mp4 frame 0. Both were visually inspected at 180px.
Review sheet: /workspace/instagram/reels/remotion-is-java-dead/out/review_sheet.png

## CD revision results — Nov 8 revision request
Status: REVISE / STRICT CAPTION GATE STILL BLOCKED BY PRESERVED OPENING.
All post-opening captions are complete authored phrases, 4–7 words, one measured rendered line, zero intersections. FB terminal/facts/body and both opening title contents/layouts are unchanged. IG spoken caption pills now begin at y1443, tightening the gap below the progress rail without changing frame 0.

Frame 0 is pixel-identical to the reviewed version (mean absolute RGB difference 0; frame0_preservation_pixels.json). The original opening title in each Reel is 2 lines. Because the same request explicitly says to leave frame 0 unchanged, it was preserved, not silently resized or waived. The strict new gate therefore FAILS only that opening title. Tech expert must resolve whether its layout may change or whether the opening hero title is exempt. Neither Reel is publish-ready.

Automated method: actual Chromium DOM Range.getClientRects after Inter fonts load; full authored text measured even while words are unrevealed; 3 samples per caption; caption bbox compared with real terminal/titlebar, question/cards, note/step, rail and spoken-pill element bboxes.
Gate source: /workspace/instagram/pipeline/gates/top_caption_scan.cjs
Full scan: /workspace/instagram/reels/remotion-is-java-dead/out/caption_scan.json
Readable scan: /workspace/instagram/reels/remotion-is-java-dead/out/caption_scan.txt
Original 10 hard gates: PASS. New strict caption gate: FAIL.

| Caption | Words | Lines | Intersections | Result |
|---|---:|---:|---|---|
| Java is not dead. Check evidence. | 6 | 2 | none | FAIL — preserved opening |
| Java ranks #3 on TIOBE | 5 | 1 | none | PASS |
| Android still supports Java | 4 | 1 | none | PASS |
| Spring builds Java backends | 4 | 1 | none | PASS |
| Banks use Java and Spring | 5 | 1 | none | PASS |
| Minecraft Java Edition still exists | 5 | 1 | none | PASS |
| Older is not obsolete | 4 | 1 | none | PASS |
| Do not choose from memes | 5 | 1 | none | PASS |
| Java is not dead | 4 | 1 | none | PASS |

### Before/after stills
- 10s before: /workspace/instagram/reels/remotion-is-java-dead/out/revision_before/before_10s.png
  after: /workspace/instagram/reels/remotion-is-java-dead/out/revision_after/after_10s.png
  side-by-side: /workspace/instagram/reels/remotion-is-java-dead/out/revision_compare_10s.png
- 25s before: /workspace/instagram/reels/remotion-is-java-dead/out/revision_before/before_25s.png
  after: /workspace/instagram/reels/remotion-is-java-dead/out/revision_after/after_25s.png
  side-by-side: /workspace/instagram/reels/remotion-is-java-dead/out/revision_compare_25s.png
- 40s before: /workspace/instagram/reels/remotion-is-java-dead/out/revision_before/before_40s.png
  after: /workspace/instagram/reels/remotion-is-java-dead/out/revision_after/after_40s.png
  side-by-side: /workspace/instagram/reels/remotion-is-java-dead/out/revision_compare_40s.png

## Caption
Is Java dead — dead or alive?
Android support, Spring backends, banking systems and Minecraft Java Edition say the ecosystem is still here. TIOBE rank 3, November 2026; popularity is not job demand.
Send this to a friend who calls Java dead.
Dead or alive?
#coding #programming #developer #softwareengineer #java
Full deep dive on YouTube: https://youtu.be/0YzZpwNnViw

## QC
- 55.00s; 1080x1920; 60/1 fps; Inter; af_heart 0.85; H.264/AAC.
- Loudness -14.04 LUFS; true peak -1.39 dBTP.
- Hard gates: 10/11 PASS. Details: /workspace/instagram/reels/remotion-is-java-dead/out/gates.json.
- longest static stretch=2.00s from 0.00s. Empty-frame, frame-0/payoff, spelling, hook, safe-box and end-card gates passed.
- Safe area: max outside pixels 0. Caption top min y=302; bottom max y=1588. chunks=25 preview_fail=0 
- Safe overlay: /workspace/instagram/reels/remotion-is-java-dead/out/safe_zone_overlay.png; animated logo/subscribe end card: /workspace/instagram/reels/remotion-is-java-dead/out/end_card.png.
- Code/command font >=49px in FB; IG has no code. Native bottom captions and custom dynamic top captions hide unspoken words (frame-0 title exception).
- Custom motions: command typewriter, staggered output fade-slide.
- Legacy soft warnings: soft_patterns_2_4, soft_motions_2_3, soft_motion_set_differs_prev. These inspect native blocks/motions metadata, whereas this requested redesign uses Nov8Production.tsx. Custom motion audit is supplied; warnings are not hidden or treated as file approval.
- Hook alternatives and scores: /workspace/instagram/reels/remotion-is-java-dead/out/hooks.txt. This audit was retrospective, not a claim of pre-render automatic highest-score selection; reviewer should accept that procedural deviation or request a revision.
- Initial concurrent ASR alignment was rejected. Serial re-alignment plus the FB year/acronym float32 repair were applied. Final script-word match approximately 99.1%; word times: /workspace/instagram/reels/remotion-is-java-dead/out/transcript_words.json; subtitles: /workspace/instagram/reels/remotion-is-java-dead/out/subtitles.srt.
- No black or >=3s full-frame freeze events in black_freeze.log. Own generated visuals and own logo only; no external watermark.
- oEmbed-verified ByteCode long-video link: /workspace/instagram/reels/remotion-is-java-dead/out/youtube_oembed.json. No exact-topic long video was in the supplied catalog; a rotating catalog deep dive was used.

## CIE76 deltaE
Threshold 20. Background, primary and secondary accents all clear 20 against the Nov 4–5 Reels and same-day partner.
| Compared Reel | Background | Primary accent | Secondary accent |
|---|---:|---:|---:|
| port-already-in-use | 76.44 | 68.02 | 63.67 |
| ai-engineer-path-2026 | 47.77 | 61.73 | 53.54 |
| url-vs-uri-vs-urn | 74.43 | 75.25 | 63.71 |
| password-already-leaked | 46.36 | 41.73 | 80.14 |
| one-language-deeply | 78.19 | 126.04 | 85.39 |
Full values: /workspace/instagram/reels/remotion-is-java-dead/out/deltaE_values.json.

## Fact checks
Java is #3 in the November 2026 TIOBE index, read live during this build: https://www.tiobe.com/tiobe-index/ . Explicitly popularity, not job openings. Android Java support with Kotlin-first caveat; Spring Java backends; Deutsche Bank Java/Spring listing; Minecraft Java Edition distinguished from other editions. Full URLs and caveats: /workspace/instagram/reels/remotion-is-java-dead/out/SOURCES.md. Actual displayed cat commands executed: /workspace/instagram/reels/remotion-is-java-dead/out/sandbox_output.txt.

## Approval request
Do not publish or mark ready: resolve the opening-title conflict and obtain tech expert review for this new sha. The strict gate has not been waived. The builder has not written APPROVE.json. No PREBUILT_READY.md or calendar prebuilt ready entry will be created until your APPROVE sha matches. Do not publish without it.

Store mirror: /cursor/stores/store-9b23d53d-e5cd-423f-bde9-59fd73cb5898/reels_20261108/remotion-is-java-dead/
