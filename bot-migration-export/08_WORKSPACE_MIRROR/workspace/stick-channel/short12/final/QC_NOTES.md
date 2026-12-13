# Short #12 QC notes: "The Step Back Was the Run-Up #shorts"

Built 9 Dec 2026, ~6:30–6:50 PM PKT. One lean Remotion render (no AI video). The two re-renders were fixes for real QC failures: (1) the figure jumped through the sun glow at 22.3s and the yellow check failed, so the sun now sinks behind the wall during the CTA; (2) the gold CTA-pill glow sat within 24px of his feet, so the pill is 20px lower with the glow removed. TP was also set to -1.8.

- **File:** `final/mindstick_short12_step_back_run_up.mp4`
- **sha256:** `29ee0c7b49cea0e9cea0ccc73f3a834e7370e27fb9870a92eb49039c11111bfa`
- **Specs:** 26.0s (780 frames), 1080×1920, 30 fps, H.264 yuv420p CRF 18 + AAC 48 kHz stereo 256k, 5.3 MB

## Hook / frame 0
- **Frame 0:** dusk scene with a tall dark brick wall right of center and a sun glow peeking over its top-right corner. The white stick figure is already airborne mid-spring at the wall: knees unbending, arms swinging up toward the ledge. The hook HE CAN'T / CLEAR THE WALL. (WALL gold) is on screen at the top, with the subtitle ONE WALL. NO WAY OVER. under it. No fade, no title card.
- **The hook is on screen from 0.00s.** The first in-action slap of fingertips on the wall comes at 0.30s, and the counter shows JUMPS 01 at 0.30s. The JUMP 1 — TOO SHORT. caption is on at 0.70s.
- **Loop:** frame 779 matches frame 0's scene, pose, position and camera (he is springing at the next wall). Only the overlays differ (subtitle at the start, CTA at the end).

## Music / audio
- **Track:** "Volatile Reaction" by Kevin MacLeod (incompetech.com). Licensed CC BY 4.0, with the credit in the description (per music/LICENSES.md). Excerpt 27.785–53.785s, 155 BPM. It was not used in #10 (Hitman) or #11 (Darkest Child).
- No voiceover. Music plays continuously for the full 26s with SFX layered under it (slaps, scrapes, thuds, footsteps, whooshes, boom/swell at the top). silencedetect (-50 dB, 0.3s) found no silent gaps.
- **Loudness (final mp4):** -14.0 LUFS integrated (-14.04), true peak -1.8 dBTP (-1.76), LRA 2.0.

## Detectors (final mp4)
- freezedetect n=0.003:d=1.5: **no freezes** (also none at d=0.8).
- blackdetect d=0.1 pix_th=0.05: **no black**.
- silencedetect n=-50dB d=0.3: **no silence**.

## No-yellow-on-figure check: PASS
Frames were extracted at 5 fps (130 frames across the whole video, including mid-video 9–12s and the climax 12.3–16s). The script masked the white figure (min channel > 0.85, sat < 0.08), dilated the mask by 24px and counted yellow/gold pixels (hue 30–65°, sat > 0.35, val > 0.35). **Result: 0 yellow px within 24px of the figure in all 130 frames.** Both thumbnails also had 0. The figure is pure white strokes with a dark backing outline and a soft white glow only: no scarf, sash, rim or gold outline. Gold appears only in text key words and the environment (sun, rays fanning up/right away from him, the sunlit right end of the wall-top rim, the top-right light leak).

## Rules checklist
- Text sits on a fixed overlay, centered and ≥1s each (validateCaptions passes). Captions are at top 1270 (text bottom ≈1440, ≥470px above the bottom). The CTA pill bottom is at ≈1455 (≈465px above the bottom). Nothing sits on the right rail.
- All text is bright: white or gold with a black stroke and shadow. The bubble IT'S TOO HIGH. is white 80px text on near-black with a white border (fixes the #11 faint-text nit).
- Key words are gold every time: WALL, JUMP n, BACK, RUN / RUN-UP. The counter label JUMPS is one light grey and the digits are white. The counter (00→04) matches the JUMP 1–4 captions.
- The backdrop is oversized to 150% before any camera push.
- The figure is ≈490px tall in the main framing and ≥430px when the camera widens for the run-back. Limb poses are natural (bent elbows/knees, recoil stumbles, tucked kneel on the ledge).
- Slaps, ledge catch, stand-up, the sprinter's set, the CTA and the drop all land on the 155 BPM beat grid.
- He physically completes the key action: he catches the ledge, pulls up and stands on top, then sprints across and drops off the far side.
- There's idle motion in the recap (step, arms up with sway/bounce/breath, point and wave) and more motion at the end (sprint → drop → run → spring). The ending never freezes.
- There's a subtle top-right gold light leak and strong environment effects: impact stars, crumbs, scrape marks, landing dust, speed streaks, a shockwave, sunrise and rays.

## Thumbnails (final)
- `thumb_1080x1920.jpg`: WALL TOO HIGH? + STEP BACK. THEN RUN.; the figure stands on top of the wall with his arms up and the sunrise to the right.
- `thumb_1280x720.jpg`: same wording at left, figure on the wall top at right.
- The figure is pure white with 0 yellow px near him.

No upload or post was made. No APPROVE.json or WAQAS_GO.json was written.
