# MindStick Animated Short #07 — QC notes

**Title:** The Rope Was Never Strong #shorts
**Candidate:** `/workspace/stick-channel/short07/final/mindstick_short07_whats_holding_you_back.mp4`
**sha256:** `9a49c8f9fd112bd4f498e6f8e667570979b60a8cb30d3f48cfd3bf6e13d033de`
**Slot:** 2026-12-05 12:00 PKT (YouTube Short).
**Do not upload** until tech expert writes APPROVE.json for this exact sha256 and Waqas gives his own go-ahead in chat. No APPROVE.json or WAQAS_GO.json has been written.

## Story

A stick figure is tied by the ankle to a small peg. Three tries, and three times the rope yanks them back to the same scratched line (TRIES 01→03). "I CAN'T LEAVE." It's the same rope they've had since childhood. They kneel and look closer: it's just a thread. One real pull and it snaps in a burst of gold. They walk past the old limit toward a lit road, throw their arms up, then turn and wave. Recap: THE ROPE WAS NEVER STRONG. / ONLY THE BELIEF WAS. CTA: PULL ONCE. WALK FREE.

New parable (the tethered elephant, told with a stick figure). Not #01 (gap lanes), #02 (100 strikes), #03 (seed), #04 (staircase to a door), #05 (dropped stones) or #06 (kintsugi pot).

Hook on screen from frame 0: **WHAT'S HOLDING YOU BACK?** (4 words). Subtitle: ONE THIN ROPE.

## Specs (ffprobe / ffmpeg on the muxed mp4)

- 1080×1920, 30 fps, H.264 yuv420p, 1350 frames, 45.000 s
- AAC 48 kHz stereo, 45.013 s
- Pipeline same as #05/#06 (Remotion + numpy/scipy audio), no AI video generation.
- Renders: the first full render failed freezedetect at n=0.003 (a 1.97 s low-change stretch at 31.6–33.6 s during the free walk on a dark, low-contrast road), so I re-rendered to fix it. Fixes: lit lamp posts and brighter road dashes so the walk visibly scrolls, more slump sway, and more camera drift/push in the ending. A second pass removed back-to-back ~0.5 s holds (20.6–21.6 close-up, 39.7–40.9 CTA) and fixed a wave pose that read as a face-palm. Stills were used for layout checks between renders.

## Loudness (ffmpeg ebur128=peak=true on the muxed mp4)

```
Integrated loudness (I):  -14.0 LUFS
Loudness range (LRA):      3.3 LU
True peak:                -4.3 dBTP
```

loudnorm summary agrees (-14.0 LUFS, -4.3 dBTP). Master was loudnormed to I=-14, TP=-2.0 with an alimiter at 0.7943 before AAC mux. True peak is well under the -1.5 dBTP cap.

## freezedetect

- `n=0.003:d=1` → zero events. `n=0.001:d=1` → zero events.
- `n=0.003:d=0.5` events: 13.17–14.00 (0.83 s, slump + bubble), 15.50–16.00 (0.50), 37.63–38.13 (0.50), 38.53–39.20 (0.67), 40.00–40.67 (0.67), 43.00–43.57 (0.57). Longest **0.83 s**. None are back to back.
- No ~1 s holds mid-walk: every walk moves linearly in x (no ease-out stops), and pose changes blend in 0.1–0.8 s.
- Ending: the last event ends at 43.57 s. Waving, weight shift and a steady camera push run to the last frame, so the ending never freezes.

## Quality-rule checklist

| Rule | Result |
| --- | --- |
| 35–55 s, 1080×1920, 30 fps | 45.0 s, 1080×1920, 30 fps. |
| Hook ≤6 words, on from frame 0 | WHAT'S HOLDING YOU BACK? (4 words), with an audio hit on frame 0. |
| Open on action within 1 s | The figure is mid-stride at frame 0. The rope goes taut and yanks them back at 2.0 s. |
| Captions on a fixed overlay layer | Yes. `Overlay` is a separate layer from the camera-driven `World`. |
| Every caption on screen ≥1 s | Yes. The shortest caption is 1.5 s (TRY 3 — STUCK.). The bubble is 2.2 s, and the CTA runs 5.6 s. |
| Centered, bright | Yes. White with a 3 px black stroke, gold on key words. |
| Captions ≥450 px above bottom, off right rail | Measured on frames: caption text bottom is 539–547 px above the bottom edge, and the CTA box bottom is 518 px. Max right edge is x=874, so it stays off the right rail. |
| Background ≥110% before camera push | The backdrop group is scaled to 150% over an oversized world. Camera scale stays between 1.18 and 1.62. |
| Caption numbers match the counter | TRIES goes 00→01→02→03 at 2.0 / 6.4 / 10.6 s. TRY 1 runs 2.3–4.4, TRY 2 runs 6.7–8.6 and TRY 3 runs 10.9–12.4, so each one stays inside its counter value (`validateCaptions()` rule). |
| No freeze ≥1.5 s; no ~1 s mid-walk holds | Longest freeze is 0.83 s, and none are back to back. |
| Speech bubble ~80 px | I CAN'T LEAVE. is set in 80 px Bebas Neue. |
| About -14 LUFS, ≤ -1.5 dBTP | -14.0 LUFS, -4.3 dBTP. |
| Idle motion in recap | During the recap the figure walks (30.8–36), then lifts both arms with a bounce and sway. In the CTA they wave and shift weight. |
| Subtle gold light leak | Top-right radial leak at ≤10% plus a dawn glow at 16%, both fading in after the snap. Lamp glows are small. |
| Key words gold consistently | TRY+n, ROPE (both times), CLOSER, THREAD, PULL, FREE, LIMIT, BELIEF. No word is gold in one place and white in another. |
| Labels one color | The only label is the TRIES counter, in grey with white digits throughout (no colour change at 03). |
| Natural limb poses | The kneel uses a short, tucked back leg. Elbows are bent on every reach: walk arms, thread held at eye level, arms-up V, and the wave. |
| More character motion in last 15 s | 30–36 walk, 36–39.4 arms up with bounce, 39.4–45 turn and wave with weight shift. |

## Thumbnails

- `final/thumb_1080x1920.jpg` (tall) and `final/thumb_1280x720.jpg` (wide). Text: WHAT'S HOLDING / YOU BACK? with IT'S JUST A THREAD. The picture is the figure lunging against the taut thread, with the peg behind. Title and thumbnail are final; posted titles and thumbnails are never changed.

## Sample frames inspected

qc/v/v_*.png (0.5–44.95 s), qc/vsheet1.png, qc/vsheet2.png, qc/final_check.png, qc/thumbsheet.png.
