import subprocess,numpy as np,json,re,difflib
from faster_whisper import WhisperModel
M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
n=lambda w: re.sub(r"[^a-z0-9]","",w.lower())
out=[]
for m in json.load(open("audio/sent_meta.json")):
    raw=subprocess.run(["ffmpeg","-v","error","-i","audio/sent/"+m["file"],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a=np.concatenate([np.zeros(8000,np.float32),np.frombuffer(raw,np.float32),np.zeros(8000,np.float32)])
    segs,_=M.transcribe(a,language='en',beam_size=5,initial_prompt=m["text"])
    tx=" ".join(s.text.strip() for s in segs)
    r=difflib.SequenceMatcher(None,[n(x) for x in m["text"].split()],[n(x) for x in tx.split()]).ratio()
    out.append(f"{r:.2f} {m['file']} | {tx}")
open("voice_check.txt","w").write("\n".join(out))
