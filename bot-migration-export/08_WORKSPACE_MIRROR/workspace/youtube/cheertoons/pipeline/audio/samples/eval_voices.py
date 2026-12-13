import glob, re, numpy as np, librosa
from faster_whisper import WhisperModel
ref = re.sub(r"[^a-z ]","",open("narration_sample.txt").read().lower()).split()
m = WhisperModel("small.en", device="cpu", compute_type="int8")
def wer(h):
    h = re.sub(r"[^a-z ]","",h.lower()).split()
    d = np.zeros((len(ref)+1,len(h)+1),int); d[:,0]=range(len(ref)+1); d[0,:]=range(len(h)+1)
    for i in range(1,len(ref)+1):
        for j in range(1,len(h)+1):
            d[i,j]=min(d[i-1,j]+1,d[i,j-1]+1,d[i-1,j-1]+(ref[i-1]!=h[j-1]))
    return d[-1,-1]/len(ref)
print(f"{'file':34s} dur  sr    F0med  F0std(st)  WER")
for f in sorted(glob.glob("*.wav")):
    y, sr = librosa.load(f, sr=None)
    f0, vf, _ = librosa.pyin(y, fmin=60, fmax=400, sr=sr)
    f0 = f0[~np.isnan(f0)]
    st = 12*np.log2(f0/np.median(f0))
    segs,_ = m.transcribe(f, beam_size=5); txt=" ".join(s.text for s in segs)
    print(f"{f:34s} {len(y)/sr:4.1f} {sr:5d} {np.median(f0):6.0f}  {np.std(st):6.2f}   {wer(txt):.2f}")
