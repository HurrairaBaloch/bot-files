# CheerToons Tools — Install Notes (this Linux box)

**Host:** Debian trixie-based box · Verified **2026-09-23 (Asia/Karachi)**.  
**Policy:** Lightweight CLI installed here. Heavy GUIs documented for apt / download — not force-installed headless.

---

## Already present / succeeded

| Tool | Status | Location / command |
|------|--------|--------------------|
| **ffmpeg** 7.1.5 | ✅ Preinstalled | `ffmpeg`, `ffprobe` |
| **Python** 3.13 + venv | ✅ | `pipeline/tools/venv/` |
| **piper-tts** (PyPI) | ✅ Installed in venv | `source venv/bin/activate` → `piper` |
| **Voice** `en_US-lessac-medium` | ✅ Downloaded | `pipeline/tools/voices/en_US-lessac-medium.onnx` (+ `.json`) |
| **faster-whisper** 1.2.1 | ✅ In venv | `import faster_whisper` |
| **Rhubarb Lip Sync** 1.13.0 | ✅ Linux binary | `pipeline/tools/bin/rhubarb/rhubarb` |

### Piper smoke test (PASSED)

```bash
source /workspace/youtube/cheertoons/pipeline/tools/venv/bin/activate
echo "CheerToons says hello. Keep going — you've got this!" | piper \
  --model /workspace/youtube/cheertoons/pipeline/tools/voices/en_US-lessac-medium.onnx \
  --output_file /workspace/youtube/cheertoons/pipeline/tools/piper_smoke.wav
# Result: ~3.6s WAV @ 22050 Hz mono — OK
```

### Rhubarb smoke test (PASSED)

```bash
/workspace/youtube/cheertoons/pipeline/tools/bin/rhubarb/rhubarb \
  -f json -o /workspace/youtube/cheertoons/pipeline/tools/rhubarb_smoke.json \
  /workspace/youtube/cheertoons/pipeline/tools/piper_smoke.wav
# Result: mouthCues generated (17 cues on sample) — OK
```

---

## GUI / apt packages (not installed on this headless session)

Checked with `apt-cache policy` after `apt-get update`:

| Package | Candidate (Debian trixie) | Install when you have a desktop |
|---------|---------------------------|----------------------------------|
| **krita** | 5.2.9 | `sudo apt install krita` |
| **blender** | 4.3.2 | `sudo apt install blender` |
| **shotcut** | 25.03.29 | `sudo apt install shotcut` |
| **synfig** | *(none in apt)* | Download AppImage/binary from https://www.synfig.org |
| **opentoonz** | *(not in apt)* | https://opentoonz.github.io |
| DaVinci Resolve | N/A (proprietary) | Blackmagic Design site |

Skipping full GUI installs here avoids pulling large desktop dependency trees onto a shared headless agent box.

---

## Re-create Python tools from scratch

```bash
cd /workspace/youtube/cheertoons/pipeline/tools
python3 -m venv venv
source venv/bin/activate
pip install -U pip
pip install piper-tts faster-whisper

# Voice (Hugging Face rhasspy/piper-voices)
mkdir -p voices
wget -O voices/en_US-lessac-medium.onnx \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx"
wget -O voices/en_US-lessac-medium.onnx.json \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json"
```

### Rhubarb re-download

```bash
cd /tmp
wget -O rhubarb.zip \
  "https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.13.0/Rhubarb-Lip-Sync-1.13.0-Linux.zip"
unzip rhubarb.zip
mv Rhubarb-Lip-Sync-1.13.0-Linux /workspace/youtube/cheertoons/pipeline/tools/bin/rhubarb
```

---

## Failed / skipped

| Item | Result |
|------|--------|
| `apt-get update` without sudo | Permission denied (fixed with sudo for policy check only) |
| Synfig via apt | No candidate on Debian trixie |
| Piper auto voice via `--data-dir` name only | Failed until explicit `.onnx` path + HF download (API expects model path) |
| Heavy GUI install (Krita/Blender/Shotcut) | Skipped intentionally (headless) |
| Coqui / XTTS | Skipped — Piper sufficient for Phase 0–1 |

---

## Audio assets installed

See `../audio/MUSIC_LIBRARY.md` — Kenney CC0 jingles + interface/RPG SFX downloaded under `../audio/music/` and `../audio/sfx/`.
