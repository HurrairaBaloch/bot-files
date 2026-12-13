# Short #13 QC notes: "Face Your Fear and It Shrinks #shorts"

Built 10 Dec 2026, ~6:35–6:50 PM PKT, as one lean Remotion render with no AI video. There was one re-render, for a real QC failure: the STEP 1–3 captions ran ~0.05s past the next counter increment, so the text and the counter disagreed for 1–2 frames. The caption ends were moved before each stomp, and validateCaptions now returns []. The first render's frames are in qc/v1.

- **File:** `final/mindstick_short13_face_it.mp4`
- **sha256:** `3c45700355d81cff22dce999b05b368aa028864b81bdb50eb05cc6ddcb85bdf4`
- **Specs:** 26.0s (780 frames), 1080×1920, 30 fps, H.264 yuv420p CRF 18 + AAC 48 kHz stereo 256k, 9.2 MB

## Hook / frame 0
- **Frame 0:** a rainy night street with a dark skyline, a wet reflective floor and a faint dawn glow far right. The white stick figure is already mid-sprint, running right at center, with rain and running splashes. Right behind him on the left is a large smoky shadow beast (his fear) with glowing red eyes and arms reaching for him. The hook HIS FEAR / KEEPS GROWING. (FEAR gold) is on screen at the top, with the subtitle THE FASTER HE RUNS... under it. No fade, no title card.
- **Hook first appears at 0.00s.** It is shown in action from 0.00s: the fear visibly grows behind him from frame 0 (1.4× → 2.4× by 4.7s). The first caption, HE RUNS. IT GROWS., is on at 0.60s.
- **Loop:** frame 779 matches frame 0's stride, position, fear size and scroll phase. The mean abs pixel diff in the world band is ≈6.5/255, from rain and overlays. Only the overlays differ (subtitle at the start, CTA pill at the end).

## Music / audio
- **Track:** "The Descent" by Kevin MacLeod (incompetech.com). Licensed CC BY 4.0, with the attribution in the upload_package.json description (per music/LICENSES.md). Excerpt 68.943–94.943s, 103 BPM, and the track beat lands on t=0.3s. It was not used by #10 (Hitman), #11 (Darkest Child) or #12 (Volatile Reaction).
- No voiceover. The music is continuous for the full 26s, with SFX under it: a rain bed, wet footsteps and splashes, a growl, the fall thud and splash, four stomps with a shrink zip, the swat slap, boom and swell, ticks and whooshes. silencedetect (-50 dB, 0.3s) found **no silence**.
- **Loudness (final mp4):** -14.1 LUFS integrated (loudnorm measure -14.08; ebur128 -13.9). **True peak -2.3 dBTP** (-2.28). LRA 3.1. A gain + 4× oversampled brickwall limiter was used, with no dynamic loudnorm.

## Detectors (final mp4)
- freezedetect n=0.003:d=1.5: **no freezes**. None at d=0.8 either. The ending never freezes (he is running at the end).
- blackdetect d=0.1 pix_th=0.05: **no black**.
- silencedetect n=-50dB d=0.3: **no silence**.

## No-yellow-on-figure check: PASS
- Frames were extracted at 5 fps: 130 frames across the whole video (qc/frames), including mid-video 8–15s (40 frames). Extra climax frames were taken at 12.5, 13.0, 13.7 (swat + dawn flood), 14.5 and 15.5s.
- `scripts/yellow_check.py` masks the white figure (min channel > 0.85, sat < 0.08) outside the overlay text bands. It dilates the mask by 24px and counts yellow/gold pixels (hue 30–65°, sat > 0.35, val > 0.35).
- **Result: 0 yellow px within 24px of the figure in all 130 + 5 frames.**
- The figure is pure white strokes with a dark backing outline and a soft white glow only: no scarf, sash, rim or gold outline. Gold appears only in text key words (FEAR, FACE, STEP n), the CTA pill (≥100px below his feet) and the environment: the dawn at x≈1010 behind the skyline, the rays fanning up from it, and the top-right light leak. The fear's red is hue ~355°, not yellow.

## Rules checklist
- Text sits on a fixed overlay, centered, and each card is ≥1s (validateCaptions passes). Captions are at top 1270 (text bottom ≈1440, ≥470px above the bottom). The CTA pill bottom is ≈1450. The bubble is at x 330–970 and the captions at maxWidth 840, both off the right rail.
- All text is bright: white or gold with a black stroke and shadow. The bubble I CAN'T OUTRUN IT. is 80px white on near-black with a white border.
- Key words are gold every time: FEAR, FACE, STEP + n. The counter label STEPS is one light grey and the digits are white. The counter 00→04 matches the STEP 1–4 captions exactly.
- The backdrop is scaled 115% before any camera push. The camera pushes on the cower and on each stomp, with a shake on the fall, the stomps and the swat.
- The figure is ≈465px tall running, ≈500px standing and ≈530px with arms up. Limb poses are natural: lurch-fall, hands and knees, a cowering kneel, knee-up stomps, wind-up and swat.
- Hits and stomps land on the 103 BPM grid: fall bt8, rise bt13, stomps bt15/17/19/21, swat bt23, arms bt26, pumps bt30, turn bt33, CTA bt36.
- He physically completes the key action: he walks up to the fear and swats it away.
- There's idle motion in the recap (sway, bounce, breath, fist pumps, point) and more motion at the end (he runs on). There are no ~1s holds mid-walk: each stomp flows into a 0.56s forward-lean settle into the next knee-up.
- Environment effects are strong: rain, splash rings, a wet-floor reflection of the figure and the fear (this fills the lower third, per the #12 nit), floor shockwaves, the white swat burst and smoke, dawn rays and a subtle top-right gold light leak. The dawn is kept far from the figure (#12 nit: sun behind the figure).

## Thumbnails (final)
- `thumb_1080x1920.jpg`: FEAR GROWING? at the top and TURN AROUND. FACE IT. at the bottom (FEAR and FACE gold). It shows STEP 1: the white figure stomps toward the towering red-eyed fear on the wet street.
- `thumb_1280x720.jpg`: same wording at left, figure and fear at right.
- The figure has 0 yellow px within 24px in both. The only yellow is the gold text words, away from the figure.

No upload or post was made. No APPROVE.json or WAQAS_GO.json was written.
