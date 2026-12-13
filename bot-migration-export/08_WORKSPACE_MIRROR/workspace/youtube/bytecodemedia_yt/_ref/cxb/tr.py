import wave, numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("base.en",device="cpu",compute_type="int8")
for id in ["29napblOuz0","Nxy_UROEkd4"]:
    w=wave.open(id+".wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a)
    with open(id+"_transcript.txt","w") as f:
        for s in segs: f.write(f"[{s.start:6.1f}] {s.text.strip()}\n")
