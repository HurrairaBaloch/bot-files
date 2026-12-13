# What-If Story Engine

Topic-driven Shorts factory in the **flat 2D characters + stylized 3D backgrounds** style (Mark AI Guy method), inspired by [Ricks Clips](https://www.youtube.com/@RicksClips3000) — **not affiliated**.

## What you get

- **Any topic / genre** — what-if, thriller, comedy, mystery, sci-fi, true-twist (not rain-only)
- **Same visual method every time** — flat cel characters in dimensional sets
- **5–6 speaking roles** with **different Edge-TTS voices**
- Clip prompts + dialogue package from one command
- Assemble script for final 9:16 short

## Quick start

```bash
cd what-if-story-engine
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
pip install -r requirements.txt

# 1) Create a package from ANY topic
python -m engine.cli new --topic "a stolen key that opens yesterday" --duration 60 --genre thriller

# 2) Generate picture clips (Cursor / Kling / etc.) from:
#    projects/<id>/artifacts/CLIP_01_PROMPT.txt ...

# 3) Place videos as:
#    projects/<id>/assets/video/clip1.mp4, clip2.mp4, ...

# 4) Render 6 distinct voices + assemble
python scripts/render_voices.py --project projects/<id>
python scripts/assemble.py --project projects/<id>
# → projects/<id>/renders/FINAL.mp4
```

## Docs

| File | Purpose |
|------|---------|
| `docs/STYLE_GUIDE.md` | Permanent visual rules + topic workflow |
| `docs/CHANNEL_REFERENCE.md` | RicksClips format notes |
| `docs/AGENT_PROMPT.md` | Full chat-agent prompt (updated) |
| `config/voices.yaml` | 6 voice slots |
| `config/genres.yaml` | Genre arcs + keyword → genre |

## Quality

Keep the look you already like: vertical 9:16, flat cast, rich 3D sets, clean cuts. Only **story, clothes, locations, and palette** change with the topic — never the rendering method.
