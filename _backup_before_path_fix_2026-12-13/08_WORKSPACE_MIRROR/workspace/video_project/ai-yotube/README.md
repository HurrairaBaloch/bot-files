# AI YouTube Studio

Video editing studio for a programming-education channel: reference-driven, code-generated
motion-graphics explainers (Remotion + HyperFrames + FFmpeg + Whisper + TTS).

**On a new computer?** Do `08_docs/SETUP_ON_A_NEW_PC.md` first (install Python, Node, FFmpeg, then `pip install -r requirements.txt` and `npm install`).

**Start here:** `08_docs/STYLE_GUIDE.md` (what our videos look like) -> `08_docs/WORKFLOW.md` (how to make one).

## Folder map

| Folder | What lives here |
|---|---|
| `00_brand-kit/` | `brand.json`, fonts, logos, colours, music, SFX, intro/outro. **Placeholder brand - replace.** |
| `01_references/` | 16 downloaded reference videos (`youtube/`, `instagram/`) + `analysis/` (contact sheets, metrics) |
| `02_raw-footage/` | Your own recordings (screen captures, camera) - empty, waiting for you |
| `03_exports/` | Final renders: `shorts/`, `long-form/`, `thumbnails/` |
| `04_projects/` | `remotion-studio/` (main), `hyperframes-studio/` (alternative) |
| `05_scripts/` | Video scripts (`*.script.json`) + Python tools (analyze, voice-over, summary) |
| `06_transcripts/` | Whisper transcripts of all references (txt / srt / word-timed json) |
| `07_assets/` | Generated audio per video, images, b-roll, icons |
| `08_docs/` | STYLE_GUIDE, REFERENCE_ANALYSIS, WORKFLOW |
| `09_tools/` | Tool notes / model downloads |
| `requirements.txt` | Python libraries (`pip install -r requirements.txt`) |

## The first video

`03_exports/shorts/hash-table_v1.mp4` - "How a Hash Table Works", 9:16, ~68 s, built with
`04_projects/remotion-studio` from `05_scripts/hash-table.script.json`.

## Quick commands

```bash
python -m yt_dlp -a 01_references/youtube/urls.txt ...         # download
python 05_scripts/analyze_reference.py                          # transcribe + analyse
python 05_scripts/new_video.py 05_scripts/<id>.script.json       # voice + folder + registration
cd 04_projects/remotion-studio && npm run studio                # preview
cd 04_projects/remotion-studio && npx remotion render src/index.ts HashTable ../../03_exports/shorts/out.mp4
```
