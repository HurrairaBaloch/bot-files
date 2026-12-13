# CheerToons — Voice Agent (TTS)

**Always generate Shorts VO through this Piper voice agent. Never skip VO / never ship silent or music-only Shorts.**

## Default voice (locked 2026-09-23)

| Field | Value |
|-------|--------|
| **Engine** | Piper (open source) via `pipeline/tools/venv/bin/piper` |
| **Voice** | `en_US-amy-medium` |
| **Model path** | `pipeline/tools/voices/en_US-amy-medium.onnx` |
| **Config** | `pipeline/tools/voices/en_US-amy-medium.onnx.json` |
| **Length scale** | **`0.92`** (fast, punchy Shorts pacing) |
| **Source** | [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices) · MIT / open |

Amy was smoke-tested against lessac, joe, kristin, hfc_female, and ryan. **Amy sounds more natural than lessac-medium** for CheerToons pep Shorts. **Do not use `en_US-lessac-medium` for new Shorts.**

## Fallback

If Amy feels too soft on a particular script:

| Field | Value |
|-------|--------|
| **Voice** | `en_US-ryan-medium` |
| **Length scale** | `0.95` |
| **Model** | `pipeline/tools/voices/en_US-ryan-medium.onnx` |

## CLI pattern (per line)

```bash
echo "Your line here." | pipeline/tools/venv/bin/piper \
  --model pipeline/tools/voices/en_US-amy-medium.onnx \
  --output_file line_01.wav \
  --length-scale 0.92
```

## Pacing rules (with this voice)

- Speak rate: length-scale **0.92** (not 1.22+)
- Dead air between lines: **≤150ms** (prefer ~80–120ms)
- Visual beat duration ≈ spoken duration + tiny settle (target **1.0–1.8s** per beat when lines are short)
- Total Short: **~25–35s** punchy

## Channel note

CheerToons kinetic Shorts = Format K icons + **this Amy voice agent**. Document the voice used in each Short’s `UPLOAD_SEO.md`.
