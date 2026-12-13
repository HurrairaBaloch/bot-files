#!/usr/bin/env bash
# CPU-only animatic test of EP-001 cold open: Ken Burns on placeholder keyframes + Kokoro VO + synth heartbeat + title card + subtitles.
set -e
cd "$(dirname "$0")/.."
PY=/workspace/ai_venvs/kokoro/bin/python
# 1) VO lines (Kokoro bm_lewis)
$PY - <<'PY'
import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
M="/workspace/ai_venvs/models/kokoro/"; k=Kokoro(M+"kokoro-v1.0.onnx", M+"voices-v1.0.bin")
for i,t in enumerate(["The winter had lasted three hundred years.","No one in Hollow Mere remembered the color green."],1):
    s,sr=k.create(t,voice="bm_lewis",speed=0.88,lang="en-gb"); sf.write(f"audio/vo/EP001_VO_{i:02d}.wav",s,sr)
PY
# 2) title card (Pillow)
/workspace/ai_venvs/imggen/bin/python - <<'PY'
import sys; sys.path.insert(0,"/workspace/youtube/cheertoons/rebrand/tools")
import make_brand as mb
from PIL import Image, ImageDraw
W,H=1280,720; bg=Image.new("RGB",(W,H),mb.VOID); ec=mb.eclipse(420); bg.paste(ec,((W-420)//2,40),ec)
d=ImageDraw.Draw(bg); f=mb.var_font("Cinzel",40,600); f2=mb.var_font("Cormorant Garamond",46,500)
for txt,fo,y,c in [("UMBRAFABLE",f,470,mb.EMBER),("She Heard a Heartbeat Under the Frozen Lake",f2,540,mb.MOON)]:
    w=d.textlength(txt,font=fo); d.text(((W-w)/2,y),txt,font=fo,fill=c)
bg.save("edit/EP001_titlecard_cpu.png")
PY
K=keyframes
# 3) Ken Burns clips 24fps 1280x720 (upscale 768x432 -> 2560 for smooth zoom, lanczos)
kb(){ ffmpeg -v error -y -loop 1 -i "$1" -vf "scale=2560:1440:flags=lanczos,zoompan=z='$3':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$(( $2*24 )):s=1280x720:fps=24,format=yuv420p" -t $2 -c:v libx264 -crf 18 "$4"; }
kb $K/EP001_S001_seed12_cpu.png 4 "min(1+0.0025*on,1.25)" clips/c1.mp4
kb $K/EP001_S002_seed12_cpu.png 5 "max(1.25-0.002*on,1.0)" clips/c2.mp4
kb $K/EP001_S003_seed12_cpu.png 5 "min(1+0.004*on,1.5)" clips/c3.mp4
kb edit/EP001_titlecard_cpu.png 4 "min(1+0.0008*on,1.08)" clips/c4.mp4
ffmpeg -v error -y -i clips/c1.mp4 -i clips/c2.mp4 -i clips/c3.mp4 -i clips/c4.mp4 -filter_complex \
 "[0][1]xfade=transition=fade:duration=0.6:offset=3.4[a];[a][2]xfade=transition=fade:duration=0.6:offset=7.8[b];[b][3]xfade=transition=fadeblack:duration=0.8:offset=12.0,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 18 edit/coldopen_video.mp4
# 4) audio: heartbeat (synth), wind (filtered noise), VO placed
ffmpeg -v error -y -f lavfi -i "sine=f=48:d=0.25,afade=t=out:st=0.05:d=0.2,volume=6" -ar 48000 audio/sfx/thump.wav
ffmpeg -v error -y -i audio/sfx/thump.wav -i audio/sfx/thump.wav -i audio/sfx/thump.wav -i audio/sfx/thump.wav \
 -i audio/vo/EP001_VO_01.wav -i audio/vo/EP001_VO_02.wav \
 -f lavfi -t 16 -i "anoisesrc=color=pink:amplitude=0.08:sample_rate=48000" -f lavfi -t 16 -i "sine=f=55:sample_rate=48000" -filter_complex \
 "[0]adelay=200|200[t1];[1]adelay=550|550[t2];[2]adelay=9800|9800[t3];[3]adelay=10150|10150[t4];\
  [4]aresample=48000,adelay=900|900,aecho=0.8:0.5:60:0.2[v1];[5]aresample=48000,adelay=4600|4600,aecho=0.8:0.5:60:0.2[v2];\
  [6]bandpass=f=500:width_type=o:w=2,tremolo=f=0.2:d=0.6,volume=0.6[w];[7]volume=0.05,afade=t=out:st=9.5:d=1[dr];\
  [t1][t2][t3][t4][v1][v2][w][dr]amix=inputs=8:normalize=0:duration=longest,atrim=0:16,afade=t=out:st=14.5:d=1.5,loudnorm=I=-16:TP=-1.5[a]" \
 -map "[a]" -ar 48000 audio/coldopen_mix.wav
# 5) subtitles via faster-whisper
$PY - <<'PY'
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8"); segs,_=m.transcribe("audio/coldopen_mix.wav")
def ts(x): h=int(x//3600); mi=int(x%3600//60); s=x%60; return f"{h:02d}:{mi:02d}:{s:06.3f}".replace(".",",")
with open("subs/EP001_coldopen.en.srt","w") as f:
    for i,s in enumerate(segs,1): f.write(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n\n")
PY
# 6) mux + burn subs
ffmpeg -v error -y -i edit/coldopen_video.mp4 -i audio/coldopen_mix.wav -vf "subtitles=subs/EP001_coldopen.en.srt:force_style='FontName=Inter,FontSize=20,PrimaryColour=&H00F0F0F0,OutlineColour=&H80000000,BorderStyle=1,Outline=2,MarginV=40'" -c:v libx264 -crf 18 -c:a aac -b:a 192k -shortest export/EP001_coldopen_CPU_ANIMATIC_TEST.mp4
echo built
