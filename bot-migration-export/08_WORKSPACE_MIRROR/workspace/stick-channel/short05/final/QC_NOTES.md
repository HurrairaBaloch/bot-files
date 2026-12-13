# MindStick Animated Short #05 — QC notes

**Title:** The Load Was the Problem #shorts
**Candidate:** `/workspace/stick-channel/short05/final/mindstick_short05_the_load_was_the_problem.mp4`
**sha256:** `9a8fdced79a46a4b0e1f069006f3b91f1f36a6529a3e8db2a3f0ee0ebb3ddeee`
**Scheduled for:** 2026-12-01 12:00 PM Asia/Karachi (PKT) on MindStick Animated only.
**Do not upload** until Waqas confirms after tech expert QC/APPROVE of this exact sha256. No APPROVE.json or WAQAS_GO.json has been written.

## Story

A stick figure walks a dark path under a huge bag. Every step feels heavier. They almost collapse ("I CAN'T GO ANY FURTHER."). Then they look inside the bag. Five stones come out, one by one: YESTERDAY, WHAT IF, THEIR VOICE, MAYBE LATER, NOT ENOUGH. As each stone hits the path, the figure stands a little taller. The empty bag is set down. They walk lightly toward a softly gold-lit clearing. Recap: you were never too weak; the load was the problem. CTA: PUT IT DOWN.

New parable — not a remake of the four-lane gap (#01), the 100-strike rock (#02), the 30-day seed (#03), or the hidden-door staircase (#04). The lesson is different: what is slowing you down is not the path. It is what you are still carrying.

Hook on screen from frame 0: **YOU'RE CARRYING TOO MUCH.** Subtitle: **DROP THE WEIGHT.** Length 50s.

## Specs (ffmpeg / ffprobe on the muxed mp4)

- 1080×1920, 30 fps, H.264, yuv420p, 1500 frames, duration 50.000 s
- AAC, 48 kHz, stereo, duration 50.005 s
- Stills first, then a first full render that failed freezedetect (follow-cam on a flat path), then one QC re-render with path texture and stronger world-layer drift. No further re-render.

## Loudness (ffmpeg ebur128=peak=true on the muxed mp4)

```
Integrated loudness (I):  -14.1 LUFS
Loudness range (LRA):      9.6 LU
True peak:                -3.3 dBTP
```

True peak is below the -1.5 dBTP cap. Integrated loudness is in the same neighborhood as Short #03 and #04 (~-14 LUFS). Master was loudnormed to I=-14, TP=-2.0 with an alimiter at 0.7943 before AAC mux.

## freezedetect (n=0.003)

No hold at or over 1.5 s. Re-checked with `d=1.4` and `d=1.5`: no events.

Holds at or above 0.5 s (all clearly under 1.5 s):

| start (s) | end (s) | duration (s) |
| ---: | ---: | ---: |
| 1.533 | 2.400 | 0.867 |
| 4.233 | 4.800 | 0.567 |
| 4.800 | 5.400 | 0.600 |
| 5.400 | 6.267 | 0.867 |
| 6.267 | 6.767 | 0.500 |
| 8.633 | 9.200 | 0.567 |
| 9.200 | 10.233 | 1.033 |
| 10.233 | 10.833 | 0.600 |
| 13.233 | 14.233 | 1.000 |
| 14.900 | 15.533 | 0.633 |
| 15.533 | 16.367 | 0.833 |
| 17.533 | 18.367 | 0.833 |
| 20.433 | 21.400 | 0.967 |
| 28.667 | 29.233 | 0.567 |
| 32.233 | 33.000 | 0.767 |
| 47.067 | 47.700 | 0.633 |
| 47.700 | 48.233 | 0.533 |

Adjacent events that share an end/start timestamp were also tested as a possible merge; `d=1.4` reported none, so none reach 1.4 s as a single `freezedetect` event. Longest single event is **1.03 s** at 9.20–10.23. The ending never freezes.

Anti-freeze measures: heavy or light walk on the travel beats; tired and look-inside beats keep breath, weight-shift, rummage, and a moving camera; a world-layer drift throughout (figure also wanders in frame), stronger in the ending; scrolling path dashes, posts, and rocks; drifting motes; pulsing soft clearing glow after the bag is down; idle awe breath and sway on the recap/CTA. Typography lives on a fixed Overlay, not inside the camera transform.

## Other ffmpeg checks

- blackdetect (`d=0.05`, `pic_th=0.98`): no black frames
- silencedetect (`n=-40dB`, `d=0.4`): no silences longer than 0.4 s

## What else was checked

- Hook typography from frame 0; subtitle `#E4E4E7` (not dim gray)
- Captions on the Overlay, `left: 0; right: 0` centered, each ≥ 1.0 s (validated against the timeline)
- STONES hud shows stones still in the bag (05 down to 00, gold at 00). There are no numbered captions, so none need to track the counter.
- Speech bubble "I CAN'T GO ANY FURTHER." at 80 px, high contrast, ≥ 1 s (14.2–16.6)
- Background/world oversized (scale 1.50 plus a large backdrop) before any camera push. Mid-story push peaks around 1.28, inside the oversized world.
- Gold highlighting is consistent: hook line "TOO MUCH." is gold, and "TOO" is gold again in "YOU WERE NEVER TOO WEAK."
- Gold light leak is kept subtle: no early gold path edge, a soft ground pool and faint halo only after the free walk, no stacked sky lamps.
- Recap/CTA keeps idle motion (awe breath, sway, camera drift); the camera stays on the figure at the end (no pan-back to the empty path).
- Still-frame review of hook, heavy walk, doubt, look-inside, stone lifts, bag-down, free walk, recap, CTA, and last frame before the QC re-render.
- Audio is a new numpy score (C minor → Eb major lift, 88 BPM, bowed / gravel / leather / stone / glass palette). Not a reuse of #01–#04 stems or masters. `scripts/build_short05_audio.py`, rng seed 105.
- Thumbnails match the hook wording and the heavy-walk beat (bag still full, clearing not yet lit). They will be skipped at upload.

## Leftover issues (not treated as must-fix)

- The longest freeze is 1.03 s during the mid-walk (9.20–10.23). A tired-beat stretch at 13.23–14.23 is 1.00 s, and a look-inside stretch at 20.43–21.40 is 0.97 s. All are clearly under 1.5 s.
- Integrated loudness is -14.1 LUFS, slightly under a strict -14, still in family with #03 and #04.
- The bag reads more as a huge sack hauled behind the figure than a tight backpack. The silhouette still sells the weight.
- Hook remains on screen for the full 50 s (same series convention as #03 and #04).
- Custom thumbnails cannot be applied until the channel has phone verification; skip at upload.

## Differences from #01–#04

New visual metaphor (heavy bag and five labeled stones), new lesson (put down what you are carrying), new score (key, tempo, and instruments). Shared pipeline only: Remotion 1080×1920 30 fps, Bebas Neue / Montserrat, gold `#F5B700`, Overlay typography, numpy+ffmpeg loudness chain.
