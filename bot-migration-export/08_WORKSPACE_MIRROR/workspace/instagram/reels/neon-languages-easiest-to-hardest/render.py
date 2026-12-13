import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-languages-easiest-to-hardest'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; PK=P['pink']; C=P['cyan']; G=P['green']; Y=P['yellow']; R=P['red']; WH=P['white']; GR=P['grey']; V=P['violet']; L=P['lime']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def big(f,txt,y,c,t,t0=0,start=1.0,mx=980,sz=120):
    pop(f,text_img(txt,'anton',fit_size(txt,'anton',mx,sz,60),c),CX,y,t,t0,0.4,start=start)
# ---- tier ladder (bottom = easiest) ----
TIERS=[(['Python','JavaScript'],'no compile step + garbage collector',G,'EASY'),
       (['TypeScript','Go','Java'],'a compiler checks your types first',C,'MEDIUM'),
       (['C','C++'],'you malloc() and free() memory',O,'HARD'),
       (['Rust'],'error[E0382]: borrow of moved value',PK,'HARDEST')]
TY=[1440,1150,860,570]
def tier(f,t,i,t0,static,shk=False):
    langs,why,c,lab=TIERS[i]; y=TY[i]; n=len(langs); span=820; w=int(span/n)-24
    els=[(chip(i+1,c,100),70,y-10,0)]
    for j,lg in enumerate(langs):
        x=230+span/n*(j+0.5); els.append((tile(w,120,c,lg,60),x,y-30,0.15+0.15*j))
    kind='mono' if i==3 else 'mont'
    els.append((text_img(why,kind,fit_size(why,kind,820,40,28),c if i==3 else WH),230+span/2,y+70,0.6))
    for im,x,yy,d in els:
        dx=shake(t,t0+1.2,t0+1.9,10) if (shk and d>0 and d<0.6) else 0
        if static: paste(f,im,x,yy)
        elif d==0 and t>t0+0.6: paste(f,im,x,yy,scale=1+0.1*math.sin((t-t0)*7))
        else: pop(f,im,x+dx,yy,t,t0+d,0.4)
def ladder(f,t,n,shk=False):
    for i in range(n): tier(f,t,i,0,True)
    tier(f,t,n,0.1,False,shk)
    for i in range(n+1,4): paste(f,tile(860,130,GR,'next tier...',44,filled=False),CX+40,TY[i]-10)
    pop(f,text_img('start here','mont',36,L),150,1590+8*math.sin(t*4),t,0,0.3,start=1.0)
def hook(f,t,D):
    caption(f,['8','languages,','EASY','to','HARD'],2,V,t)
    big(f,'PICKED THE WRONG',500,WH,t)
    big(f,'FIRST LANGUAGE?',630,V,t)
    pop(f,terminal_card(1000,300,R,'bash: first.c'),CX,900,t,0,0.4,start=1.0)
    mono(f,'$ gcc first.c && ./a.out',80,880,42,WH)
    pop(f,text_img('Segmentation fault','mono',58,R),CX-150,965,t,0,0.3,start=1.0)
    pop(f,tile(900,150,R,'CRASH. NO LINE NUMBER.',72),CX+shake(t,1.5,2.4),1170,t,0,0.4,start=1.0)
    pop(f,tile(880,120,G,'Python: error names line 2',54),CX,1360,t,0,0.4,start=1.0)
    pop(f,text_img('ranked by learning difficulty','mont',44,C),CX,1500,t,0,0.4,start=1.0)
    pop(f,tile(640,100,Y,'objective reasons only',46),CX,1620,t,1.6,0.4)
def tryit(f,t,D):
    caption(f,['Run','IT'],1,C,t)
    pop(f,terminal_card(1000,300,R,'C'),CX,640,t,0,0.4,start=0.9)
    type_text(f,'$ ./a.out',80,590,t,0.1,30,'mono',42,WH)
    pop(f,text_img('Segmentation fault','mono',52,R),CX-170,670,t,0.6,0.3)
    pop(f,terminal_card(1000,420,G,'Python 3.13'),CX,1030,t,0.8,0.4)
    type_text(f,'$ python3 first.py',80,900,t,1.0,30,'mono',40,WH)
    pop(f,text_img('File "first.py", line 2','mono',40,Y),CX-110,990,t,1.7,0.3)
    pop(f,text_img("AttributeError: 'NoneType'",'mono',40,R),CX-110,1060,t,2.1,0.3)
    pop(f,text_img("object has no attribute 'append'",'mono',36,R),CX-60,1120,t,2.3,0.3)
    pop(f,tile(440,140,R,'C: no line',60),CX-240,1380+10*math.sin(t*5),t,0,0.4,start=0.9)
    pop(f,tile(440,140,G,'Python: line 2',56),CX+240,1380-10*math.sin(t*5),t,2.6,0.4)
    pop(f,text_img('same bug, two languages','mont',44,L),CX+16*math.sin(t*3),1560,t,3.0,0.4)
def analogy(f,t,D):
    caption(f,['Like','DRIVING','lessons'],1,Y,t)
    pts=[(CX-290,1330,G,'AUTOMATIC','Python, JS'),(CX,1010,O,'MANUAL','C, C++'),(CX+290,690,PK,'RACE CAR','Rust')]
    for k,(x,y,c,lab,sub) in enumerate(pts):
        pop(f,tile(400,230,c,lab,64,sub=sub),x,y,t,0.2+k*1.1,0.45,start=(0.9 if k==0 else 0))
        if k: draw_line(f,[(pts[k-1][0]+120,pts[k-1][1]-130),(x-120,y+130)],t,k*1.1-0.2,0.5,WH,8)
    pop(f,text_img('same road, more controls','mont',46,L),CX+14*math.sin(t*3),1580,t,3.3,0.4)
def foot(f,t,txt,c=Y): pop(f,text_img(txt,'mont',38,c),CX+16*math.sin(t*3),1700+8*math.sin(t*4),t,2.2,0.4)
def t1(f,t,D): caption(f,['Tier','1:','EASIEST'],2,G,t); ladder(f,t,0); foot(f,t,'mistakes show a readable error')
def t2(f,t,D): caption(f,['Tier','2:','TYPES'],2,C,t); ladder(f,t,1); foot(f,t,'more setup, fewer surprises later')
def t3(f,t,D): caption(f,['Tier','3:','MEMORY'],2,O,t); ladder(f,t,2); foot(f,t,'forget free() and memory leaks')
def t4(f,t,D): caption(f,['Tier','4:','OWNERSHIP'],2,PK,t); ladder(f,t,3,shk=True); foot(f,t,'strict, but no garbage collector needed')
def fix(f,t,D):
    caption(f,['Start','where','errors','HELP'],3,G,t)
    pop(f,terminal_card(1000,520,G,'fixed.py'),CX,800,t,0,0.4,start=0.9)
    type_text(f,'scores = []',80,640,t,0.1,30,'mono',44,G)
    type_text(f,'scores.append(5)',80,710,t,0.6,30,'mono',44,WH)
    type_text(f,'print(scores)',80,780,t,1.2,30,'mono',44,WH)
    type_text(f,'$ python3 fixed.py',80,870,t,1.7,30,'mono',40,GR)
    pop(f,text_img('[5]','mono',60,G),130,960,t,2.4,0.3)
    for k,(lab,c) in enumerate([('1 FIX',Y),('2 RUN',C),('3 CLIMB',V)]):
        pop(f,tile(300,140,c,lab,56),CX-330+k*330,1250+10*math.sin(t*5+k),t,0.2+k*0.5,0.4,start=(0.9 if k==0 else 0))
    pop(f,text_img('readable errors = faster learning','mont',44,L),CX,1450,t,2.6,0.4)
    pop(f,tile(700,100,O,'then try C or Rust',48),CX,1590,t,3.2,0.4)
def recap(f,t,D):
    caption(f,['The','LADDER','in','3'],1,V,t)
    for i,(txt,c) in enumerate([('EASY: NO COMPILE',G),('MEDIUM: TYPES',C),('HARD: MEMORY + OWNERSHIP',O)]):
        y=620+i*250; t0=0.1+i*0.9
        if t<t0 and i: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,40),r=95),CX+70,y,t,t0 if i else -1,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,(t0+0.15) if i else -1,0.4)
    pop(f,text_img('Python JS | TS Go Java | C C++ Rust','mont',42,C),CX,1430,t,2.8,0.4)
    pop(f,tile(720,100,Y,'difficulty, not "best language"',44),CX,1570,t,3.2,0.4)
def cta(f,t,D):
    caption(f,['My','VERDICT'],1,G,t)
    big(f,'START WITH PYTHON',680,G,t,0,start=0.9,sz=130)
    pop(f,text_img('that crash was never your fault','mont',52,WH),CX,850,t,0.8,0.4)
    pop(f,terminal_card(900,240,R,'bash: first.c'),CX,1120,t,1.6,0.4)
    pop(f,text_img('Segmentation fault','mono',52,R),CX-120,1150,t,2.0,0.3)
    pop(f,tile(700,110,V,'climb the ladder later',52),CX+12*math.sin(t*4),1400,t,0,0.4,start=0.9)
    pop(f,text_img('send this to a friend picking a first language','mont',36,Y),CX,1560+8*math.sin(t*4),t,2.6,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'t1':t1,'t2':t2,'t3':t3,'t4':t4,'fix':fix,'recap':recap,'cta':cta}
LAST=T[-1]['id']; XF=0.3
def render(i):
    gt=i/FPS; f=Image.new('RGBA',(W*S,H*S),(0,0,0,255))
    for sid,(s0,dur) in starts.items():
        lt=gt-s0
        if 0<=lt<dur+(XF if sid!=LAST else 0):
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
    with Pool(6) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
