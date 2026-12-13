import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-env-file-plain-english'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; Y=P['yellow']; K=P['pink']; C=P['cyan']; G=P['green']; R=P['red']; WH=P['white']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def hook(f,t,D):  # opener: demo terminal at frame 0 with the broken output
    caption(f,['NODE.JS','.env','BUG'],1,Y,t)
    pop(f,terminal_card(1000,380,Y,'terminal'),CX,700,t,0,0.4,start=0.95)
    mono(f,'$ node app.js',70,640,50,WH); mono(f,'API key: undefined',70,740,58,R,True)
    pop(f,tile(860,170,R,'API KEY = undefined',74),CX+shake(t,1.5,2.8),1010,t,0,0.4,start=0.9)
    pop(f,tile(880,130,K,'but .env is right there',58),CX,1210,t,0,0.4,start=0.9)
    pop(f,terminal_card(700,230,Y,'.env'),CX,1460,t,0.6,0.4)
    if t>=0.8: mono(f,'API_KEY=sk_test_123',CX-300,1480,44,G)
def tryit(f,t,D):
    caption(f,['Try','it:','node','APP.JS'],3,Y,t)
    pop(f,terminal_card(1000,600,Y,'app.js + terminal'),CX,880,t,0,0.4,start=0.9)
    type_text(f,"console.log('API key:',",70,680,t,0.1,40,'mono',44,C)
    type_text(f,"  process.env.API_KEY)",70,750,t,0.7,40,'mono',44,C)
    type_text(f,'$ node app.js',70,880,t,1.5,30,'mono',46,WH)
    type_text(f,'API key: undefined',70,970,t,2.2,30,'mono',52,R)
    pop(f,tile(820,150,R,'process.env.API_KEY',60,sub='= undefined'),CX+shake(t,3.0,4.0,14),1330,t,2.8,0.4)
    pop(f,tile(760,120,P['violet'],'the file exists, the value does not',44),CX,1560,t,0,0.4,start=0.9) if t<4.4 else pop(f,tile(760,120,K,'Node never loaded it',54),CX+shake(t,5.0,5.7,12),1560,t,4.4,0.4)
def why(f,t,D):
    caption(f,['Why','is','it','EMPTY?'],3,K,t)
    pop(f,tile(360,220,Y,'.env',90,sub='your secrets'),CX-260,760,t,0.1,0.45)
    pop(f,tile(360,220,C,'process.env',58,sub='what code reads'),CX+260,760,t,0.6,0.45)
    draw_line(f,[(CX-70,760),(CX+70,760)],t,1.0,0.4,R)
    pop(f,tile(120,120,R,'X',80,r=60),CX,760+0,t,1.4,0.35)
    pop(f,tile(880,160,R,'NOT LOADED BY DEFAULT',66),CX+shake(t,2.2,3.2,14),1080,t,1.9,0.45)
    pop(f,text_img('node never opens .env for you','mont',50,WH),CX,1290,t,2.8,0.4)
    pop(f,tile(500,120,K,'PLAIN ENGLISH',52),CX,1480,t,0.3,0.4)
def analogy(f,t,D):
    caption(f,['A','STICKY','NOTE'],1,Y,t)
    pop(f,tile(560,320,Y,'STICKY NOTE',70,sub='API_KEY=sk_test_123'),CX-150,780,t,0.1,0.45)
    pop(f,tile(330,200,C,'YOUR APP',60),CX+300,1140,t,1.2,0.45)
    draw_line(f,[(CX-150,950),(CX-150,1140),(CX+130,1140)],t,1.6,0.5,P['grey'])
    pop(f,tile(820,150,R,'NOBODY READS IT ALOUD',62),CX+shake(t,3.0,4.0,12),1380,t,2.6,0.45)
    pop(f,text_img('sticky note = .env file','mono',48,Y),CX,1550,t,0.6,0.4)
def d1(f,t,D):
    caption(f,['What','ENV','vars','are'],1,C,t)
    pop(f,chip(1,WH,100),110,700,t,0.1,0.35)
    pop(f,tile(760,220,C,'ENV VARIABLES',72,sub='settings outside your code'),CX+60,700,t,0.2,0.45)
    for i,(n,c) in enumerate([('API_KEY',Y),('DATABASE_URL',K),('PORT',P['lime'])]):
        pop(f,tile(300 if i!=1 else 420,120,c,n,46),[CX-330,CX+10,CX+360][i],1000,t,1.4+i*0.5,0.4)
    pop(f,terminal_card(900,250,C,'same code, 2 machines'),CX,1360,t,2.6,0.4)
    if t>=2.9: mono(f,'laptop: PORT=3000',150,1350,44,P['lime']); 
    if t>=3.4: mono(f,'server: PORT=8080',150,1420,44,K)
def d2(f,t,D):
    caption(f,['The','.env','FILE'],1,Y,t)
    pop(f,chip(1,P['grey'],80),110,560,t,0,0.3); pop(f,tile(560,90,C,'ENV VARS',44),CX+20,560,t,0,0.3)
    pop(f,chip(2,WH,100),110,760,t,0.1,0.35)
    pop(f,terminal_card(800,330,Y,'.env'),CX+60,840,t,0.2,0.4)
    type_text(f,'API_KEY=sk_test_123',220,770,t,0.6,30,'mono',48,G)
    type_text(f,'PORT=3000',220,850,t,1.5,30,'mono',48,G)
    pop(f,tile(260,120,K,'NAME',56),CX-250,1160,t,2.2,0.4); pop(f,text_img('=','anton',100,WH),CX-50,1160,t,2.5,0.3)
    pop(f,tile(300,120,P['lime'],'VALUE',56),CX+170,1160,t,2.7,0.4)
    pop(f,tile(820,130,P['violet'],'JUST A TEXT FILE',60),CX,1400,t,3.4,0.4)
def d3(f,t,D):
    caption(f,['Who','LOADS','it?'],1,K,t)
    pop(f,chip(3,WH,100),110,620,t,0.1,0.35)
    nodes=[('.env',Y,620),('LOADER',K,860),('process.env',C,1100),('your code',P['lime'],1340)]
    for i,(n,c,y) in enumerate(nodes):
        pop(f,tile(520,150,c,n,60),CX+60,y,t,0.2+i*0.6,0.4)
        if i: draw_line(f,[(CX+60,y-160),(CX+60,y-80)],t,0.1+i*0.6,0.3,WH)
    pop(f,tile(820,120,R,'LOAD BEFORE CODE RUNS',54),CX,1560,t,2.7,0.4)
def fix(f,t,D):
    caption(f,['The','FIX'],1,G,t)
    pop(f,terminal_card(1000,420,G,'terminal'),CX,780,t,0,0.4,start=0.9)
    type_text(f,'$ node --env-file=.env app.js',60,700,t,0.2,30,'mono',42,WH)
    type_text(f,'API key: sk_test_123',60,800,t,2.4,40,'mono',52,G)
    pop(f,tile(420,130,C,'NODE 20.6+',60),CX-230,1130,t,0,0.4,start=0.9)
    pop(f,tile(420,130,G,'KEY LOADED',60),CX+230,1130,t,2.9,0.4)
    pop(f,text_img('older Node? the dotenv package does it','mont',42,WH),CX,1330,t,3.6,0.4)
    pop(f,tile(700,110,Y,'no code change needed',50),CX,1500,t,4.1,0.4)
def fix2(f,t,D):
    caption(f,['Hide','it','from','GIT'],3,K,t)
    pop(f,terminal_card(800,330,K,'.gitignore'),CX,780,t,0,0.4,start=0.9)
    type_text(f,'node_modules/',200,720,t,0.2,30,'mono',50,WH)
    type_text(f,'.env',200,810,t,0.9,20,'mono',56,G)
    pop(f,tile(360,150,Y,'.env',70),CX-260+shake(t,1.0,2.0,14),1120,t,0,0.4,start=0.9)
    draw_line(f,[(CX-60,1120),(CX+90,1120)],t,1.9,0.3,R); pop(f,tile(110,110,R,'X',70,r=55),CX+15,1120,t,2.2,0.3)
    pop(f,tile(300,150,P['violet'],'GitHub',62),CX+280,1120,t,0.8,0.4)
    pop(f,tile(860,140,G,'KEYS STAY ON YOUR MACHINE',56),CX,1380,t,2.8,0.45)
    pop(f,text_img('commit a .env.example instead','mono',42,WH),CX,1540,t,3.6,0.4)
def recap(f,t,D):
    caption(f,['.env','in','3','CHIPS'],3,Y,t)
    for i,(txt,c) in enumerate([('SETTINGS OUTSIDE CODE',C),('NOT AUTO-LOADED',R),('LOAD IT + GITIGNORE IT',G)]):
        y=660+i*250; t0=0.1+i*1.3
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,50),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('node --env-file=.env app.js','mono',44,Y),CX,1460,t,3.9,0.4)
def cta(f,t,D):
    caption(f,['Ever','LEAKED','a','key?'],1,R,t)
    sc=1+0.03*math.sin(t*3)
    pop(f,tile(860,220,Y,'SAVE FOR YOUR NEXT APP',66),CX,760,t,0.1,0.45)
    pop(f,tile(560,170,R,'LEAKED A KEY?',66),CX,1060,t,1.2,0.45)
    pop(f,tile(560,120,P['violet'],'yes or no',56),CX,1260,t,1.8,0.4)
    pop(f,terminal_card(800,220,G,'recap'),CX,1490,t,0.6,0.4)
    if t>=0.9: mono(f,'.env + --env-file + .gitignore',150,1500,38,G)
import math
SC={'hook':hook,'tryit':tryit,'why':why,'analogy':analogy,'d1':d1,'d2':d2,'d3':d3,'fix':fix,'fix2':fix2,'recap':recap,'cta':cta}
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
