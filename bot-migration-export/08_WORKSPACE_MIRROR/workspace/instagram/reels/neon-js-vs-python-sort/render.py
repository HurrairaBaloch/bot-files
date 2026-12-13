import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-js-vs-python-sort'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; JS=P['yellow']; PY=P['cyan']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def numrow(f,t,t0,vals,cols,y,w=200,h=150,sz=80,gap=240,quote=False):
    for i,(v,c) in enumerate(zip(vals,cols)):
        lbl=f'"{v}"' if quote else str(v)
        pop(f,tile(w,h,c,lbl,sz),CX-gap+i*gap,y,t,t0+i*0.25,0.4)
def hook(f,t,D):
    caption(f,['JS','vs','PYTHON','sort'],0,JS,t)
    pop(f,tile(200,160,JS,'JS',80),CX-340,560,t,0,0.45,start=0.85)
    pop(f,text_img('SORT BUG','anton',130,P['white']),CX+110,560,t,0,0.45,start=0.85)
    pop(f,terminal_card(510,420,P['red'],'node'),CX-265,920,t,0,0.4,start=1.0)
    pop(f,terminal_card(510,420,PY,'python3'),CX+265,920,t,0,0.4,start=1.0)
    mono(f,'[1,10,2].sort()',40,870,38,P['white']); mono(f,'[1, 10, 2]',50,990,64,P['red'],True)
    mono(f,'sorted([1,10,2])',560,870,36,P['white']); mono(f,'[1, 2, 10]',575,990,64,P['green'],True)
    pop(f,tile(480,150,P['red'],'NOT SORTED!',62),CX-265+shake(t,1.5,3.0),1250,t,1.5,0.4)
    pop(f,tile(480,150,P['green'],'SORTED',66),CX+265,1250,t,2.3,0.4)
    pop(f,tile(900,150,P['violet'],'SAME LIST, 2 ANSWERS',66),CX,1480,t,3.6,0.45)
def tryit(f,t,D):
    caption(f,['Browser','CONSOLE','says'],1,JS,t)
    pop(f,terminal_card(980,560,JS,'browser console'),CX,880,t,0,0.4,start=0.9)
    type_text(f,'> [1, 10, 2].sort()',80,660,t,0.2,30,'mono',52,P['white'])
    type_text(f,'< [1, 10, 2]',80,750,t,1.2,30,'mono',60,P['red'])
    type_text(f,'> [5, 25, 100].sort()',80,880,t,2.4,30,'mono',52,P['white'])
    type_text(f,'< [100, 25, 5]',80,970,t,3.4,30,'mono',60,P['red'])
    pop(f,tile(560,140,P['red'],'STILL 1, 10, 2',60),CX-150,1290,t,0.05,0.4)
    pop(f,tile(330,120,P['orange'],'SAME BUG',52),CX+330,1290,t,1.4,0.4,fade=max(0,min(1,(6.2-t)/0.3)))
    pop(f,text_img('WHY?','anton',130,P['yellow']),CX+330,1290,t,6.3,0.4)
    pop(f,tile(900,160,P['orange'],'BACKWARDS: 100, 25, 5',62),CX+shake(t,4.6,5.4,12),1480,t,4.2,0.45)
def analogy(f,t,D):
    caption(f,['Like','HOUSE','numbers'],1,P['pink'],t)
    pop(f,text_img('sorted like WORDS','mont',64,P['white']),CX,600,t,0,0.4)
    pop(f,tile(420,260,P['pink'],'10',130,sub='house'),CX-240,860,t,0.05,0.45)
    draw_line(f,[(CX-20,860),(CX+20,860)],t,1.2,0.3,P['white'])
    pop(f,tile(420,260,P['lime'],'2',130,sub='house'),CX+240,860,t,0.6,0.45)
    pop(f,tile(700,110,P['orange'],'TEXT ORDER: 10, THEN 2',52),CX,1080,t,2.6,0.4)
    pop(f,chip(1,P['white'],110),CX-240,1250,t,4.6,0.4); pop(f,text_img('<','anton',120,P['white']),CX,1250,t,4.9,0.3); pop(f,chip(2,P['white'],110),CX+240,1250,t,5.1,0.4)
    pop(f,tile(860,150,P['violet'],'FIRST CHARACTER WINS',64),CX,1470,t,5.8,0.45)
def diagram(f,t,D):
    caption(f,['How','SORT','decides'],1,JS,t)
    pop(f,chip(1,P['white'],90),80,620,t,0.0,0.35)
    numrow(f,t,0.2,[1,10,2],[P['yellow']]*3,620,w=190,h=130,sz=70,gap=230)
    numrow(f,t,1.6,[1,10,2],[P['pink']]*3,800,w=190,h=130,sz=56,gap=230,quote=True)
    for i in range(3): draw_line(f,[(CX-230+i*230,690),(CX-230+i*230,735)],t,1.2+i*0.15,0.3,P['pink'])
    pop(f,tile(600,90,P['pink'],'NUMBERS BECOME TEXT',44),CX,915,t,2.8,0.4)
    pop(f,chip(2,P['white'],90),80,1050,t,4.4,0.35)
    pop(f,tile(330,170,P['pink'],'"10"',64,sub='starts with 1'),CX-150,1050,t,4.6,0.4) if t<8.2 else pop(f,tile(330,170,P['red'],'"10"',64,sub='goes first'),CX-150,1050,t,8.2,0.4,start=0.8)
    pop(f,text_img('<','anton',110,P['white']),CX+40,1050,t,5.4,0.3)
    pop(f,tile(330,170,P['pink'],'"2"',64,sub='starts with 2'),CX+230,1050,t,5.0,0.4)
    pop(f,tile(560,120,P['red'],'JS: [1, 10, 2]',60),CX+60+shake(t,7.6,9.2,12),1225,t,6.6,0.4)
    pop(f,chip(3,P['white'],90),80,1390,t,9.6,0.35)
    numrow(f,t,9.8,[1,2,10],[P['cyan']]*3,1390,w=190,h=130,sz=70,gap=230) if t<13.0 else numrow(f,t,13.0,[1,2,10],[P['green']]*3,1390,w=190,h=130,sz=70,gap=230)
    pop(f,tile(700,120,P['green'],'PYTHON: REAL NUMBERS',56),CX,1565,t,11.4,0.4) if t<14.6 else pop(f,tile(700,120,P['green'],'PYTHON: 1 < 2 < 10',56),CX,1565,t,14.6,0.4,start=0.8)
def fix(f,t,D):
    caption(f,['Pass','a','COMPARE','function'],2,P['lime'],t)
    pop(f,terminal_card(980,470,P['lime'],'browser console'),CX,820,t,0,0.45,start=0.9)
    type_text(f,'> [1, 10, 2].sort(',80,660,t,0.2,30,'mono',52,P['white'])
    type_text(f,'    (a, b) => a - b)',80,745,t,1.0,30,'mono',52,P['lime'])
    type_text(f,'< [1, 2, 10]',80,860,t,3.4,30,'mono',64,P['green'])
    pop(f,tile(330,110,P['green'],'SORTED!',56),CX+260,880,t,4.5,0.4)
    pop(f,tile(300,130,JS,'JS FIX',64),CX,1440,t,0.05,0.4,fade=max(0,min(1,(5.5-t)/0.3))) if t<3.0 else pop(f,tile(560,130,JS,'NUMBER ORDER',64),CX,1440,t,3.0,0.4,start=0.8,fade=max(0,min(1,(5.5-t)/0.3)))
    pop(f,text_img('just like sorted()','mono',56,P['cyan']),CX,1610,t,6.8,0.4)
    pop(f,tile(860,150,P['cyan'],'a - b < 0  ->  a FIRST',58),CX,1170,t,1.6,0.45)
    pop(f,tile(820,170,P['green'],'MATCHES PYTHON',76),CX,1440,t,5.6,0.45)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,JS,t)
    for i,(txt,c,n) in enumerate([('JS SORTS AS TEXT',JS,'1'),('PYTHON SORTS NUMBERS',PY,'2'),('PASS (a, b) => a - b',P['lime'],'3')]):
        y=660+i*240; t0=0.2+i*1.4
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',780,80,64),r=100),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],130),95,y,t,t0+0.15,0.4)
    pop(f,tile(340,150,JS,'JS vs PY',64),CX,1450,t,4.6,0.4)
    pop(f,text_img('[1, 2, 10]','mono',80,P['green']),CX,1620,t,5.6,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'diagram':diagram,'fix':fix,'recap':recap}
XF=0.3
def render(i):
    gt=i/FPS; f=Image.new('RGBA',(W*S,H*S),(0,0,0,255))
    for sid,(s0,dur) in starts.items():
        lt=gt-s0
        if 0<=lt<dur+(XF if sid!='recap' else 0):
            lay=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); neon.NO_CAPTION[0]=lt>dur; SC[sid](lay,lt,dur); neon.NO_CAPTION[0]=False
            if lt>dur: fade=max(0,1-(lt-dur)/XF); lay.putalpha(lay.getchannel('A').point(lambda a:int(a*fade)))
            f.alpha_composite(lay)
    return finish(f).tobytes()
if __name__=='__main__':
    if len(sys.argv)>1:
        for s in sys.argv[1:]: Image.frombytes('RGB',(W,H),render(int(float(s)*FPS))).save(f'{D}/work/test_{s}.png')
        sys.exit()
    N=int(TOTAL*FPS)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',D+'/work/video.mp4'],stdin=subprocess.PIPE)
    with Pool(8) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
