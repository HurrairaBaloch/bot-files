# CheerToons — Tool Stack (Verified)

Research window: 2024–2026 sources via WebSearch/WebFetch (Sep 2026).  
Install experiments on this Linux box: see [`../pipeline/tools/INSTALL.md`](../pipeline/tools/INSTALL.md).

---

## Decision summary

| Role | Primary | Fallback | Avoid for commercial Shorts |
|------|---------|----------|------------------------------|
| Character art | **Krita** | Inkscape (vector parts) | — |
| Daily cutout puppets | **Synfig Studio** | **OpenToonz** (Skeleton/IK) or **Blender Grease Pencil** | Pencil2D (no rigging); Cascadeur Free (3D + non-commercial) |
| TTS | **Piper** | espeak-ng (scratch only) | Coqui/XTTS until needed (heavy) |
| Lip sync | **Rhubarb 1.13** | Manual mouth keys | — |
| Edit | **Shotcut** | DaVinci Resolve Free | — |
| Captions | **faster-whisper** + ffmpeg | whisper-captions GitHub; Studio auto-captions | Cloud-only APIs (optional later) |
| SFX/music | YT Audio Library, Freesound, Pixabay | Kenney CC0 UI/SFX packs | Uncleared random TikTok audio |

### Why Synfig as primary animator?

- Documented **cutout** workflow (image or vector parts + group pivots / bones).  
- Built for **reusable** character motion (export angles, recycle walks/nods).  
- Lighter mental model than Blender’s 3D viewport for pure 2D Shorts.  
- GPL / free for commercial YouTube.

OpenToonz is excellent (closest free “Harmony-like” cutout). Prefer it if you already trained on it. Blender GP wins for camera moves, 3D staging, and all-in-one render — use as fallback when Synfig hits a wall.

**Cascadeur Free (2025–2026):** Physics **3D** animation; free plan is **non-commercial** and exports `.casc` only — **do not** use for CheerToons monetization path.

**Pencil2D:** Maintainers steer cutout users to OpenToonz / Synfig / Blender — no symbol/rig system.

---

## Recommended workflow order

```
1. Design     Krita → PNG parts (body, head, eyes, mouths A–H)
2. Rig        Synfig cutout groups / bones → save puppet library
3. Script     templates/short_script.md → batch in scripts/
4. Voice      Piper → WAV per line / per Short
5. Lip sync   Rhubarb → JSON mouth cues → drive mouth layers
6. Animate    Synfig: pose-to-pose, 12–24 fps, 1080×1920
7. Edit       Shotcut/Resolve: assemble, SFX, music bed, loudness
8. Captions   faster-whisper → SRT → burn-in (ffmpeg) or upload SRT
9. Upload     Studio checklist (templates/upload_checklist.md)
```

---

## Tool details & links

### Krita
- **License:** GPL  
- **Link:** https://krita.org  
- **Linux:** `sudo apt install krita` (Debian trixie candidate: 5.2.9)  
- **Use:** Model sheets, part sheets, expression atlases  

### Synfig Studio
- **License:** GPL  
- **Link:** https://www.synfig.org · Cutout docs: https://wiki.synfig.org/Doc:Cut-out_Animation  
- **Linux:** Not in Debian trixie apt (checked 2026-09-23). Download AppImage/binary from synfig.org releases.  
- **Use:** Primary puppet animation  

### OpenToonz (fallback)
- **License:** BSD-style (OpenToonz)  
- **Link:** https://opentoonz.github.io  
- **Use:** Skeleton links, IK cutout  

### Blender Grease Pencil (fallback)
- **License:** GPL  
- **Link:** https://www.blender.org · GP animation docs in Blender manual  
- **Linux:** `sudo apt install blender` (trixie: 4.3.2)  
- **Use:** Hybrid 2D/3D, camera, compositing  

### Piper TTS
- **License:** MIT  
- **Link:** https://github.com/rhasspy/piper  
- **PyPI:** `pip install piper-tts`  
- **Voice used here:** `en_US-lessac-medium` from https://huggingface.co/rhasspy/piper-voices  
- **Status:** Installed + smoke-tested under `pipeline/tools/`  

### Rhubarb Lip Sync
- **License:** MIT  
- **Link:** https://github.com/DanielSWolf/rhubarb-lip-sync  
- **Version verified:** 1.13.0 Linux binary  
- **Status:** Installed + smoke-tested against Piper WAV  

### Shotcut / DaVinci Resolve
- Shotcut: https://shotcut.org · apt `shotcut` (25.03 on trixie)  
- Resolve: Blackmagic Design free download (proprietary free)  

### faster-whisper + ffmpeg
- https://github.com/SYSTRAN/faster-whisper  
- ffmpeg already on box (7.1.5)  
- Caption helpers (optional GitHub):  
  - https://github.com/willtheorangeguy/whisper-captions  
  - https://github.com/princeofscale/VerticalVideoGenerator (reframe + burn-in; may need API keys)  
  - https://github.com/joe-jns/long-video-to-shorts (Phase 2 clipping)  

### Audio libraries
- YouTube Audio Library (in Studio)  
- https://freesound.org (filter license)  
- https://pixabay.com/music/  

---

## Free asset packs (characters / BGs) — specific + licenses

| Pack | License | Link | Notes for CheerToons |
|------|---------|------|----------------------|
| Kenney **Shape Characters** | **CC0** | https://opengameart.org/content/shape-characters · https://kenney-assets.itch.io/shape-characters | Mix-and-match geometric parts — great for **temp puppets / animatics**, not final brand art |
| Kenney **Scribble Platformer** | **CC0** | https://kenney-assets.itch.io/scribble-platformer | Hand-drawn vibe tiles + characters for scratch Shorts |
| Kenney **New Platformer Pack** | **CC0** | https://opengameart.org/content/new-platformer-pack | Tiles, characters, BGs, sounds (2025) |
| Kenney **Background Elements** | **CC0** | https://kenney.nl/assets/background-elements · OpenGameArt mirror | Trees, hills, castles — outdoor layers |
| Kenney **Foliage Pack** | **CC0** | https://opengameart.org/content/foliage-pack-100x | Nature props |
| Kenney **Roguelike Indoor** | **CC0** | https://opengameart.org/content/roguelike-indoor-pack | Furniture for “Cheer Desk” interiors (stylize later) |
| Kenney **Pixel Platformer** | **CC0** | https://kenney-assets.itch.io/pixel-platformer | Only if you accept pixel look for tests |

**Policy:** CC0 packs are fine for **prototypes and BG block-ins**. Final CheerToons cast should be **original Krita art** matching `brand/colors.md` so the channel is unmistakably yours. Credit Kenney when convenient (not required for CC0).

---

## If a tool fails

| Failure | Do this |
|---------|---------|
| Synfig won’t install | Use Blender 2D Animation template + armature cutout |
| Piper voice odd | Try another rhasspy voice (e.g. `en_US-amy-medium`) or record phone VO |
| Rhubarb misses phonemes | Use `--recognizer phonetic`; or key mouths by ear (A/E/O/rest) |
| Whisper slow on CPU | Use `base`/`tiny` model; or upload and use Studio auto-captions + light edit |
| Shotcut crash | Resolve Free, or ffmpeg concat for simple A-roll |

---

## Audio copyright rule (mandatory)

| Do | Don't |
|----|-------|
| YouTube Audio Library; CC0 Kenney/OGA; Freesound CC0; Pixabay with certificate if claimed | Popular songs, uncleared trends, NC licenses, ambiguous “free” packs |
| Log **track name + license + URL** on `upload_checklist.md` every time | Assume “royalty-free” from a random channel is safe |

See [`../pipeline/audio/MUSIC_LIBRARY.md`](../pipeline/audio/MUSIC_LIBRARY.md) and [`../pipeline/audio/SFX_LIBRARY.md`](../pipeline/audio/SFX_LIBRARY.md).
