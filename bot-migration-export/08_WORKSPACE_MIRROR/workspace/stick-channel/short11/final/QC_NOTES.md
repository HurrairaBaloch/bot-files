# QC — MindStick Short #11 "Sharpen the Axe First"

File: final/mindstick_short11_sharpen_the_axe.mp4
sha256: 33c5aeb96bb9cc9abd00804e3003eb702bfb667740cb6130a789f48470991d46
Built 2026-12-08 ~18:45 PKT. One lean render, no AI video, no re-render.

## Specs (ffprobe / ebur128)
- 1080x1920, 30 fps, H.264 yuv420p + AAC 48 kHz stereo, 26.005 s (780 frames)
- Integrated loudness: -14.1 LUFS (LRA 4.0 LU)
- True peak: -1.6 dBTP (limit -1.5): PASS
- freezedetect n=0.003:d=1.5: 0 freezes. Stricter n=0.003:d=0.7: 0 freeze_start events, so there are no ~1 s holds and the ending never freezes: PASS
- silencedetect -45 dB / 0.5 s: no silence. The music runs from frame 0 to the end, with only a 0.2 s tail dip into the loop.
- blackdetect: no black frames.

## Audio
- No voiceover. Music + SFX only.
- Music: "Darkest Child" by Kevin MacLeod (incompetech.com), excerpt 54.168–80.168 s of /workspace/stick-channel/music/KevinMacLeod_Darkest_Child.mp3. License: CC BY 4.0, attribution required. The attribution is in the upload_package.json description:
  Music: Darkest Child by Kevin MacLeod (incompetech.com) / Licensed under Creative Commons: By Attribution 4.0 / http://creativecommons.org/licenses/by/4.0/
- Beat sync: the track's beat (129 BPM, 0.465 s) is aligned so a beat lands on the first chop at 0.3 s. Chops (0.3 / 2.625 / 4.95), the slump end and camera push (9.135), the sharpening (10.53), the sharp chop (13.785), the crash (14.715), the recap beats (17.505 / 20.295) and the CTA + run (22.62) all sit on the beat grid.
- SFX (numpy, scripts/build_short11_audio.py): a swing whoosh on frame 0, a thunk + metal clank on each dull chop, whetstone scrapes during sharpening, a ting when the edge gleams (12.6 s), a deep bite + wood crack + whoosh on the sharp chop, a crash + boom + swell when the tree lands, a tick + whoosh at the CTA/run, and a wind-up whoosh into the loop.
- Two-pass loudnorm (I=-14, TP=-2) on the mix, then AAC 256k in the mp4.

## Hook / opening
- Frame 0: night forest, a big tree at the right with a grey whetstone at its foot. The big white stick figure (~550 px including the axe) already has the axe overhead, and the swing is coming down at the trunk. "ALL EFFORT. / NO PROGRESS." (PROGRESS gold) is pinned at the top with the subtitle "ONE TREE. ONE DULL AXE." (AXE gold). A swing whoosh plays on frame 0. No fade-in, no title card, no black.
- The hook text first appears at 0.000 s (frame 0). It is shown in action at 0.3 s: the first chop with impact star, chips, falling leaves, tree shiver, camera shake and counter 01.

## No-yellow-on-figure check (Waqas rule)
- The design has no scarf or sash. Strokes are pure #FFFFFF with a dark #06070B backing outline and a soft white glow (feGaussianBlur 1.6 of the white strokes). There is no warm color swap near the light. The axe is grey steel (#7D838F, then #B9C0CC with a white edge after sharpening) with a dark grey-brown handle (#5E5248). Sparks and the gleam are white or ice-blue.
- Pixel check (qc/yellow_check.txt) on mp4 frames 0, 5.3, 9.8 (mid-video), 12.6 (sharpen), 13.79 (climax chop), 14.8 (tree falling), 16.5, 18.5 (arms up in front of the sunrise), 21.0 and 25.95. In each frame the figure is the largest white blob. Yellow means R>150, G>110, B<0.65·G and R−B>70. Result: 0 yellow pixels on the figure and 0 in the 10 px ring around it, in every frame. The figure's mean RGB is (254,254,254): PASS
- Thumbnails (qc/thumb_yellow_check.txt): 0 yellow pixels on the figure and 0 in the 10 px ring, for both thumbnails: PASS
- Gold is used only for text keywords, the CTA pill, the sunrise glow + rays behind the tree, the ground glow right of the stump, and the subtle top-right light leak.

## Rule checklist
- Captions are on a fixed overlay, centered, bright white with gold key words, max width 840, nothing on the right rail. The shortest caption is 1.36 s (LOOK AT THE AXE.). The text bottom sits ~520 px above the frame bottom (CTA ~535 px): PASS
- Backdrop is 150% oversize before any camera push (cam scale 1.38–1.65): PASS
- Caption numbers match the counter: CHOP 1/2/3/4 vs 01/02/03/04, each caption starts 0.4 s after the increment and ends before the next one: PASS
- Speech bubble text is 80 px (I'M TOO WEAK.): PASS
- Idle motion in the recap: arms-up sway/bounce/breath, a wave with weight shift, then a run + wind-up. There is a subtle gold light leak top-right plus a faint sunrise glow peeking around the canopy from frame 0: PASS
- Gold key words are consistent (PROGRESS, AXE, CHOP n, SHARPEN) in the hook, captions and both thumbnails. The counter label CHOPS is single grey: PASS
- Figure size: FIG_S 2.6. Measured height of the white figure: 553 px (f0, with the axe), 434–467 px walking, 615 px arms up: PASS
- Natural limbs: bent elbows on the wind-up, chop, sharpening and wave; a braced recoil with skidding feet; the slump breathes. There is more motion at the end (wave, then a run, then a wind-up): PASS
- Environment effects read clearly: white impact star + ring, wood chips, falling leaves, tree shiver, white whetstone sparks, edge gleam, the tree toppling, crash dust + leaves, the sunrise flood with rays, and drifting motes: PASS
- The figure physically completes the key action: he sharpens on the stone, and the 4th chop fells the tree: PASS
- Loop: the last 1.4 s is the wind-up at an identical second tree (+ whetstone + faint sunrise leak). The camera drift is periodic over 26 s, so the last frame (25.95 s) has frame 0's framing and pose, with the swing about to come down: PASS
- Hook ≤ 6 words (4): PASS. Length 26 s (target 20–30): PASS
- Frames viewed: Remotion stills (qc/tileA.jpg, tileB.jpg, tileC.jpg, tileE.jpg), an 18-frame mp4 tile (qc/mp4_tile.jpg), loop/climax keys (qc/key4.jpg) and the thumbnails (qc/thumbs_v2.jpg).

## Known nits
- On the last frame the blade is the sharpened (bright-edged) axe, while frame 0 shows the dull one. The loop matches pose, framing and motion, not the blade state.
- The felled trunk rests at an angle from the stump top (stylized). During the final run the figure passes in front of the fallen canopy.
- True peak -1.6 dBTP is within the limit (-1.5) with only 0.1 dB of margin.
- node_modules: the short10 symlink target (short02/node_modules) no longer exists on this box, so short11 has its own `npm ci` install from the copied package-lock.json.
- Not reviewed by tech expert yet. No APPROVE.json or WAQAS_GO.json was written. Nothing was uploaded.
