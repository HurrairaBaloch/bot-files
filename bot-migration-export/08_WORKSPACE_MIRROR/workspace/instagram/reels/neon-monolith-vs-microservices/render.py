import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-monolith-vs-microservices'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; V=P['violet']; L=P['lime']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def fo(t,t1): return max(0,min(1,(t1-t)/0.3))
def fo(t,t1): return max(0,min(1,(t1-t)/0.3))
def hook(f,t,D):  # opener: comparison split with the real crash result at frame 0
    caption(f,['MONOLITH','vs','MICROSERVICES'],2,L,t)
    pop(f,text_img('ONE CRASH, 2 RESULTS','anton',100,P['white']),CX,560,t,0,0.45,start=0.85)
    pop(f,terminal_card(510,470,V,'monolith'),CX-265,900,t,0,0.4,start=1.0)
    pop(f,terminal_card(510,470,L,'microservices'),CX+265,900,t,0,0.4,start=1.0)
    for i,(a,c1,b,c2) in enumerate([('reports: CRASH',P['red'],'reports: CRASH',P['red']),('checkout: DOWN',P['red'],'checkout: OK',P['green']),('login: DOWN',P['red'],'login: OK',P['green'])]):
        mono(f,a,40,800+i*90,40,c1,True); mono(f,b,570,800+i*90,40,c2,True)
    pop(f,tile(480,150,P['red'],'ALL DOWN!',66),CX-265+shake(t,1.5,3.0),1250,t,0,0.4,start=0.85)
    pop(f,tile(480,150,P['green'],'STILL UP',66),CX+265,1250,t,2.2,0.4)
    pop(f,tile(900,150,V,'SAME BUG, 2 DESIGNS',66),CX,1440,t,0,0.45,start=0.85)
    pop(f,tile(560,110,P['cyan'],'MONOLITH = 1 PROCESS',50),CX,1610,t,3.6,0.4)
def tryit(f,t,D):
    caption(f,['Run','the','DEMO'],2,L,t)
    pop(f,terminal_card(1000,600,L,'python3 demo.py'),CX,860,t,0,0.4,start=0.9)
    R=[('== MONOLITH (1 process)',V),('GET /reports/crash -> FAILED',P['red']),('GET /checkout -> FAILED',P['red']),
       ('== MICROSERVICES (3)',L),('GET /reports/crash -> FAILED',P['red']),('GET /checkout -> checkout OK',P['green'])]
    for i,(s,c) in enumerate(R): type_text(f,s,60,670+i*80,t,0.1+i*(0.55 if i<3 else 0.6)+(1.2 if i>=3 else 0),45,'mono',40,c)
    pop(f,tile(560,140,P['red'],'MONOLITH: ALL STOP',58),CX,1290,t,2.2,0.4,fade=fo(t,4.4)) if t<4.4 else pop(f,tile(620,140,P['green'],'CHECKOUT STILL OK',58),CX,1290,t,4.4,0.4)
    pop(f,tile(860,150,V,'KILL 1 PART, KEEP 2',62),CX+shake(t,6.4,7.4,14),1480,t,5.4,0.45)
def analogy(f,t,D):
    caption(f,['One','KITCHEN','vs','STALLS'],1,O,t)
    pop(f,tile(520,200,O,'ONE KITCHEN',72,sub='monolith'),CX-200,660,t,0,0.45)
    pop(f,tile(250,140,P['red'],'FIRE!',64),CX+330+shake(t,1.8,3.2,14),660,t,1.4,0.4)
    pop(f,tile(820,130,P['red'],'WHOLE PLACE CLOSED',60),CX,860,t,2.4,0.4)
    for i in range(3):
        c=P['red'] if i==1 and t>=6.0 else L
        pop(f,tile(280,170,c,'CLOSED' if (i==1 and t>=6.0) else 'STALL',56,sub='microservice'),CX-310+i*310,1100,t,4.6+i*0.25,0.4)
    pop(f,tile(860,140,V,'OTHERS KEEP SERVING',62),CX,1320,t,6.4,0.45)
    pop(f,text_img('kitchen = monolith','mono',56,O),CX,1490,t,7.0,0.4)
def diagram(f,t,D):
    caption(f,['How','they','DIFFER'],2,V,t)
    pop(f,chip(1,P['white'],90),75,660,t,0.2,0.35)
    pop(f,tile(820,190,V,'checkout | login | reports',58,sub='1 codebase, 1 deploy'),CX+50,660,t,0.3,0.45)
    pop(f,chip(2,P['white'],90),75,950,t,3.6,0.35)
    pop(f,tile(330,80,P['cyan'],'ONE PROCESS',40),CX+300,800,t,1.9,0.4)
    for i,n in enumerate(['checkout','login','reports']):
        red=(i==2 and t>=5.8)
        pop(f,tile(260,170,P['red'] if red else L,n,46,sub='crashed alone' if red else 'deploys alone'),CX-230+i*290+40,950,t,5.8 if red else 3.8+i*0.3,0.4,start=0.8 if red else 0)
    pop(f,chip(3,P['white'],90),75,1150,t,7.6,0.35)
    draw_line(f,[(CX-150,1040),(CX-150,1150),(CX+390,1150),(CX+390,1040)],t,7.7,0.6,P['cyan'])
    draw_line(f,[(CX+120,1040),(CX+120,1150)],t,8.0,0.3,P['cyan'])
    pop(f,tile(500,110,P['cyan'],'NETWORK CALLS',54),CX+120,1150,t,8.3,0.4)
    pop(f,tile(700,140,P['red'],'CALLS CAN FAIL',64),CX+shake(t,10.0,11.2,12),1350,t,9.8,0.45)
    pop(f,text_img('add retries + monitoring','mono',52,P['white']),CX,1520,t,10.6,0.4)
def fix(f,t,D):
    caption(f,['Which','to','PICK?'],2,L,t)
    pop(f,terminal_card(1000,640,L,'team chat'),CX,880,t,0,0.45,start=0.9)
    B=[('New app: monolith or microservices?',P['pink'],False,0.2,690),('Start with a clean monolith',L,True,1.6,810),
       ('Split a service out later',L,True,3.4,930),('when it needs its own scaling',L,True,4.2,1050)]
    for txt,c,right,t0,y in B:
        b=chat_bubble(txt,c,size=40)
        if t>=t0: slide(f,b,(990-b.width/2/S) if right else (90+b.width/2/S),y,t,t0,0.4,fromx=0,fromy=60)
    pop(f,tile(640,150,V,'MONOLITH FIRST',70),CX,1330,t,2.4,0.45)
    pop(f,tile(800,110,P['cyan'],'modules now, services later',50),CX,1500,t,5.0,0.4)
def recap(f,t,D):
    caption(f,['Which','would','YOU','ship?'],2,V,t)
    for i,(txt,c,n) in enumerate([('MONOLITH = ONE DEPLOY',V,'1'),('MICRO = ISOLATED FAILS',L,'2'),('MORE MOVING PARTS',O,'3')]):
        y=640+i*230; t0=0.2+i*1.5
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,76,60),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],120),95,y,t,t0+0.15,0.4)
    pop(f,tile(560,150,P['pink'],'WHICH FIRST?',72),CX+shake(t,7.2,8.3,16),1420,t,5.4,0.4)
    pop(f,tile(820,110,P['white'],'monolith or microservices?',50),CX,1600,t,6.2,0.4)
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
    with Pool(6) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
