# MindFrame-Style Motivational Short — Source Code (`WHO REACHES THE TOP?`)

Complete standalone open-source code for the **9:16 vertical (1080×1920, 30 fps, 42s)** dark mindset 4-lane stickman animation + slowed Brazilian Phonk soundtrack.

## Requirements
- **Node.js 18+** (for Remotion)
- **Python 3.10+** with `edge-tts` (`pip install edge-tts`) + **FFmpeg** (only needed if you want to regenerate/customize the audio — pre-mastered audio is already included in `public/audio/mindframe_phonk_master.m4a`)

## Quick Start
```bash
# 1. Install video dependencies
npm install

# 2. (Optional) Regenerate/customize the Brazilian Phonk + SFX soundtrack
python scripts/build_phonk_audio.py

# 3. Preview interactively in Remotion Studio
npm run studio

# 4. Render the final 1080x1920 30fps MP4
npm run render
```

## Included Files
- `src/mindframe/MindFrameSummit.tsx` — Main 42-second 4-lane simulation timeline, header, beat-drop shake, and closing punchline
- `src/mindframe/LaneCard.tsx` — Dark charcoal card renderer, scrolling parallax cave & mileposts, glowing gold monolith, rope snap physics, spark & blood trails, whiteboard, and 100 m hanging golden lantern
- `src/mindframe/StickmanIK.tsx` — Articulated glowing white stick-figure rig (pulling, bare-handed pushing, resting, writing, quitting, standing calm, collapsed)
- `scripts/build_phonk_audio.py` — Open-source slowed Brazilian Funk / Dark Phonk beat, pitched vocal chops, synced rope-snap & golden lantern chimes, and `-13.5 LUFS` mastering
- `public/audio/mindframe_phonk_master.m4a` — Ready-to-render mastered audio track
