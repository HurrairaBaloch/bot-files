import time, soundfile as sf
from kokoro_onnx import Kokoro
M="/workspace/ai_venvs/models/kokoro/"
k=Kokoro(M+"kokoro-v1.0.onnx", M+"voices-v1.0.bin")
text=open("narration_sample.txt").read().strip()
print("voices:", [v for v in k.get_voices() if v[:2] in ("am","bm","af","bf")])
for v,sp in [("bm_george",0.92),("bm_fable",0.92),("am_fenrir",0.92),("am_michael",0.92),("bm_lewis",0.9),("af_heart",0.95),("bf_emma",0.95)]:
    t=time.time(); s,sr=k.create(text, voice=v, speed=sp, lang="en-us" if v.startswith("a") else "en-gb")
    sf.write(f"kokoro_{v}.wav", s, sr); print(v, "audio_s", round(len(s)/sr,1), "render_s", round(time.time()-t,1), flush=True)
# a blended "deep narrator" voice
import numpy as np
blend = 0.6*k.get_voice_style("bm_george") + 0.4*k.get_voice_style("am_fenrir")
t=time.time(); s,sr=k.create(text, voice=blend, speed=0.9, lang="en-gb"); sf.write("kokoro_blend_george_fenrir.wav", s, sr); print("blend", round(len(s)/sr,1), round(time.time()-t,1))
