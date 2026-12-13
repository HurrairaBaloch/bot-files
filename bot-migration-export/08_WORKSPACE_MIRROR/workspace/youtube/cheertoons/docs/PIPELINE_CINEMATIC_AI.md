# Umbrafable: cinematic AI story pipeline (open-source first)
**Drafted 2026-09-26 (PKT)** for Waqas Ahmad. Replaces the kinetic-icon Shorts pipeline for the new dark-fantasy/mystery direction. The old `pipeline/` files are kept.
Prices and specs were checked on 2026-09-26 against the linked sources. **Anything marked "est." is my estimate, not a quote.** Prices move weekly, so re-check before paying.

---

## 0. This box: hardware test (run 2026-09-26 22:16 PKT)
| Check | Result |
|---|---|
| `nvidia-smi` | **command not found → no NVIDIA GPU** |
| CPU | 8 vCPU, Intel Xeon (Sapphire-Rapids-class: AVX-512, AMX-BF16/INT8) |
| RAM | 15 GiB total (~10 GiB available), no swap |
| Disk | 126 GB overlay, **105 GB free** |
| OS/tools | Debian trixie, Python 3.13, ffmpeg 7.1.5, uv; venvs in `/workspace/ai_venvs/` (kokoro, imggen, chatterbox) |

**What actually ran here (measured):**
| Test | Result |
|---|---|
| SD-Turbo text→image, 4 steps, CPU fp32, torch 2.x CPU | **~8–11 s per 512×512 or 768×432 image** (model load ~30 s). Painterly quality is usable for placeholders, animatics and thumbnail drafts, but prompt adherence is weak. Outputs: `pipeline/tests/cpu_imggen/`, `pipeline/episodes/EP-001/keyframes/*_cpu.png` |
| Kokoro-82M TTS (onnx) | **~7× realtime** (21 s of audio in 3 s) |
| Chatterbox TTS (torch CPU) | ~0.44× realtime (19 s of audio in 43 s). Fine for dialogue lines. |
| Piper | ~12× realtime (but see the licence warnings) |
| faster-whisper small.en int8 | subtitles for a 16 s clip in a few seconds |
| ffmpeg animatic (Ken Burns + VO + SFX + title card + burned subs) | **16 s 1280×720 cold open built in 14 s**, from `EP-001/edit/build_coldopen_animatic.sh` → `EP-001/export/EP001_coldopen_CPU_ANIMATIC_TEST.mp4` |

**Not feasible here:** any real image-to-video model (Wan 2.1/2.2, LTX, HunyuanVideo, CogVideoX, Mochi, SkyReels, FramePack). They need CUDA and 8–80 GB VRAM. On CPU a single 5 s clip would take many hours even if it fitted in 15 GB of RAM, so I didn't fake a test. Large image models (Qwen-Image 20B, Flux dev 12B) also don't fit comfortably in RAM.
**What this box is good for:** scripts, TTS (all voices), subtitles, music/SFX prep, thumbnail layout, animatics, final ffmpeg assembly and QC. **Video generation must happen on a GPU.**

---

## 1. GPU plan (decision for Waqas)

### (a) Rent a GPU ← recommended to start
| Provider | GPU | $/hr (checked Sep 2026) | Source |
|---|---|---|---|
| RunPod Community | RTX 4090 24 GB | **$0.34** | https://gpurentalprices.com/providers/runpod (verified 2026-09-19), runpod.io/pricing |
| RunPod Secure | RTX 4090 | $0.74 | same |
| RunPod | RTX 5090 32 GB | $0.69 community / $0.99 secure | aliteq.com/cloud-gpu (2026-09-23), gpurentalprices |
| RunPod | L40S 48 GB | $0.79 comm / $1.09 secure | gpurentalprices |
| RunPod | H100 80 GB | $1.99 PCIe comm → $3.49 SXM secure | gpurentalprices |
| Vast.ai marketplace | RTX 4090 | $0.26–0.50 (floor $0.33, median ~$0.50 on 2026-09-25) | https://llmhosting.ai/gpus/rtx-4090, https://gpufinder.dev/gpu/rtx-4090 |
| Vast.ai | RTX 5090 | ~$0.32–0.47 | https://gpufinder.dev/gpu/rtx-5090 |
| RunPod network volume (keeps ComfyUI and models between sessions) | — | **$0.07/GB/month** (<1 TB) → 100 GB ≈ $7/mo | https://docs.runpod.io/storage/network-volumes |
Modal and other serverless options also work, but pods + ComfyUI are simpler for manual shot-by-shot work.

**Which GPU for which model**
| Model | Minimum practical | Good choice |
|---|---|---|
| Wan 2.2 I2V-A14B (FP8 + LightX2V 4-step) | 24 GB (4090) | **RTX 5090 32 GB** or L40S 48 GB (less offloading) |
| Wan 2.2 TI2V-5B | 8 GB (ComfyUI offload) / 24 GB official | 4090 |
| LTX-2 (19B, audio+video) | 16 GB quantized preview; 24–32 GB production | 5090 / L40S |
| HunyuanVideo 1.5 (8.3B) | 14 GB with offload | 4090 |
| Z-Image-Turbo / Qwen-Image keyframes | 8–16 GB / 16–24 GB | 4090 |

**Estimated cost per 5-min episode on a rented RTX 4090 (est.)**
~55 shots × ~2.5 takes ≈ 140 I2V clips × ~150 s (Wan 2.2 14B + 4-step LoRA, 720p, 81 frames: reported 80–180 s on a 4090 [reddit/kijai reports]) ≈ **5.8 h**, plus keyframes/refs ~1 h, upscale/interpolation ~0.5 h and session overhead ~1 h → **~8–9 GPU-hours ≈ $3 (Community $0.34) to $7 (Secure $0.74)**, plus storage. On a 5090 it's ~half the wall time at ~2× the rate, so about the same money.
→ **At 2 episodes/week: ≈ $25–60/month GPU + $7 storage (est.).**

### (b) Waqas's own PC (only if it has an NVIDIA GPU) · **question for Waqas: which GPU and how much VRAM/RAM?**
| VRAM | What runs |
|---|---|
| 6–8 GB (RTX 3060 laptop/4060) | FramePack (6 GB min, but slow: ~1.5–2.5 s/frame even on a 4090), Wan 2.2 TI2V-5B GGUF Q4–Q8 at 480–720p with offload, Z-Image-Turbo FP8/GGUF, SDXL |
| 12 GB (3060 12G/4070) | above + Wan 2.2 14B GGUF Q4 (slow, 480p recommended), HunyuanVideo 1.5 with offload at 480p |
| 16 GB (4060 Ti 16G/4080/5080) | Wan 2.2 14B GGUF Q5_K_M at 720p (community-reported), HunyuanVideo 1.5 (14 GB min), LTX-2 quantized previews, Qwen-Image GGUF Q4 |
| 24–32 GB (3090/4090/5090) | everything in this doc at 720p |
System RAM of 32 GB minimum and **64 GB recommended** (offloading). An AMD or Intel GPU is not recommended (most workflows are CUDA-first).
Sources: Wan2.2 README https://github.com/Wan-Video/Wan2.2 · VRAM guide https://localaimaster.com/blog/wan-vram-requirements-by-gpu · HunyuanVideo-1.5 https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5 · FramePack https://github.com/lllyasviel/FramePack · LTX hardware https://ltx.io/blog/hardware-for-ai-video-models

### (c) Free tiers (fine for learning, too slow and unreliable for 2 episodes/week)
- **Kaggle:** ~**30 GPU-hours/week** (T4×2 or P100, 16 GB each), **9 h max session**. https://www.kaggle.com/docs/efficient-gpu-usage. T4/P100 have no fast bf16/FP8, so Wan 14B is impractical. Wan 5B at 480p, Z-Image/SDXL keyframes, Real-ESRGAN and RIFE are all OK.
- **Google Colab free:** no published quota; the GPU (usually a T4) comes and goes, sessions run ≤12 h, and there are idle timeouts. https://research.google.com/colaboratory/faq.html. Google has restricted some image-generation UI notebooks on free Colab before, so check the current FAQ/ToS.
- Use free tiers for experiments (LoRA tests, keyframe batches), not the production critical path.

---

## 2. Pipeline, stage by stage (primary · fallback · licence)

| # | Stage | Primary | Fallback | Licence notes |
|---|---|---|---|---|
| 1 | Story & script | A strong LLM (Grok/Claude/GPT) for the outline, then a **human rewrite** (originality) | **Qwen3-8B/14B** local via llama.cpp (runs on this CPU box at a few tok/s, est.) | Qwen3 Apache-2.0. Script ownership is yours. |
| 2 | Character/world consistency | **Qwen-Image-Edit-2509** multi-image reference editing (character sheet → every keyframe) in ComfyUI | Train a small **character LoRA** (ai-toolkit/kohya) on Z-Image/SDXL from 15–25 curated ref images (~30–60 min on a 4090, est.). IP-Adapter/PuLID for faces. | Qwen-Image-Edit **Apache-2.0** ✅ (https://huggingface.co/Qwen/Qwen-Image-Edit-2509). **FLUX.1 Kontext [dev] = BFL non-commercial model licence**: outputs may be used commercially, but production use of the model needs a BFL licence. Avoid it as the core tool. |
| 3 | Keyframe images | **Z-Image-Turbo** (6B, 8 steps, 16 GB bf16 / 8 GB fp8) for speed; **Qwen-Image** (20B) for complex compositions | SDXL + a painterly LoRA; FLUX.1 **schnell** | Z-Image-Turbo **Apache-2.0** ✅ · Qwen-Image **Apache-2.0** ✅ · FLUX.1 schnell Apache-2.0 ✅ · SDXL CreativeML OpenRAIL++-M ✅ (use restrictions) · **FLUX.1 [dev] non-commercial model licence** (outputs allowed, model use restricted, no training competitors) · FLUX.2 klein 4B Apache-2.0, klein 9B non-commercial · SD-Turbo (used for the CPU test) = Stability Community Licence, commercial OK under $1M revenue with registration |
| 4 | Image→video | **Wan 2.2 I2V-A14B** (FP8 + LightX2V 4-step LoRA) in ComfyUI · 1280×720, 81 frames @16 fps (≈5 s) · **~80–180 s/clip on a 4090** (est. from community reports), ~27 s on a 5090 with native LightX2V · 24 GB+ | **Wan 2.2 TI2V-5B** (720p/24 fps, <9 min/5 s on a 4090 unoptimized, 8–24 GB) · **LTX-2** (fast, native audio, 24–32 GB) for quick B-roll · **HunyuanVideo 1.5 I2V** (8.3B, 14 GB, <75 s at 480p step-distilled on a 4090) | Wan 2.2 **Apache-2.0** ✅ · LTX-2 open-weights licence: **free for entities under $10M revenue**, paid above ✅ · HunyuanVideo/1.5: Tencent Community Licence, **territory excludes EU, UK, South Korea**, and >100M MAU needs permission ⚠️ (OK for a Pakistan-based creator, but prefer Wan) · FramePack code Apache, but it runs HunyuanVideo weights, so the Hunyuan licence applies |
| 5 | Upscale & interpolation | **Real-ESRGAN** (x2, `realesr-general-x4v3` / anime-video model) 720p→1440p→downscale to 1080p; **RIFE** (Practical-RIFE) 16→24 fps (or 32 fps then drop) | ffmpeg `scale=lanczos` + `unsharp`; FILM interpolation; `minterpolate` (lowest quality) | Real-ESRGAN BSD-3 ✅ · RIFE MIT ✅ · FILM Apache-2.0 ✅ |
| 6 | Narration & voices | **Kokoro-82M** (`bm_lewis` narrator, or `am_michael` US) on this CPU box, 7× realtime | **Chatterbox** (MIT, emotion "exaggeration" control, CPU-OK) for character lines; Orpheus-3B (Apache, GPU) | Kokoro **Apache-2.0** ✅ · Chatterbox **MIT** ✅ (inaudible PerTh watermark) · **XTTS-v2 = Coqui CPML (non-commercial)** ❌ · **F5-TTS weights CC-BY-NC** ❌ · StyleTTS2 code MIT (check the dataset of any pretrained voice) · **Piper voices: ryan = CC BY-NC-SA, lessac = Blizzard research licence, amy = derived from lessac** ❌ for monetization, joe = CC0 dataset but fine-tuned from lessac ⚠️ |
| 7 | Music & SFX | **YouTube Audio Library** (monetization-safe) + **CC0** (Freesound CC0 filter, Kenney CC0 already in `pipeline/audio/sfx/`) | **ACE-Step** (Apache-2.0) for custom score cues; **Stable Audio Open** for ambiences/SFX | ACE-Step Apache-2.0 ✅ · Stable Audio Open: Stability Community Licence, commercial OK **under $1M revenue with registration** ⚠️ · **MusicGen weights CC-BY-NC** ❌ · Keep `audio/LICENSES.md` per episode |
| 8 | Edit & assembly | **ffmpeg scripted** (tested: `EP-001/edit/build_coldopen_animatic.sh`), timeline from `shotlist.csv` | **DaVinci Resolve (free)** for the grade/final mix · Kdenlive or Shotcut (GPL) · Blender VSE | ffmpeg LGPL/GPL ✅ · Resolve free = proprietary but free ✅ |
| 9 | Subtitles | **faster-whisper** (small.en or large-v3 on GPU) with word timestamps, then **replace the words with the script text** (fixes names like "Hollow Mere") → `.srt` uploaded as captions (and optionally burned in) | whisperX forced alignment · YouTube auto-captions then edit | faster-whisper MIT ✅ |
| 10 | Thumbnails | Hero keyframe from Qwen-Image/Z-Image (close-up face/creature/eye, high contrast) → `rebrand/tools/make_thumbnail.py` (2–4 words, Anton) → 2–3 variants → **YouTube Test & Compare** | GIMP/Photopea manual polish | Fonts OFL ✅ |

### ComfyUI setup on a rented pod (summary)
1. RunPod → pick an RTX 4090/5090 → template "ComfyUI" (or the official PyTorch image + `git clone comfyanonymous/ComfyUI`) → attach a 100 GB network volume at `/workspace`.
2. Custom nodes: ComfyUI-Manager, ComfyUI-WanVideoWrapper (kijai) or native Wan nodes, ComfyUI-GGUF, VideoHelperSuite, Frame-Interpolation (RIFE).
3. Models (once, onto the volume): Wan2.2 I2V-A14B FP8 (2 experts × ~14.3 GB) + LightX2V 4-step LoRA + umt5 text encoder + Wan VAE; Z-Image-Turbo; Qwen-Image-Edit-2509 (FP8/GGUF); Real-ESRGAN weights.
4. Save three workflows: `keyframe_zimage.json`, `refedit_qwen.json`, `i2v_wan22_4step.json`. Batch-queue all shots of a scene, then **stop the pod** (per-second billing).

### Paid platforms: quick comparison (for hero shots)
| Tool | Price (checked Sep 2026) | ≈ $ per 5 s clip (est.) | Source |
|---|---|---|---|
| **Kling 3.0** | 40 credits per 5 s 1080p (60 with audio). Pro $25.99 first month / $32.56 renewal for 3,000 credits | **~$0.40–0.45** | https://kling.ai/blog/kling-video-3-0-credit-cost-guide, aiarty.com |
| **Hailuo 2.3 (MiniMax API)** | $0.28 (768p/6 s) · $0.49 (1080p/6 s) · Fast $0.19–0.33 | **~$0.25–0.45** | https://platform.minimax.io/docs/guides/pricing-video |
| **Veo 3.1 (Gemini API)** | $0.40/s 720p/1080p (audio incl.) · Fast $0.10–0.12/s · Lite $0.05–0.08/s | $2.00 std · $0.50 Fast · $0.25–0.40 Lite | https://ai.google.dev/gemini-api/docs/pricing |
| **Runway Gen-4** | Standard $15/mo = 625 credits; Gen-4 12 cr/s, Turbo 5 cr/s | ~$1.45 (Gen-4) · ~$0.60 (Turbo) | https://runway.com/pricing |
| **Luma Ray 3.x** | Plus $30/mo = 10k credits; Ray3.2 100 cr/5 s @720p, 400 @1080p | ~$0.30 (720p) · ~$1.20 (1080p) | https://lumalabs.ai/pricing |
| **Higgsfield** | Starter ~$15–19/mo (200–270 credits), Plus $39–59, Ultra $99 (aggregator of Kling/Veo/etc.) | varies by model | https://adsgen.ai/blog/higgsfield-pricing |
| **Pika** | Standard $8/mo, 700 credits | varies by model | https://pika.art/pricing |
| **ElevenLabs** (voice) | Creator $22/mo ≈ 121k characters (one episode ≈ 3.5k chars) | ~$0.60/episode of plan | ElevenLabs pricing |
Commercial rights are generally included on **paid** tiers only (free tiers often watermark or restrict). Check each ToS before use.

**When hybrid makes sense:** use OSS (Wan 2.2) for about 80–90% of shots (dialogue, establishing, slow push-ins) and a paid I2V for **5–10 hero shots per episode** where OSS struggles: complex creature motion, fast action, crowds, physics (ice exploding, the dragon rising). Kling 3.0 or Hailuo 2.3 are the best value (~$0.40/clip). Veo 3.1 standard is the premium choice ($2/clip).

---

## 3. Cost and time per 5-minute episode (all est.)
| Mode | GPU / API $ | Subscriptions (share per episode at 8 eps/mo) | Total $/episode | Human time/episode | Notes |
|---|---|---|---|---|---|
| **All-OSS on rented 4090** | $3–7 (8–9 GPU-h) | storage ~$1 | **≈ $4–10** | **14–20 h** first episodes → **10–12 h** once workflows are saved | Most work goes into curating takes; 4-step Wan is sometimes soft or warpy |
| **Hybrid** (OSS + ~10 hero shots × 3 takes on Kling/Hailuo) | $3–6 GPU + ~$12–15 API | Kling Pro ~$4 | **≈ $20–30** | 10–14 h | **Recommended once the channel shows traction** |
| **All-paid** (Kling or Hailuo for ~140 clips + paid images + ElevenLabs) | $55–70 (Kling/Hailuo) · up to ~$280 on Veo 3.1 standard | image tool + ElevenLabs ~$5 | **≈ $60–90** (Kling/Hailuo) · $200–300 (Veo std) | 8–12 h | Fastest, most consistent motion. Adds up to ~$500–700/mo at 2 eps/week. |
Monthly at 2 episodes/week (8/mo): **OSS ≈ $35–80 · Hybrid ≈ $160–240 · All-paid ≈ $500–720+** (est.).

---

## 4. Folder layout and naming
```
pipeline/episodes/EP-XXX/
  script.md            # logline, twist, tokens, full shot table, clean VO
  shotlist.csv         # shot,tc,dur,type,image_prompt,motion_prompt,vo_line,sfx,status,chosen_take
  NOTES.md             # originality log (what's new in this ep), decisions, disclosure call
  LICENSES.md          # every music/SFX/model used + licence + URL
  refs/                # character & world sheets: EP001_REF_MARA_front.png ...
  keyframes/           # EP001_S014_T02.png   (S=shot, T=take)
  clips/               # EP001_S014_T02_wan22.mp4 (raw I2V)
  clips_up/            # EP001_S014_final_1080p24.mp4 (upscaled + RIFE)
  audio/vo/            # EP001_VO_014.wav, EP001_DLG_MARA_028.wav
  audio/music/         # EP001_MUS_cue03_tension.wav
  audio/sfx/           # EP001_SFX_heartbeat.wav
  subs/                # EP001.en.srt
  edit/                # build scripts, edl, title cards, test frames
  thumbs/              # EP001_THUMB_A.png, _B, _C (1280x720 draft, 3840x2160 final)
  export/              # EP001_v1_1080p.mp4, EP001_trailer_short_9x16.mp4
```
Template: `pipeline/episodes/_TEMPLATE/` (copy it for each new episode).

---

## 5. Step-by-step runbook (one episode)
1. **Pick a premise** from `docs/EPISODE_SLATE.md`, and check the twist-variety tracker.
2. **Script** (LLM draft → human rewrite): 5–15 s hook, 3 acts, twist at ~65–75%, sting in the last 10 s. Aim for ~550–750 spoken words for 4–6 min. Fill `script.md` + `shotlist.csv` (45–60 shots of 4–7 s).
3. **Voice first (CPU box):** render the VO with Kokoro and the dialogue with Chatterbox → `audio/vo/`. Measure line durations, then **set each shot's duration from the audio** (the edit follows the voice).
4. **Animatic (CPU box, optional but recommended):** SD-Turbo placeholders + `build_coldopen_animatic.sh`-style assembly to check pacing before spending GPU money.
5. **Refs (GPU):** character sheets (Qwen-Image / Z-Image) → pick → lock in `refs/`. Optionally train a LoRA for the recurring hero.
6. **Keyframes (GPU):** 3–4 candidates per shot, using the refs → choose → `keyframes/`.
7. **I2V (GPU):** Wan 2.2 14B 4-step, 2–3 takes per shot, motion prompt from the shot table. Paid tool only for flagged hero shots.
8. **Upscale + RIFE (GPU, or CPU overnight):** → `clips_up/` at 1920×1080, 24 fps.
9. **Assemble (CPU box, ffmpeg):** cut to VO timings, crossfades only at scene changes, teal/ember grade (`eq`/`curves` or a LUT), music cues and SFX from the cue sheet, loudness **−14 to −16 LUFS integrated, −1.5 dBTP**.
10. **Subtitles:** faster-whisper word timestamps → script text → `subs/EPXXX.en.srt`.
11. **Thumbnails:** 3 variants via `make_thumbnail.py` → Test & Compare.
12. **QC and compliance checklist** (below) → Waqas uploads manually.

---

## 6. Checklists

### Originality / YPP "inauthentic content" (channel is reviewed as a whole)
- [ ] New world, new named cast and a new twist type (not used in the last 6 uploads)
- [ ] The script was rewritten by a human and it isn't a retelling of a known viral video or story (search the title and premise first)
- [ ] Shots are directed per scene (not the same stock motion prompts every episode); intros and outros vary
- [ ] Narration adds story value (no slideshow with scrolling text)
- [ ] Title, thumbnail and description are specific to the episode, not a fill-in-the-blank template
- [ ] `NOTES.md` logs what's original in this episode
Policy: YouTube renamed "repetitious" to **"inauthentic content"** on 15 Jul 2025. The July 2026 clarification names templated storylines, "characters put in the same situation over and over with the same outcome", AI content with generic templates, and AI "experts" on sensitive topics.
https://support.google.com/youtube/answer/1311392 · https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/

### AI disclosure ("altered or synthetic content" toggle at upload)
- [ ] Clearly fantastical/animated → **No disclosure required** (YouTube's example: "someone riding a unicorn through a fantastical world")
- [ ] **Yes** if any shot is realistic enough to be mistaken for a real person, place or event: photoreal "news" footage, a real city altered, a cloned real person's voice, or a realistic depiction of a major fictional event in a real place
- [ ] Using AI for the script, captions, upscaling or colour doesn't need disclosure
Sources: https://blog.youtube/news-and-events/disclosing-ai-generated-content/ · https://support.google.com/youtube/answer/14328491
Tech-mystery episodes (phones, cities) drift toward realism, so keep them stylised or tick the box.

### Advertiser-friendly
- [ ] No gore, blood, injury detail, self-harm or graphic death; peril is implied or off-screen
- [ ] No profanity in the first 30 s or in titles/thumbnails; thumbnails not shocking or gross
- [ ] Not targeted at kids (audience 16+; "Not made for kids")

### Rights
- [ ] Every model used is commercially licensed (see the table in §2); no XTTS/F5/MusicGen/Piper-ryan-lessac outputs
- [ ] Music/SFX are all CC0, YouTube Audio Library or self-generated with a commercial-OK model, logged in `LICENSES.md`
- [ ] Fonts are OFL

### Upload (manual, by Waqas)
- [ ] Title ≤60 chars, curiosity format; description with a 2-line hook + chapters + "Original story; visuals made with AI-assisted tools"
- [ ] Category **Film & Animation**, English, captions `.srt` uploaded, end screen (next episode + subscribe), add to playlists
- [ ] 3 thumbnails in Test & Compare
- [ ] Cut a 30–50 s vertical cold-open Short linking to the full video

---

## 7. YPP thresholds: what matters for a new channel
- **Now (until 31 Jan 2027):** 1,000 subs **+** 4,000 qualified long-form watch hours in 12 months **or** 10M qualified Shorts views in 90 days. https://support.google.com/youtube/answer/72851
- **From 1 Feb 2027 (new applicants):** 1,000 subs **+ 8,000 qualified watch hours in the last 365 days** **or 20M qualified Shorts views in the last 90 days**. Channels already in YPP aren't affected. The fan-funding/Shopping tier stays at 500 subs + 3,000 h / 3M Shorts views.
  Verified: YouTube Blog https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/ · https://ppc.land/new-youtube-creators-face-8-000-hour-bar-for-ad-revenue-from-february-2027/ (announced 10 Aug 2026)
- **Implication:** a channel starting from 0 in Oct 2026 almost certainly can't reach 4,000 h by 31 Jan 2027, so **plan for 8,000 hours**. Watch time favours longer episodes: move from 4–6 min to **8–12 min** as soon as quality holds (and then mid-rolls at 8+ min). 8,000 h ≈ 96,000 views × 5 min average view duration (est.). Use 9:16 teaser Shorts to feed the long-form videos.
- Pakistan is a YPP-eligible country: https://support.google.com/youtube/answer/7101720

---

## 8. Tested artefacts on this box (paths)
- CPU image test: `pipeline/tests/cpu_imggen/` (`sd_turbo_test.py`, `.log`, PNGs)
- Voice samples + eval: `pipeline/audio/samples/` (`README.md`, `voice_eval.txt`)
- CPU animatic: `pipeline/episodes/EP-001/export/EP001_coldopen_CPU_ANIMATIC_TEST.mp4` (built by `edit/build_coldopen_animatic.sh`)
- Venvs: `/workspace/ai_venvs/{kokoro,imggen,chatterbox}`, models in `/workspace/ai_venvs/models/`, HF cache in `~/.cache/huggingface`
