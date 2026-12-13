import glob,json,os,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
for f in sorted(glob.glob("*.mp4")):
    b=os.path.splitext(f)[0]
    w_=wave.open(f"audio/{b}.wav");a=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768
    segs,info=m.transcribe(a,word_timestamps=True,vad_filter=False)
    out=[];words=[]
    for s in segs:
        out.append({"start":s.start,"end":s.end,"text":s.text.strip()})
        words+= [{"s":w.start,"e":w.end,"w":w.word} for w in (s.words or [])]
    json.dump({"segments":out,"words":words},open(f"transcripts/{b}.json","w"),indent=1)
    with open(f"transcripts/{b}.txt","w") as t:
        for s in out: t.write(f"[{s['start']:6.2f}-{s['end']:6.2f}] {s['text']}\n")
    print(b,len(words),flush=True)
