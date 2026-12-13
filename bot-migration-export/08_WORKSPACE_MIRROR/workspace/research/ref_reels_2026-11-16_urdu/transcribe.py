import sys, json, glob
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in sorted(glob.glob("2[6-9]_*.pcm")):
    name=f[:-4]
    import numpy as np
    a=np.frombuffer(open(f,"rb").read(),np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="hi", task="transcribe", vad_filter=True)
    segs=list(segs)
    with open(f"{name}.transcript.txt","w") as o:
        o.write(f"lang={info.language} p={info.language_probability:.2f}\n")
        for s in segs: o.write(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}\n")
    print(name, info.language, flush=True)
