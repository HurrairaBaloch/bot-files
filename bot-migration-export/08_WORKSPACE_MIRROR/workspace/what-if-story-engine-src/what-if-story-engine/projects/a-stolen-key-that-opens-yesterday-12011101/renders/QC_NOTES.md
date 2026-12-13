# QC — "She Stole a Key That Opens Yesterday" (What-If Story Engine, first build)

File: renders/FINAL.mp4 — sha256 7cac852f7ea3e7650308087cf9cd434a6fcb6681aa0fbc47da401041fb2746f2
- 1080x1920 (9:16), 24 fps, H.264 + AAC 48 kHz stereo, 29.40 s (3×10 s clips, 0.35 s fadeblack crossfades)
- Loudness: -14.1 LUFS integrated, true peak -2.0 dBTP (two-pass loudnorm; pre-norm was -19.5 LUFS)
- freezedetect (-60 dB): no freeze ≥ 0.8 s
- Audio: Edge-TTS dialogue (6 voices across 5 on-screen roles + narrator), no overlapping lines (silence-measured), plus a quiet synthesized low drone + clock tick bed
- Picture: no text, captions, logos or speech bubbles seen in sampled frames

## Style lock
Holds: flat white circular faces, thick outlines, flat oval eyes, graphic brows, solid-colour hair/clothes, unshaded characters on a lit, textured 3D walnut-and-brass clock shop with contact shadows. Night teal → golden "yesterday" palette fits topic.
Minor drift: limbs are thin but not always pure black sticks (Pip's legs render white); Crane's body is slightly chunkier than "narrow torso". No anime/photoreal/3D-shaded faces.

## Story deviations from prompts (accepted, not regenerated)
- Clip 1: model had Crane enter and collar Pip at the back door (prompt had him outside). Dialogue + Clip 2 prompt adapted to that end frame.
- Clip 3: the door slams but does not visibly vanish; narration changed to "slammed shut".

## Pipeline changes
- scripts/assemble.py: output size now --size (default 1080x1920, scale+crop) instead of hard-coded 720x1280 pad. Original kept as scripts/assemble.py.orig.
- Raw assembly kept as renders/FINAL_raw_assembly.mp4 (pre-loudness/music bed).
- Video generations used: 3 (one per clip, no regens).
