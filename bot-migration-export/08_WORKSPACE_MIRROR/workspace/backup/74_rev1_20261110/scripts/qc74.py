from pathlib import Path
import subprocess as sp,json,hashlib,re,sys,shutil
from PIL import Image,ImageDraw,ImageFont
import numpy as np
Q=Path('/workspace/youtube/bytecodemedia_yt/shorts_queue');d=Q/'74-remotion-design-patterns-plain-english';o=d/'out';e=d/'evidence';fr=d/'frames'
v=str(d/'reel.mp4');h=hashlib.sha256(Path(v).read_bytes()).hexdigest()
def run(a):
    p=sp.run(a,capture_output=True,text=True);assert p.returncode==0,p.stderr[-800:];return p.stdout,p.stderr
probe=json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',v])[0]);(e/'ffprobe.json').write_text(json.dumps(probe,indent=2))
vs=[s for s in probe['streams'] if s['codec_type']=='video'][0];vd=float(vs['duration'])
P=json.loads((d/'work/props.json').read_text())
for name,filt,typ in [('ebur128','ebur128=peak=true','-af'),('blackdetect','blackdetect=d=0.5:pix_th=0.10','-vf'),('freezedetect','freezedetect=n=0.003:d=2','-vf'),('official_holds','crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=768:lo=320:frac=0.33,showinfo','-vf'),('scene_cuts','select=gt(scene\\,0.3),showinfo','-vf')]:
    _,err=run(['ffmpeg','-hide_banner','-nostats','-i',v,typ,filt,'-f','null','-']);(e/(name+'.txt')).write_text(err)
ht=(e/'official_holds.txt').read_text();pts=[float(x) for x in re.findall(r'pts_time:([\d.]+)',ht)];gaps=[(b-a,a) for a,b in zip(pts,pts[1:])]+[(vd-pts[-1],pts[-1])];mx,at=max(gaps)
hold={'filter':'crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=64*12:lo=64*5:frac=0.33','max_hold_s':round(mx,3),'from_s':at,'pass':mx<=3}
summ=(e/'ebur128.txt').read_text().split('Summary:')[-1];I=float(re.search(r'I:\s+(-?[\d.]+) LUFS',summ).group(1));TP=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',summ).group(1))
# R2 layout-change gate: 1 fps, 108x192 gray, caption/chrome band (y<480 full-res => rows<48) masked
raw,_=sp.run(['ffmpeg','-v','error','-i',v,'-vf','fps=1,scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout,None
F=np.frombuffer(raw,np.uint8).reshape(-1,192,108).astype(np.int16)[:,48:,:]
ch=[float(np.mean(np.abs(F[i+1]-F[i])>30)) for i in range(len(F)-1)]
beats=[i+1 for i,c in enumerate(ch) if c>0.06]
secs=len(F);rate=round(10*len(beats)/secs,2)
bt=[0]+beats+[secs];maxgap=max(b-a for a,b in zip(bt,bt[1:]))
lay=[{'id':b['id'],'layout':b['layout'],'t':round(b['t'],2),'len_s':round((P['beats'][i+1]['t'] if i+1<len(P['beats']) else P['dur'])-b['t'],2)} for i,b in enumerate(P['beats'])]
r2={'method':'1fps 108x192 gray, rows<48 (y<480 caption+chrome band) masked; beat = step with >6% px changed by >30 levels','beats_per_10s':rate,'beat_secs':beats,'max_window_without_beat_s':maxgap,'pct_changed_per_step':[round(100*c,1) for c in ch],
    'declared_layouts':lay,'n_beats':len(lay),'max_layout_s':max(x['len_s'] for x in lay),'min_layout_s':min(x['len_s'] for x in lay),'end_card_s':1.8,
    'pass':rate>=3.0 and maxgap<=5 and max(x['len_s'] for x in lay)<=4.0 and 10<=len(lay)<=16}
(e/'beats.txt').write_text(json.dumps(r2,indent=1))
# safe area: bright (luma>120) pixels outside x40-940 / y285-1635 at 10 fps (glow halo tolerated <=150px/frame)
ff=sp.Popen(['ffmpeg','-loglevel','error','-i',v,'-vf','fps=10,format=gray','-f','rawvideo','-'],stdout=sp.PIPE);N=1920*1080;viol=[];k=0;bx=[9999,9999,0,0]
while True:
    b=ff.stdout.read(N)
    if not b:break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080);m=f>120;out=m.copy();out[285:1636,40:941]=False;n=int(out.sum())
    ys,xs=np.where(m)
    if len(ys):bx=[min(bx[0],int(xs.min())),min(bx[1],int(ys.min())),max(bx[2],int(xs.max())),max(bx[3],int(ys.max()))]
    if n>150:viol.append((round(k/10,1),n))
    k+=1
ff.wait()
safe={'method':'10fps, luma>120 pixels outside x40-940,y285-1635; frame flagged if >150 px','frames':k,'flagged':viol[:40],'n_flagged':len(viol),'bright_bbox_xyxy':bx,'pass':len(viol)==0}
(e/'safe_area.json').write_text(json.dumps(safe,indent=1))
# frames: every second + frame 0, contact sheet
fr.mkdir(exist_ok=True)
times=[0]+[x+0.5 for x in range(int(vd))]+[round(vd-0.05,2)]
for t in times:run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',v,'-frames:v','1',str(fr/f'f_{t:g}s.png')])
font=ImageFont.truetype('/workspace/scratch/yt_shorts_engine/public/Inter.ttf',20)
ims=[]
for t in times:
    im=Image.open(fr/f'f_{t:g}s.png').convert('RGB').resize((216,384));c=Image.new('RGB',(216,410),'#222');c.paste(im,(0,26));ImageDraw.Draw(c).text((6,3),f'#74 t={t:g}s',fill='white',font=font);ims.append(c)
cols=8;sh=Image.new('RGB',(cols*216,((len(ims)+cols-1)//cols)*410),'#222')
for i,im in enumerate(ims):sh.paste(im,((i%cols)*216,(i//cols)*410))
sh.save(fr/'contact_sheet_1fps.jpg',quality=85)
f0=Image.open(fr/'f_0s.png').convert('RGB');f0.save(d/'cover.png');f0.save(o/'cover.png');f0.resize((180,320),Image.LANCZOS).save(fr/'feed_180.png')
c=Image.new('RGB',(560,356),'#181818');dr=ImageDraw.Draw(c)
for i,(lab,p) in enumerate([('#72 (terminal)',Q/'72-remotion-ssh-public-key-login/cover.png'),('#73 prev (quiz)',Q/'73-remotion-json-vs-jsonl/cover.png'),('#74 (split)',d/'cover.png')]):
    c.paste(Image.open(p).convert('RGB').resize((180,320),Image.LANCZOS),(i*190,32));dr.text((i*190+4,6),lab,fill='white',font=font)
c.save(fr/'compare_180_vs_73.png')
def ah(im):
    a=np.asarray(im.convert('L').resize((16,16)));return a>a.mean()
sim={'method':'16x16 avg-hash Hamming (0=identical, 256 max); descriptive only','vs_73':int(np.sum(ah(f0)!=ah(Image.open(Q/'73-remotion-json-vs-jsonl/cover.png')))),'vs_72':int(np.sum(ah(f0)!=ah(Image.open(Q/'72-remotion-ssh-public-key-login/cover.png')))),
     'mean_luma_frame0':round(float(np.asarray(f0.convert('L')).mean()),1),'mean_luma_73':round(float(np.asarray(Image.open(Q/'73-remotion-json-vs-jsonl/cover.png').convert('L')).mean()),1)}
(e/'frame0_similarity.json').write_text(json.dumps(sim,indent=1))
res={'sha256':h,'video_s':vd,'container_s':float(probe['format']['duration']),'res':f"{vs['width']}x{vs['height']}",'fps':vs['r_frame_rate'],'loudness_I_LUFS':I,'true_peak_dBFS':TP,'official_holds':hold,'R2':{k:r2[k] for k in ('beats_per_10s','max_window_without_beat_s','n_beats','max_layout_s','min_layout_s','pass')},'safe_area':{k:safe[k] for k in ('n_flagged','bright_bbox_xyxy','pass')},'blackdetect':re.findall(r'black_start:[^\n]+',(e/'blackdetect.txt').read_text()),'freeze':re.findall(r'freeze_(?:start|duration): [\d.]+',(e/'freezedetect.txt').read_text()),'frame0':sim}
(e/'qc.json').write_text(json.dumps(res,indent=1));print(json.dumps(res,indent=1))
