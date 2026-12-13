import sys
from faster_whisper import WhisperModel
m=WhisperModel("base.en",compute_type="int8")
for f in sys.argv[1:]:
    segs,_=m.transcribe(f)
    with open(f.replace('.mp4','.txt'),'w') as o:
        for s in segs: o.write(f"[{s.start:6.1f}] {s.text.strip()}\n")
    print("done",f,flush=True)
