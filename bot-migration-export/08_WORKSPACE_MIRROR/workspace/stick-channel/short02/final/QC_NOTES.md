# MindStick Short #02 — "The Last Strike Breaks the Rock" (QC package, NOT uploaded)

mp4: /workspace/stick-channel/short02/final/mindstick_short02_last_strike.mp4
sha256: d7daefe1332193588a2de22954578c5769a95fdcab3401e3a16d29a44e1e578d
1080x1920, 30 fps, 1500 frames, 50.0 s (container 50.005 s), H.264 + AAC 48 kHz stereo, yuv420p, CRF 18, ~6.5 MB
Loudness (ffmpeg ebur128 on the muxed mp4): -14.0 LUFS integrated, true peak -1.0 dBTP, LRA 7.7 LU.
  The pre-mux wav measured -14.0 LUFS / -1.4 dBTP; AAC used the remaining headroom and landed on the -1.0 ceiling. Still within YouTube's -1.0 dBTP guidance.
No black frames, no silences >0.4 s (blackdetect / silencedetect). Hook audio is already loud at t=0 (no lead silence).

## Story
Stone-cutter parable. One stick figure, one rock, 100 strikes.
Hook (on screen from frame 0, and on both thumbs): ONE STRIKE DOES NOTHING.
He starts anyway. Strikes 01–03 look useless. A montage races the big STRIKE counter to 99. A hairline appears at 70, spreads from 86, and strike 100 splits the rock. Gold light floods the gap. Recap: THE LAST STRIKE BROKE IT / THE OTHER 99 MADE IT POSSIBLE. CTA hold: KEEP SWINGING.
The ending holds on the split rock and the CTA. It does not rewind to the unbroken rock (that would look like a plot slip).

## How this differs from Short #01
Short #01 was four lanes racing across a gap (Motivation / Shortcut / Overthinking / Discipline) with a "which lane are you: M/S/O/D" CTA.
Short #02 is a single character and a single object, a large strike counter instead of four scoreboards, a new hook and a new ending, and a new locally generated E-minor 96 BPM soundtrack (not a copy of short01's A-minor phonk bed).
Typography is channel branding (Bebas Neue + Montserrat, gold #F5B700) rather than Anton / Barlow.

## Thumbs
final/thumb_1080x1920.jpg and final/thumb_1280x720.jpg
Wording matches the video hook: ONE STRIKE / DOES NOTHING. / 100 STRIKES. ONE ROCK.
Not for tomorrow's upload (phone verification still required).

## Known nits (not unusable; no second render)
- freezedetect (≥1 s, n=0.003) flags three intentional holds after the early "nothing" strikes (~4.5–6.5 s and ~8.1–9.4 s) and the CTA hold from ~46.1 s to the end. A 1.9 s flag at 38–39.9 s is likely a false positive: the figure is walking toward the light, but the large static passage dominates the frame.
- True peak is exactly -1.0 dBTP on the muxed file (wav was -1.4).
- "STILL NO CRACK." is brief (~0.45 s) just before the hairline at strike 70.
- Custom thumbnail and pinned comment still need YouTube phone verification; skip both at upload.
- One Remotion render only, after still-frame iteration. Audio is original numpy synthesis (scripts/build_short02_audio.py).

Upload package: final/upload_package.json
Suggested publish: 28 Nov 2026, 12:00 PM Asia/Karachi (PKT), MindStick Animated only. Do not post until tech expert writes APPROVE.json for this sha256 and Waqas confirms.
