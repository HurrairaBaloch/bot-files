# MindStick Animated Short #06 — QC notes

**Title:** You're Not Broken, Mend It in Gold #shorts
**Candidate:** `/workspace/stick-channel/short06/final/mindstick_short06_youre_not_broken.mp4`
**sha256:** `7bbc280a60e368cc0948c2a42adbefe3e026fb699c9e81873f0e21cbcb1e598b`
**Do not upload** until tech expert writes APPROVE.json for this exact sha256 and Waqas gives his own go-ahead in chat. No APPROVE.json or WAQAS_GO.json has been written.

## Story

A stick figure meets a clay pot cracked five times. "Throw it out," some say; the figure slumps ("IT'S RUINED."). Then they kneel and flick molten gold into each crack, one seam at a time (SEAM 1 — FAILED … SEAM 5 — AGAIN). The mended pot rises as a soft golden lantern. Recap: don't hide the cracks; broken things can shine. CTA: MEND IT IN GOLD.

New parable (kintsugi). Not #01 (gap lanes), #02 (100 strikes), #03 (seed), #04 (staircase to a door), #05 (dropped stones).

Hook on screen from frame 0: **YOU'RE NOT BROKEN.** (3 words). Subtitle: ONE POT. FIVE CRACKS.

## Specs (ffprobe / ffmpeg on the muxed mp4)

- 1080×1920, 30 fps, H.264 yuv420p, 1320 frames, 44.000 s
- AAC 48 kHz stereo, 44.011 s
- Pipeline same as #05 (Remotion + numpy/scipy audio). One full render, no re-render. Stills were used for layout checks.

## Loudness (ffmpeg ebur128=peak=true on the muxed mp4)

```
Integrated loudness (I):  -13.9 LUFS
Loudness range (LRA):      7.1 LU
True peak:                -4.2 dBTP
```

True peak is well under the -1.5 dBTP cap. Master was loudnormed to I=-14, TP=-2.0 with an alimiter at 0.7943 before AAC mux.

## freezedetect (n=0.003)

- No hold at or over 1.0 s (`d=1.0`: zero events).
- Longest single event: **0.867 s** (32.10–32.97 s). Others at ≥0.5 s: 5.90 (0.67), 8.87 (0.60), 20.60 (0.67).
- Ending: last event is 43.40–43.73 s (0.33 s), and motion runs to the last frame. The ending never freezes.
- No ~1 s holds mid-walk. The walk phase runs the whole 0–7.2 s and 28.2–31.2 s.

## Quality-rule checklist

| Rule | Result |
| --- | --- |
| Captions on a fixed overlay layer | Yes. `Overlay` is a separate layer from the camera-driven `World`. |
| Every caption on screen ≥1 s | Yes (min 1.9 s for captions, 2.2 s for the bubble). Checked by `validateCaptions()`. |
| Centered, bright | Yes. White with 3 px black stroke, gold on key words. |
| Captions ≥450 px above bottom, off right rail | Measured on frames: caption text bottom is 539–547 px above the bottom; CTA box bottom is 459 px above the bottom. Max caption right edge x=875, so it stays off the right rail. |
| Background ≥110% before camera push | Backdrop group is scaled to 150%. Camera scale ranges 1.1–1.3 over an oversized world. |
| Caption numbers match the counter | SEAM 1–5 captions start the same frame the GOLD SEAMS counter reaches that number and hold through the caption window. Checked by `validateCaptions()`. |
| No freeze ≥1.5 s; no ~1 s mid-walk holds | Longest 0.867 s. |
| Speech bubble ~80 px | IT'S RUINED. is 80 px Bebas Neue. |
| About -14 LUFS, ≤ -1.5 dBTP | -13.9 LUFS, -4.2 dBTP. |
| Idle motion during recap | Figure "awe" pose with breath/sway, pot bob, motes, camera drift to the last frame. |
| Gold light leak subtle | Halo 10% max, beam 7% max, pot glow 5%. Softer than #04/#05. |
| Consistent gold highlighting on repeated words | See SCRIPT.md. "IT" is never gold; "CRACKS" is gold wherever it appears; SEAM + number always gold. |
| Labels one consistent color | Seam labels FAILED / QUIT / LOST / DOUBTED / AGAIN. are all white. |

## Thumbnails

- `final/thumb_1080x1920.jpg` (tall) and `final/thumb_1280x720.jpg` (wide). Text: YOU'RE NOT / BROKEN. Picture: mid-mend pot with 3 gold seams and 2 dark cracks. Title and thumbnail are final quality; posted titles and thumbnails are never changed.

## Known nits (for tech expert)

- The kneeling pose is reused from #05's rig, so the back leg stretches long. Same as the approved #05.
- Figure arms come close to the pot edge in the recap (AFTER_X is 150 px from the pot). Cosmetic; no overlap. Not re-rendered (usage).
