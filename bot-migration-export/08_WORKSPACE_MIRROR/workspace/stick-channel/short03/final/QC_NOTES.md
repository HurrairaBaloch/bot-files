# MindStick Short #03 v2 — "The Work You Can't See Still Counts" (QC package, NOT uploaded)

mp4: /workspace/stick-channel/short03/final/mindstick_short03_work_you_cant_see_v2.mp4
sha256: 204a689f183e8607ed0fe0ef4f71bae7e073124d4f1534bc9203ea859d9f0b82
v1 (unchanged, not overwritten): /workspace/stick-channel/short03/final/mindstick_short03_work_you_cant_see.mp4
  v1 sha256: 766d6234cb8b87d1ac6a75b3ff91b9eb2fbbbbdf19ab51f1292662e517b81120

1080x1920, 30 fps, 1500 frames, 50.0 s (container 50.005 s), H.264 + AAC 48 kHz stereo, yuv420p, CRF 18, ~6.9 MB
Loudness (ffmpeg ebur128 on the muxed v2 mp4): -13.9 LUFS integrated, true peak -2.5 dBTP, LRA 5.8 LU.
Audio is the same master as v1; loudness matches. Peak is at or below the -1.5 dBTP ceiling.
No black frames, no silences >0.4 s.

## Story (unchanged)
A seed parable. Hook from frame 0: NOTHING IS GROWING. One seed, watered every day. For 29 days the surface looks empty while gold roots spread in a soil cutaway. On day 30 a sprout breaks through. Recap: THE WORK YOU CAN'T SEE IS STILL WORK. CTA: KEEP WATERING.
Still not Short #01's four-lane gap or Short #02's 100-strike rock. Length stayed 50s.

## What changed in v2 (one re-render)
Must-fix — ending motion (the v1 freeze from ~0:38, true freeze from 45.97s):
- The sprout sways and a second leaf grows from ~0:38 to ~0:44.
- Roots keep a soft gold pulse and a slight late spread.
- The figure keeps a visible breath / weight-shift; the watering can on the ground gently rocks.
- Extra gold dust/light motes drift through the ending.
- A slow 2–3% camera drift runs on the World/scene layer only from 0:38; typography stays on the fixed Overlay.
- In the last 0.5s the camera eases partway toward the opening framing for a smoother loop.

Cheap typography fixes:
- "IT'S DEAD." bubble at ~0:17 is about 2× larger (80px type).
- Subtitle under the hook is brightened from #8A8A93 to #E4E4E7 (thumbs updated to match).
- Lower captions and the KEEP WATERING pill are truly centered (removed the 70/150 and 0/150 side insets that sat them 40–75px left of center).

## freezedetect (ffmpeg, n=0.003)
d=1.5 (holds longer than 1.5s): no holds longer than 1.5s. Two exact 1.5s flags remain in the early watering (6.3–7.8 and 7.8–9.3), on the limit, not over it. The v1 ending freeze from 45.97s is gone.
d=1.0 also flags short 1.0–1.13s beats during early day holds and a 1.13s beat at 48.0–49.13 (then the loop ease). None of these exceed 1.5s.

## Thumbs
final/thumb_1080x1920.jpg and final/thumb_1280x720.jpg (wording still matches the hook; subtitle contrast updated). Skip at upload.

Upload package: final/upload_package.json (points at v2).
Suggested publish: 29 Nov 2026, 12:00 PM Asia/Karachi (PKT), MindStick Animated only. Do not post until tech expert writes APPROVE.json for this sha256 and Waqas confirms.
