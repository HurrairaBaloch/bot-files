from pathlib import Path
import subprocess as sp,json,hashlib,re,sys,shutil
from PIL import Image,ImageDraw
Q=Path('/workspace/youtube/bytecodemedia_yt/shorts_queue');num=sys.argv[1];d=next(Q.glob(num+'-*'));o=d/'out';e=d/'evidence';v=str(d/'reel.mp4')
def run(args):
 p=sp.run(args,capture_output=True,text=True);assert p.returncode==0,p.stderr;return p.stdout,p.stderr
h=hashlib.sha256((d/'reel.mp4').read_bytes()).hexdigest();probe=json.loads((e/'ffprobe.json').read_text());dur=float(probe['streams'][0]['duration']);p=json.loads((d/'work/props.json').read_text());hold=json.loads((e/'official_holds.json').read_text());bounds=json.loads((e/'caption_bounds.json').read_text())
# Frames every second and reviewer timestamp regions; complete contact sheets.
fr=d/'frames';fr.mkdir(exist_ok=True)
times=sorted(set([0,1,2,3,5,6,8,9,10,13,16,17,19,20,21,22,23,25,28,29,31,33,round(float(probe["streams"][0]["duration"])-0.05,2)]+[round(float(b['at'])+0.9,2) for b in p['blocks']+p['motions'] if b['at']>=0]))
ims=[]
for t in times:
 fn=fr/f'rev2_{t:g}s.png';run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',v,'-frames:v','1',str(fn)])
 im=Image.open(fn).convert('RGB');im.thumbnail((216,384));canvas=Image.new('RGB',(216,408),'#222222');canvas.paste(im,(0,24));ImageDraw.Draw(canvas).text((8,5),f'{num} t={t:g}s',fill='white');ims.append(canvas)
cols=6;sheet=Image.new('RGB',(cols*216,((len(ims)+cols-1)//cols)*408),'#222222')
for i,im in enumerate(ims):sheet.paste(im,((i%cols)*216,(i//cols)*408))
sheet.save(fr/'rev2_contact_sheet.jpg')
f0=Image.open(fr/'rev2_0s.png');f0.save(d/'cover.png');f0.save(o/'cover.png');f0.resize((180,320)).save(fr/'feed_180.png')
prev=next(Q.glob(str(int(num)-1)+'-*'));a=Image.open(prev/'cover.png').resize((180,320));b=f0.resize((180,320));c=Image.new('RGB',(360,344),'#222222');c.paste(a,(0,24));c.paste(b,(180,24));dr=ImageDraw.Draw(c);dr.text((8,5),f'#{int(num)-1} previous',fill='white');dr.text((188,5),f'#{num} rev2',fill='white');c.save(fr/f'compare_180_vs_{int(num)-1}.png')
# Captions, updated transcript + full word timing evidence.
w=json.loads((d/'work/words.json').read_text());(e/'words.json').write_text(json.dumps(w,indent=2));sc=json.loads((d/'script.json').read_text());(d/'transcript.txt').write_text('\n'.join(s['text'] for s in sc)+'\n')
def ts(t):
 ms=round(t*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
cur=[];chunks=[]
for word in w['words']:
 if cur and word[0]-cur[-1][1]>.35:chunks.append(cur);cur=[]
 cur.append(word)
 if word[2][-1] in '.?!' or len(cur)>=6:chunks.append(cur);cur=[]
if cur:chunks.append(cur)
(d/'captions.srt').write_text(''.join(f'{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n'+ ' '.join(x[2] for x in c)+'\n\n' for i,c in enumerate(chunks)))
for dest in [d/'sha256.txt',o/'sha256.txt']:dest.write_text(h+'  reel.mp4\n')
m=json.loads((d/'meta.json').read_text());m.update(sha256=h,duration_s=dur,revision=2,status='review',yt_metadata_review='PENDING tech expert, revised hash',engine='/workspace/scratch/revise72_73/engine');
if num=='72':m['theme']='network-teal, terminal near-black #091018'
(d/'meta.json').write_text(json.dumps(m,indent=2)+'\n')
checks={'sha256':h,'runtime_s':dur,'resolution':f"{probe['streams'][0]['width']}x{probe['streams'][0]['height']}",'fps':probe['streams'][0]['r_frame_rate'],'official_holds':hold,'caption_bounds':bounds,'word_match':w['match'],'blackdetect_events':re.findall(r'black_start:[^\n]+',(e/'blackdetect.txt').read_text()),'loudness_summary':(e/'ebur128.txt').read_text().split('Summary:')[-1]}
(e/'rev2_qc.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks,indent=2))
