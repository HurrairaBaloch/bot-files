# 05_scripts

| File | What it does |
|---|---|
| `hash-table.script.json` | The first video's script (scenes, `*accent*` words, voice, pace) |
| `new_video.py` | **one command for a new video**: voice-over + timing, scaffolds `src/videos/<id>/` with a working starter layout, registers it |
| `make_voiceover.py` | script JSON -> TTS per scene -> stitched voice -> whisper word timing aligned to script -> Remotion data JSON + mp3 |
| `analyze_reference.py` | for every reference: probe, transcribe, scene-detect, contact sheet. Optional filter arg. |
| `finalize_video.py` | post-render: yuv420p + loudness normalisation to -14 LUFS for social upload |
| `make_share_zip.py` | packages the whole studio into one zip to send to someone (skips node_modules, caches, raw renders); `--no-references` also drops the reference .mp4 files |
| `build_summary.py` | merges analysis into `01_references/analysis/ALL_SUMMARY.json` + prints a table |

Run with `python 05_scripts/<file>` from the studio root (scripts locate the root themselves, so any folder location works). See `08_docs/WORKFLOW.md`.
