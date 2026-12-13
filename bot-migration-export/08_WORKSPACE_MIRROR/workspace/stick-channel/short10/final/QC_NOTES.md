# QC — MindStick Short #10 "Stop Pushing. Try Another Way."

File: final/mindstick_short10_try_another_way.mp4
sha256: 8fd1fe7b7957225d7649d5adcc4042fa0756fb5e99f7da573cc9561dd2028df8
Built 2026-12-07 ~18:40 PKT for the 2026-12-08 12:00 PKT slot. One lean render, no AI video, no re-render.

## Specs (ffprobe / ebur128)
- 1080x1920, 30 fps, H.264 yuv420p + AAC 48 kHz stereo, 26.005 s (780 frames)
- Integrated loudness: -14.0 LUFS (LRA 1.6 LU)
- True peak: -1.9 dBTP (limit -1.5): PASS
- freezedetect n=0.003:d=1.5: 0 freezes. Stricter n=0.003:d=0.7: 0 freeze_start events, so there are no ~1s holds and the ending never freezes.
- silencedetect -45 dB / 0.5 s: no silence. Music runs from frame 0 to the end, with only a 0.25 s tail dip for the loop.

## Audio
- No voiceover. Music + SFX only.
- Music: "Hitman" by Kevin MacLeod (incompetech.com), excerpt 52.0–78.0 s of /workspace/stick-channel/music/KevinMacLeod_Hitman.mp3. License: CC BY 4.0, attribution required. The attribution is in the upload_package.json description:
  Music: Hitman by Kevin MacLeod (incompetech.com) / Licensed under Creative Commons: By Attribution 4.0 / http://creativecommons.org/licenses/by/4.0/
- SFX (numpy, scripts/build_short10_audio.py): a thud on frame 0, shoulder thud + door rattle at 1.0 / 3.7 / 6.4 s, a chime when PULL glows (10.4 s), a creak + whoosh + major swell when the door opens (12.6 s), a tick at the CTA (21.9 s), and a whoosh into the loop stride (23 s).
- Two-pass loudnorm (I=-14, TP=-2) on the mix, then AAC 256k in the mp4.

## Hook / opening
- Frame 0: night, dark brick wall with a wooden door at the right, and a small grey PULL plaque visible on it. The white stick figure (gold scarf) is mid-stride charging at the door. "THE DOOR WON'T OPEN." (DOOR gold) is pinned at the top with the subtitle "SO HE PUSHES HARDER.", and a thud lands on frame 0. No fade-in, title card or black.
- The hook text first appears at 0.000 s (frame 0). It is shown in the action at 1.0 s (first shove: impact star, rattle, dust, counter 01).

## Rule checklist
- Captions are on a fixed overlay, centered, white with gold key words, and none is shorter than 1.4 s. The text bottom is ~520 px above the frame bottom (CTA ~530 px). Max width 820, centered, nothing on the right rail: PASS
- Backdrop is 150% oversize before any camera push (min cam scale ~1.34): PASS
- Caption numbers match the counter (SHOVE 1/2/3 vs 01/02/03, each caption 0.4 s after the increment; the pull isn't counted; validateCaptions logic is kept in sim.ts): PASS
- Speech bubble text is 80 px (IT'S LOCKED.): PASS
- Idle motion in the recap (arms-up sway/bounce, wave with weight shift, then a stride) and a subtle gold light leak top-right that grows after the door opens: PASS
- Gold key words are consistent: DOOR, SHOVE n, PULL, WAY in the hook, captions and both thumbnails. The counter label is single grey: PASS
- Figure size: FIG_S 2.3 at cam 1.36–1.46, about 460 px tall on screen (measured on frame 0 ≈ 464 px): PASS
- Natural limbs (bent elbows on the reach and pull, braced recoil), more motion at the end: PASS
- Environment effects read clearly: door rattle, falling dust, impact ring, gold crack under the door, light rays + burst on opening, gold land, motes: PASS
- Loop: the last 3 s stride toward a second identical closed door. Camera drift is periodic over 26 s and the stride phase matches frame 0, so the last frame (25.97 s) has the same framing as frame 0 (the background is warmer at the end): PASS
- Hook ≤ 6 words (4): PASS. Length 26 s (target 20–30): PASS
- Frames viewed: Remotion stills at frames 0, 32, 140, 250, 290, 330, 372, 390, 420, 500, 560, 640, 720, 779; mp4 frames 0, 60, 150, 270, 330, 387, 420, 560, 680, 779 plus a 20-frame tile (qc/mp4_tile.jpg, qc/key4.jpg, qc/key6.jpg); both thumbnails (qc/thumbs.jpg).

## Known nits
- On the far side of the doorway the figure walks in front of the wall slab (stylized side view, not a true 3D pass-through).
- The loop end frame is gold-tinted while frame 0 is dark night, so the loop matches composition and motion, not color.
- Not reviewed by tech expert yet. No APPROVE.json or WAQAS_GO.json was written. Nothing was uploaded.
