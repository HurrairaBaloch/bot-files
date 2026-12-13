import time, torch, torchaudio as ta
torch.set_num_threads(8)
from chatterbox.tts import ChatterboxTTS
t=time.time(); m = ChatterboxTTS.from_pretrained(device="cpu"); print("load_s", round(time.time()-t,1), flush=True)
text = open("narration_sample.txt").read().strip()
for name, kw in [("default", dict(exaggeration=0.6, cfg_weight=0.35)),
                 ("ref_kokoro_lewis", dict(audio_prompt_path="kokoro_bm_lewis.wav", exaggeration=0.6, cfg_weight=0.35))]:
    t=time.time(); wav = m.generate(text, **kw); ta.save(f"chatterbox_{name}.wav", wav, m.sr)
    print(name, "audio_s", round(wav.shape[-1]/m.sr,1), "render_s", round(time.time()-t,1), flush=True)
