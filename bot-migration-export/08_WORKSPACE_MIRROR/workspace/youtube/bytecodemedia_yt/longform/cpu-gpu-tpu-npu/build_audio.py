# voice + own synthesized ambient pad + soft UI pops -> 2-pass loudnorm -14 LUFS
import json, wave, subprocess, numpy as np
import render as Rn
SR=48000; tl=Rn.tl; TOTAL=Rn.TOTAL; vm=json.load(open("audio/voice_meta.json"))
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32767; return x,w.getframerate()
N=int(TOTAL*SR)+SR; voice=np.zeros(N,np.float32)
for f,sc in zip(vm["files"],tl):
    x,sr=rd("audio/"+f); x=np.interp(np.arange(int(len(x)*SR/sr))*sr/SR,np.arange(len(x)),x).astype(np.float32)
    a=int((sc["start"]+sc["v0"])*SR); voice[a:a+len(x)]+=x
t=np.arange(N)/SR; pad=np.zeros(N,np.float32)
chords=[[45,52,57,60,64],[41,48,53,57,60],[48,55,60,64,67],[43,50,55,59,62]]  # Am F C G
L=8.0
for ci in range(int(TOTAL/L)+2):
    notes=chords[ci%4]; s0=int(ci*L*SR); s1=min(N,int((ci+1)*L*SR+2*SR))
    if s0>=N: break
    tt=np.arange(s1-s0)/SR; env=np.minimum(1,tt/2.5)*np.minimum(1,np.maximum(0,(L+2-tt)/2.5))
    for k,m in enumerate(notes):
        fq=440*2**((m-69)/12)
        for det in (-0.15,0.15): pad[s0:s1]+=(np.sin(2*np.pi*(fq+det)*tt+k)*env*(0.5 if k<2 else 0.3)).astype(np.float32)
for _ in range(2):
    c=np.concatenate([[0],np.cumsum(pad.astype(np.float64))]);k=40;pad=((c[k:]-c[:-k])/k).astype(np.float32);pad=np.concatenate([pad,np.zeros(k-1,np.float32)])
pad/=np.abs(pad).max()
pops=np.zeros(N,np.float32)
def pop(ts,fq=880,amp=0.22,dur=0.09):
    a=int(ts*SR); n=int(dur*SR); tt=np.arange(n)/SR
    b=(np.sin(2*np.pi*fq*tt*(1+0.5*np.exp(-tt*40)))*np.exp(-tt*45)*amp).astype(np.float32)
    m=max(0,min(n,N-a)); pops[a:a+m]+=b[:m]
for k,w in enumerate(["CPU,","GPU,","TPU,","NPU."]):
    ts=Rn.C(0,w) if k!=1 else (Rn.C(0,"CPU,")+Rn.C(0,"TPU,"))/2
    pop(ts,640+120*k,0.2)
for k in range(4): pop(Rn.FILLT[k],900,0.2,0.12)
for i in range(1,len(tl)): pop(tl[i]["start"]+0.05,520,0.2,0.14)
win=int(0.3*SR); cs=np.concatenate([[0],np.cumsum(voice.astype(np.float64)**2)]); idx=np.clip(np.arange(N)+win//2,0,N); idx0=np.clip(np.arange(N)-win//2,0,N)
env=np.sqrt(np.maximum(0,(cs[idx]-cs[idx0])/win)).astype(np.float32); duck=1-0.35*np.clip(env/0.08,0,1)
mix=voice+pad*0.05*duck+pops
fo=int(2.5*SR); mix[int(TOTAL*SR)-fo:int(TOTAL*SR)]*=np.linspace(1,0,fo)
mix=mix[:int(TOTAL*SR)]
w=wave.open("audio/mix_raw.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes());w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i","audio/mix_raw.wav","-af","alimiter=limit=0.35:level=false:attack=3:release=60","-ar","48000","audio/mix_lim.wav"],check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i","audio/mix_lim.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex("{"):r.rindex("}")+1]); print("pass1",m["input_i"],m["input_tp"])
af=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["ffmpeg","-y","-v","error","-i","audio/mix_lim.wav","-af",af,"-ar","48000","audio/final.wav"],check=True);print("ok")
