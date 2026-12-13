# Narrator voice samples: same ~20 s dark-fantasy passage (EP-001 cold open) · rendered 2026-09-26 on the CPU box

Text: `narration_sample.txt`. All files are here in `pipeline/audio/samples/`.

| File | Engine / voice | Licence (commercial?) | CPU render (8 vCPU) | Median pitch | Pitch range (st) | Notes |
|---|---|---|---|---|---|---|
| **kokoro_bm_lewis.wav** | Kokoro-82M v1.0, British male "Lewis", speed 0.9 | **Apache-2.0 ✅** | 2.9 s for 21 s audio (~7× realtime) | 89 Hz (deepest) | 3.6 | **Recommended narrator.** Deep, calm "fantasy-film" register, clearest transcription. |
| kokoro_am_michael.wav | Kokoro, US male "Michael" | Apache-2.0 ✅ | 3.0 s / 22 s | 115 Hz | 3.6 | Warm US narrator, the alternative if a US accent tests better with US viewers |
| kokoro_bm_fable.wav | Kokoro, British male "Fable" | Apache-2.0 ✅ | 2.4 s / 17 s | 108 Hz | 4.8 (most expressive) | Livelier storyteller, a bit faster |
| kokoro_bm_george.wav / kokoro_am_fenrir.wav / kokoro_blend_george_fenrir.wav | Kokoro | Apache-2.0 ✅ | ~3 s | 133–141 Hz | 3.3–4.4 | Mid-register options (the blend = 60 % George + 40 % Fenrir style vector) |
| kokoro_af_heart.wav / kokoro_bf_emma.wav | Kokoro female | Apache-2.0 ✅ | ~2.5 s | 180–200 Hz | 2.2–2.7 | Candidates for Mara's lines |
| **chatterbox_ref_kokoro_lewis.wav** | Chatterbox (Resemble AI), zero-shot conditioned on the Kokoro Lewis clip, exaggeration 0.6 | **MIT ✅** (output carries an inaudible PerTh watermark by default) | 43.5 s for 19 s audio (~0.44× realtime) | 119 Hz | 4.0 | More emotional/dynamic delivery. Best for **character dialogue and big emotional lines**. |
| chatterbox_default.wav | Chatterbox built-in voice | MIT ✅ | 42.6 s / 15 s | 157 Hz | 4.7 | Expressive but a generic voice |
| kokoro_bm_lewis_with_bed_DEMO.wav | Lewis + light echo + synthetic drone/wind bed, loudnorm −16 LUFS | — | ffmpeg | — | — | Rough idea of the final "cinematic" feel |
| piper_amy.wav / piper_ryan.wav / piper_lessac.wav / piper_joe.wav | Piper (installed earlier) | ⚠️ **per-voice**: ryan = dataset **CC BY-NC-SA 4.0 (non-commercial)**; lessac = Blizzard-2013 dataset licence (research); amy = mimic3 dataset, fine-tuned *from lessac*; joe = CC0 dataset (fine-tuned from lessac) | ~1.5 s each | 95–201 Hz | 1.9–4.6 | Noticeably flatter and more robotic. **Don't use ryan/lessac/amy on a monetized channel.** |

The metrics come from `eval_voices.py` → `voice_eval.txt` (pyin pitch + faster-whisper small.en WER; WER was ≤ 0.1 for almost every file, so all are intelligible).
**Caveat: I can't listen to audio.** "Most cinematic" is based on pitch depth, prosody variation, clarity and each model's reputation. **Waqas should listen and pick by ear.**

**Recommendation:** Kokoro `bm_lewis` (or `am_michael` for a US voice) as the narrator. It's fast enough to regenerate whole episodes on this CPU box in under a minute. Use Chatterbox for character lines where emotion matters. Both are licensed for commercial use.
Sources: Kokoro Apache-2.0 https://huggingface.co/hexgrad/Kokoro-82M · Chatterbox MIT + PerTh watermark https://github.com/resemble-ai/chatterbox · Piper voice cards https://huggingface.co/rhasspy/piper-voices
