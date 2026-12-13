# CheerToons Pipeline

End-to-end folder for **Shorts-first** production. Brand docs: `../docs/PRODUCTION_STRATEGY.md`.

## Folder layout

```
pipeline/
  characters/     # One slug per cast member (art, rig, expressions, mouth)
  backgrounds/    # Scene library + notes
  audio/
    music/        # CC0 jingles + beds you download
    sfx/          # CC0 SFX packs
    voice/        # Piper / recorded WAVs per Short
    MUSIC_LIBRARY.md
    SFX_LIBRARY.md
  scripts/        # Batch scripts (week01_batch.md, …)
  templates/      # short_script, longform_script, upload_checklist
  projects/       # Synfig/Blender project files per episode
  exports/
    shorts/       # Final 1080×1920 mp4
    longform/     # Final 1920×1080 (or 16:9) mp4
  tools/          # venv (Piper, faster-whisper), Rhubarb binary, INSTALL.md
```

## Produce one Short (checklist)

1. **Pick script** from `scripts/week01_batch.md` (or copy `templates/short_script.md`).  
2. **Cast + BG** — open character folders; pick BG from `backgrounds/LIBRARY.md`.  
3. **Voice** — activate tools venv and run Piper → save WAV under `audio/voice/<short-id>/`.  
4. **Lip sync** — Rhubarb JSON → drive mouth layers in Synfig.  
5. **Animate** — Synfig puppet; export image sequence or mp4 1080×1920 @ 24fps.  
6. **Edit** — Shotcut/Resolve: VO + music bed (see MUSIC_LIBRARY) + SFX; duck music under VO.  
7. **Captions** — faster-whisper → SRT → burn-in or upload SRT.  
8. **Upload checklist** — fill music license fields; schedule in Studio.  
9. **Export** — copy master to `exports/shorts/`.

### Piper + Rhubarb quick commands (this box)

```bash
source /workspace/youtube/cheertoons/pipeline/tools/venv/bin/activate
echo "Your line here" | piper \
  --model /workspace/youtube/cheertoons/pipeline/tools/voices/en_US-lessac-medium.onnx \
  --output_file /workspace/youtube/cheertoons/pipeline/audio/voice/line.wav

/workspace/youtube/cheertoons/pipeline/tools/bin/rhubarb/rhubarb \
  -f json -o /workspace/youtube/cheertoons/pipeline/audio/voice/line.json \
  /workspace/youtube/cheertoons/pipeline/audio/voice/line.wav
```

## Next art step

Design **Sunny Bloom** first (`characters/sunny-bloom/README.md`) → build Synfig cutout → produce Week 1 Short #1.
