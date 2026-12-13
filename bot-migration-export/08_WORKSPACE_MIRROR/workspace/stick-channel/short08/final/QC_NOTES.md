# QC — MindStick Short #08 "Lean Into the Wind"

File: final/mindstick_short08_lean_into_the_wind.mp4
sha256: aad0a40fe734e89df45cb18b6bf6af167706cd4259701a3e01e4badb748d8368

## Specs (ffprobe / ebur128)
- 1080x1920, 30 fps, H.264 yuv420p + AAC 48 kHz stereo, 45.013 s
- Integrated loudness: -14.0 LUFS (LRA 3.5 LU)
- True peak: -2.6 dBTP (limit -1.5)
- freezedetect n=0.001 d=1: 0 freezes. Looser check n=0.003 d=0.7: 0 freeze_start events (no ~1s holds, ending never freezes).

## Rule checklist
- Captions on fixed overlay, centered, white/gold, each >=1.4s, text bottom ~480px above frame bottom, nothing on right rail: PASS (sim.ts validateCaptions + frames)
- Background 150% oversize before camera push (min cam scale 1.18): PASS
- Caption numbers match counter (BLOWN BACK 1/2/3 vs 01/02/03; lean-in gust not counted): PASS
- Speech bubble 80px text (I CAN'T WIN.): PASS
- Idle motion in recap (breath, sway, bounce, wave), subtle gold light leak (from start, grows after breakthrough): PASS
- Gold key words consistent incl. hook subtitle (WIND) and thumbnails (WIND, LEAN, LOW); counter label single grey: PASS
- Opens on action (mid-stride frame 0): PASS
- Kneel back leg short/tucked, bent arms when reaching: PASS
- More motion in last 15s (walk, arms up bounce, turn and wave): PASS
- Setbacks show real stumble/recoil (flung back, braced skidding feet, no walking while sliding): PASS (frames 2.1-3.1s checked)
- Slump has breathing + slow droop (11.5-17s): PASS
- Frames viewed at 0.2, 1.5, 2.3, 2.7, 3.2, 13, 15, 19, 21, 23.6, 27, 33, 38, 42, 44.9 s plus thumbnails.

## Known nits
- Figure passes in front of the reed clump while walking out (reeds are scenery behind him).
- Wind streaks are subtle by design.
- Not tech-expert reviewed; no APPROVE.json / WAQAS_GO.json written. Nothing uploaded.
