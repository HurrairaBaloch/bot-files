# MindStick Animated Short #04 — QC notes

**Title:** The Top Is Closer Than It Looks #shorts
**Candidate:** `/workspace/stick-channel/short04/final/mindstick_short04_closer_than_it_looks.mp4`
**sha256:** `ffba5bc3b7083a1a500200c9594c816789cc429cb0e95878b3949ebe1b8dab3c`
**Scheduled for:** 2026-11-30 12:00 PM Asia/Karachi (PKT) on MindStick Animated only.
**Do not upload** until Waqas confirms after tech expert QC/APPROVE of this exact sha256.

## Story

A stick figure climbs a long staircase toward what looks like a dead-end wall. After 16 steps the top still is not in sight. Tired, they almost quit ("I'LL NEVER MAKE IT."). The camera then slides around the corner: a gold-lit door is only three steps away. Recap: you were closer than you thought; the top was just around the corner. CTA: TAKE THE NEXT STEP.

New parable — not a remake of the four-lane gap (#01), the 100-strike rock (#02), or the 30-day seed (#03). The lesson is different: do not quit when you cannot see the finish; you may already be almost there.

Hook on screen from frame 0: **IT LOOKS TOO FAR.** Subtitle: **KEEP CLIMBING.** Length 50s.

## Specs (ffmpeg / ffprobe on the muxed mp4)

- 1080×1920, 30 fps, H.264, yuv420p, 1500 frames, duration 50.000 s
- AAC, 48 kHz, stereo, duration 50.005 s
- One candidate render (stills first, then a single full render). No v2.

## Loudness (ffmpeg ebur128=peak=true on the muxed mp4)

```
Integrated loudness (I):  -13.7 LUFS
Loudness range (LRA):      8.2 LU
True peak:                -2.4 dBTP
```

True peak is below the -1.5 dBTP cap. Integrated loudness is in the same neighborhood as Short #03 (~-14 LUFS). Master was loudnormed to I=-14, TP=-2.0 with an alimiter at 0.7943 before AAC mux.

## freezedetect (n=0.003)

No hold at or over 1.5 s. Re-checked with `d=1.4` and `d=1.5`: no events.

Holds at or above 0.5 s (all clearly under 1.5 s):

| start (s) | end (s) | duration (s) |
| ---: | ---: | ---: |
| 0.000 | 1.200 | 1.200 |
| 1.467 | 2.100 | 0.633 |
| 2.633 | 3.633 | 1.000 |
| 3.633 | 4.200 | 0.567 |
| 7.633 | 8.500 | 0.867 |
| 8.967 | 9.600 | 0.633 |
| 9.600 | 10.400 | 0.800 |
| 16.800 | 17.667 | 0.867 |
| 17.833 | 18.433 | 0.600 |
| 18.433 | 19.067 | 0.633 |
| 20.867 | 21.900 | 1.033 |
| 47.367 | 47.867 | 0.500 |
| 47.867 | 48.533 | 0.667 |

Adjacent events that share an end/start timestamp were also tested as a possible merge; none reach 1.4 s as a single `freezedetect` event. Longest single event is **1.20 s** at the open.

Anti-freeze measures: climb or walk on almost every beat; look-up and tired beats keep breath, weight-shift, and a moving camera; a 2–3% world-layer drift throughout, stronger in the ending; drifting motes; pulsing door glow after the reveal; last 0.5 s eases toward the opening frame. Typography lives on a fixed Overlay, not inside the camera transform.

## Other ffmpeg checks

- blackdetect (`d=0.05`, `pic_th=0.98`): no black frames
- silencedetect (`n=-40dB`, `d=0.4`): no silences longer than 0.4 s

## What else was checked

- Hook typography from frame 0; subtitle `#E4E4E7` (not dim gray)
- Captions on the Overlay, `left: 0; right: 0` centered, each ≥ 1.0 s (validated against the timeline)
- STEP hud shows the last planted step (01–19). The only numbered caption is "ONLY THREE STEPS LEFT." and it is on screen only while the counter is 16 (three steps remain). Validated per-frame.
- Speech bubble "I'LL NEVER MAKE IT." at 80 px, high contrast, ≥ 1 s (17.6–19.6)
- Background/world oversized (scale 1.24 plus a large backdrop) before any camera push. Look-up zooms *out* to keep the figure and the wall in frame; mid-climb and ending pushes stay inside the oversized world.
- Still-frame review of hook, look-up, mid-climb, landing, doubt, reveal, last-three, arrival, CTA, and loop ease before the one render.
- Audio is a new numpy score (D minor → F major lift, 100 BPM, plucked / wood / air palette). Not a reuse of #01–#03 stems or masters. `scripts/build_short04_audio.py`, rng seed 47.
- Thumbnails match the hook wording and the look-up beat (door still hidden). They will be skipped at upload.

## Leftover issues (not treated as must-fix)

- The longest freeze is 1.20 s in the opening second (small figure on a dark field). A tired-beat stretch at 20.87–21.90 is 1.03 s. Both are clearly under 1.5 s.
- Integrated loudness is -13.7 LUFS, a little above a strict -14, still in family with #03.
- The gold light leak at the landing is visible during the climb as a faint hint; the door and upper stairs stay hidden until the reveal pan.
- Hook remains on screen for the full 50 s (same series convention as #03).
- Custom thumbnails cannot be applied until the channel has phone verification; skip at upload.

## Differences from #01–#03

New visual metaphor (switchback staircase + hidden door), new lesson, new score (key, tempo, and instruments), new poses (`climb`, `tired`, `look_up`). Shared pipeline only: Remotion 1080×1920 30 fps, Bebas Neue / Montserrat, gold `#F5B700`, Overlay typography, numpy+ffmpeg loudness chain.
