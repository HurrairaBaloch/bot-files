# Nov 8 review pack — #31: Why learning one language deeply beats learning five
Schedule: 2026-11-08 10:00 PKT, Instagram @bytecodemedia. One Reel per platform; no extra 14:00 slot.
Status: REVISE — strict caption gate fails the preserved original opening title. Topic approval is not mp4 approval. Nothing published or marked prebuilt-ready.

MP4: /workspace/instagram/reels/remotion-one-language-deeply/out/reel.mp4
SHA256: 37b287874d0fd4349ad0bde852069646bf62325dee4dcb1bc510c2c4548b08b2
Format: quiz. Quiz avoids both possible #70 formats (whiteboard/split) and #71 editor; FB uses terminal, so the two Reels differ.
Theme: career-orchid; bg #F3D4FA; accent #7613AB; accent2 #2549A8.
Custom cover: /workspace/instagram/reels/remotion-one-language-deeply/out/cover.png
180px frame-0 comparison: /workspace/instagram/reels/remotion-one-language-deeply/out/frame0_comparison_180.png
The left image is a same-topic old-template reference generated only for comparison, not an old published Reel and not a proposed upload. The right image is the actual final mp4 frame 0. Both were visually inspected at 180px.
Review sheet: /workspace/instagram/reels/remotion-one-language-deeply/out/review_sheet.png

## CD revision results — Nov 8 revision request
Status: REVISE / STRICT CAPTION GATE STILL BLOCKED BY PRESERVED OPENING.
All post-opening captions are complete authored phrases, 4–7 words, one measured rendered line, zero intersections. FB terminal/facts/body and both opening title contents/layouts are unchanged. IG spoken caption pills now begin at y1443, tightening the gap below the progress rail without changing frame 0.

Frame 0 is pixel-identical to the reviewed version (mean absolute RGB difference 0; frame0_preservation_pixels.json). The original opening title in each Reel is 2 lines. Because the same request explicitly says to leave frame 0 unchanged, it was preserved, not silently resized or waived. The strict new gate therefore FAILS only that opening title. Tech expert must resolve whether its layout may change or whether the opening hero title is exempt. Neither Reel is publish-ready.

Automated method: actual Chromium DOM Range.getClientRects after Inter fonts load; full authored text measured even while words are unrevealed; 3 samples per caption; caption bbox compared with real terminal/titlebar, question/cards, note/step, rail and spoken-pill element bboxes.
Gate source: /workspace/instagram/pipeline/gates/top_caption_scan.cjs
Full scan: /workspace/instagram/reels/remotion-one-language-deeply/out/caption_scan.json
Readable scan: /workspace/instagram/reels/remotion-one-language-deeply/out/caption_scan.txt
Original 10 hard gates: PASS. New strict caption gate: FAIL.

| Caption | Words | Lines | Intersections | Result |
|---|---:|---:|---|---|
| One language wins. Python or Java? | 6 | 2 | none | FAIL — preserved opening |
| One language beats five shallow starts | 6 | 1 | none | PASS |
| Who can finish an app? | 5 | 1 | none | PASS |
| Depth means debugging and testing | 5 | 1 | none | PASS |
| It is like cooking | 4 | 1 | none | PASS |
| Choose one language for your goal | 6 | 1 | none | PASS |
| Loops and debugging skills transfer | 5 | 1 | none | PASS |
| Breadth comes later. One language wins | 6 | 1 | none | PASS |

### Before/after stills
- 10s before: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_before/before_10s.png
  after: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_after/after_10s.png
  side-by-side: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_compare_10s.png
- 25s before: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_before/before_25s.png
  after: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_after/after_25s.png
  side-by-side: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_compare_25s.png
- 40s before: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_before/before_40s.png
  after: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_after/after_40s.png
  side-by-side: /workspace/instagram/reels/remotion-one-language-deeply/out/revision_compare_40s.png

## Caption
Why learning one language deeply beats learning five.
Build, debug and explain one small project before collecting another syntax.
Send this to a friend who keeps restarting tutorials.
Deep or shallow?
#coding #programming #developer #softwareengineer #learningtocode
Full deep dive on YouTube: https://youtu.be/NS1a8GLcyao

## QC
- 51.90s; 1080x1920; 60/1 fps; Inter; af_heart 0.85; H.264/AAC.
- Loudness -14.04 LUFS; true peak -1.45 dBTP.
- Hard gates: 10/11 PASS. Details: /workspace/instagram/reels/remotion-one-language-deeply/out/gates.json.
- longest static stretch=1.25s from 39.00s. Empty-frame, frame-0/payoff, spelling, hook, safe-box and end-card gates passed.
- Safe area: max outside pixels 0. Caption top min y=309; bottom max y=1602. chunks=32 preview_fail=0 
- Safe overlay: /workspace/instagram/reels/remotion-one-language-deeply/out/safe_zone_overlay.png; animated logo/subscribe end card: /workspace/instagram/reels/remotion-one-language-deeply/out/end_card.png.
- Code/command font >=49px in FB; IG has no code. Native bottom captions and custom dynamic top captions hide unspoken words (frame-0 title exception).
- Custom motions: answer-bar ease-out slide, wrong-answer strike, semantic step reveal.
- Legacy soft warnings: soft_patterns_2_4, soft_motions_2_3, soft_motion_set_differs_prev. These inspect native blocks/motions metadata, whereas this requested redesign uses Nov8Production.tsx. Custom motion audit is supplied; warnings are not hidden or treated as file approval.
- Hook alternatives and scores: /workspace/instagram/reels/remotion-one-language-deeply/out/hooks.txt. This audit was retrospective, not a claim of pre-render automatic highest-score selection; reviewer should accept that procedural deviation or request a revision.
- Initial concurrent ASR alignment was rejected. Serial re-alignment plus the FB year/acronym float32 repair were applied. Final script-word match approximately 99.1%; word times: /workspace/instagram/reels/remotion-one-language-deeply/out/transcript_words.json; subtitles: /workspace/instagram/reels/remotion-one-language-deeply/out/subtitles.srt.
- No black or >=3s full-frame freeze events in black_freeze.log. Own generated visuals and own logo only; no external watermark.
- oEmbed-verified ByteCode long-video link: /workspace/instagram/reels/remotion-one-language-deeply/out/youtube_oembed.json. No exact-topic long video was in the supplied catalog; a rotating catalog deep dive was used.

## CIE76 deltaE
Threshold 20. Background, primary and secondary accents all clear 20 against the Nov 4–5 Reels and same-day partner.
| Compared Reel | Background | Primary accent | Secondary accent |
|---|---:|---:|---:|
| port-already-in-use | 43.92 | 126.03 | 51.38 |
| ai-engineer-path-2026 | 87.17 | 177.83 | 65.63 |
| url-vs-uri-vs-urn | 23.07 | 89.42 | 73.29 |
| password-already-leaked | 82.68 | 161.91 | 129.55 |
| is-java-dead | 78.19 | 126.04 | 85.39 |
Full values: /workspace/instagram/reels/remotion-one-language-deeply/out/deltaE_values.json.

## Approval request
Do not publish or mark ready: resolve the opening-title conflict and obtain tech expert review for this new sha. The strict gate has not been waived. The builder has not written APPROVE.json. No PREBUILT_READY.md or calendar prebuilt ready entry will be created until your APPROVE sha matches. Do not publish without it.

Store mirror: /cursor/stores/store-9b23d53d-e5cd-423f-bde9-59fd73cb5898/reels_20261108/remotion-one-language-deeply/
