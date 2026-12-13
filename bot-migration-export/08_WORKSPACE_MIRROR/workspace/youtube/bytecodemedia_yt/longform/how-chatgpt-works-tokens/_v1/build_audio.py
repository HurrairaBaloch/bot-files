import json, wave, numpy as np, subprocess, re
tl=json.load(open("timeline.json")); vm=json.load(open("audio/voice_meta.json")); SR=24000
out=np.zeros(int(tl["total"]*SR)+SR,np.float32)
for f,sc in zip(vm["files"],tl["scenes"]):
    w=wave.open("audio/"+f); x=np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32767
    a=int((sc["start"]+sc["v0"])*SR); out[a:a+len(x)]+=x
out=out[:int(tl["total"]*SR)]
w=wave.open("audio/voice_mix.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype("<i2").tobytes());w.close()
r=subprocess.run(["ffmpeg","-hide_banner","-i","audio/voice_mix.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex("{"):r.rindex("}")+1])
af=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["ffmpeg","-y","-v","error","-i","audio/voice_mix.wav","-af",af,"-ar","48000","audio/final.wav"],check=True);print("ok")
