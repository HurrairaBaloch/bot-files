from faster_whisper import WhisperModel
from pathlib import Path
import json, time, wave, numpy as np

BASE = Path("/workspace/research/channel_study_2026-11-11")
VIDEOS = [
    "ig_DfMYnLZyQOE","ig_Dfhb_pOynzZ","ig_DfehgUPvc5a","ig_DfUSgLdyC2L",
    "ig_DfPWAoNS0AL","ig_DfKH360zRG4","ig_DfEpwT9SRHe","ig_DfIHU6NT8jj",
    "ig_DfCb3XDSo8J","ig_DfkN13cNOZ2",
]

def load_wav(path):
    with wave.open(str(path)) as w:
        assert w.getnchannels()==1 and w.getsampwidth()==2
        sr=w.getframerate()
        audio=np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768.0
    return audio, sr

print("loading model small (cached)...")
model = WhisperModel("small", device="cpu", compute_type="int8")
for vid in VIDEOS:
    out = BASE/"transcripts"/f"{vid}.json"
    txt = BASE/"transcripts"/f"{vid}.txt"
    if out.exists() and out.stat().st_size > 20:
        print("skip", vid)
        continue
    audio, sr = load_wav(BASE/"audio"/f"{vid}.wav")
    t0=time.time()
    segments, info = model.transcribe(audio, language="en", vad_filter=True, beam_size=5)
    segs=[]
    lines=[]
    for s in segments:
        segs.append({"start":round(s.start,2),"end":round(s.end,2),"text":s.text.strip()})
        lines.append(f"[{s.start:6.2f}–{s.end:6.2f}] {s.text.strip()}")
    out.write_text(json.dumps({"language":info.language,"prob":info.language_probability,"duration":info.duration,"segments":segs}, indent=2))
    txt.write_text("\n".join(lines)+"\n")
    words=sum(len(s["text"].split()) for s in segs)
    spoken=sum(s["end"]-s["start"] for s in segs)
    print(f"{vid}: segs={len(segs)} words={words} spoken={spoken:.1f}s wps={words/spoken if spoken else 0:.2f} elapsed={time.time()-t0:.1f}s")
print("done")
