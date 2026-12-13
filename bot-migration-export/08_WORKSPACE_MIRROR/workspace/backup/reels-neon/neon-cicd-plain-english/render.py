import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-cicd-plain-english'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; L=P['lime']; G=P['green']; V=P['violet']; C=P['cyan']; Y=P['yellow']; R=P['red']; WH=P['white']; GR=P['grey']; K=P['pink']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def checks(f,t,t0,rows,y0,step=88):
    # browser-style check list rows: (status,label,color)
    for i,(st,lab,c) in enumerate(rows):
        if t<t0+i*0.3: continue
        y=y0+i*step; pop(f,tile(150,64,c,st,34,r=32),150,y,t,t0+i*0.3,0.35)
        mono(f,lab,250,y,40,WH if c!=R else R)
# ---------- pipeline diagram (shared by d1/d2/d3)
NODES=[('COMMIT','git push',C),('BUILD','fresh machine',V),('TEST','python3 -m unittest',Y),('DEPLOY','live for users',G)]
NY=[600,840,1080,1320]
def node(f,t,i,t0,color=None,sub=None,static=False,shk=0):
    lab,s,c=NODES[i]; c=color or c
    if static: paste(f,tile(620,170,c,lab,72,sub=sub or s),CX+70+shk,NY[i])
    else: pop(f,tile(620,170,c,lab,72,sub=sub or s),CX+70+shk,NY[i],t,t0,0.45)
    if static: paste(f,chip(i+1,WH,100),130,NY[i])
    else: pop(f,chip(i+1,WH,100),130,NY[i],t,t0+0.1,0.35)
def arrow(f,t,i,t0,c,static=False):
    y0=NY[i]+88; y1=NY[i+1]-88
    if static: draw_line(f,[(CX+70,y0),(CX+70,y1)],1,0,0.01,c,12)
    else: draw_line(f,[(CX+70,y0),(CX+70,y1)],t,t0,0.4,c,12)
def hook(f,t,D):  # opener: browser window with the failed CI run at frame 0
    caption(f,['CI/CD','in','plain','English'],0,L,t)
    pop(f,terminal_card(1000,600,R,'github.com / shop / actions'),CX,720,t,0,0.4,start=0.95)
    mono(f,'CI #42  "add discount code"',85,560,40,WH)
    checks(f,99,0,[('PASS','build',G),('FAIL','test',R),('SKIP','deploy',GR)],640,80)
    mono(f,'AssertionError: 20 != 10',85,900,42,R,True)
    pop(f,tile(760,170,R,'DEPLOY BLOCKED',84),CX+shake(t,1.5,2.5),1110,t,0,0.4,start=0.9)
    pop(f,tile(420,150,L,'nobody',60,sub='pressed deploy'),CX-240,1350,t,0,0.4,start=0.95)
    pop(f,tile(420,150,V,'a robot',60,sub='checked it'),CX+240,1350,t,0,0.4,start=0.95)
    pop(f,text_img('one bad commit never reaches users','mont',44,Y),CX,1530,t,1.6,0.4)
def tryit(f,t,D):
    caption(f,['Push','one','COMMIT'],2,C,t)
    pop(f,terminal_card(1000,620,C,'terminal'),CX,820,t,0,0.4,start=0.9)
    type_text(f,'$ git push',85,600,t,0.1,30,'mono',40,WH)
    type_text(f,'CI started: python3 -m unittest',85,670,t,0.7,40,'mono',36,GR)
    type_text(f,'AssertionError: 20 != 10',85,750,t,1.6,40,'mono',40,R)
    type_text(f,'Ran 3 tests',85,830,t,2.3,40,'mono',40,WH)
    type_text(f,'FAILED (failures=1)',85,900,t,2.7,40,'mono',44,R)
    pop(f,tile(440,140,G,'2 PASSED',62),CX-240,1260,t,2.0,0.4)
    pop(f,tile(440,140,R,'1 FAILED',62),CX+240+shake(t,3.0,3.8,10),1260,t,2.6,0.4)
    pop(f,text_img('cart total: expected 10, got 20','mont',46,Y),CX,1440+8*math.sin(t*4),t,3.2,0.4)
    pop(f,tile(760,110,V,'robot: running your tests',50),CX,1580,t,0,0.4,start=0.9)
def ci(f,t,D):
    caption(f,['That','robot','=','CI'],3,L,t)
    pop(f,tile(860,220,L,'CI',130,sub='continuous integration'),CX,660,t,0,0.45,start=0.9)
    for i,(txt,c) in enumerate([('every push',C),('auto build',V),('auto test',Y)]):
        pop(f,tile(300,140,c,txt,44),CX-320+i*320,960,t,0.6+i*0.4,0.4)
        if i<2: draw_line(f,[(CX-170+i*320,960),(CX-150+i*320,960)],t,0.9+i*0.4,0.2,WH,8)
    pop(f,tile(820,130,G,'no human clicks needed',58),CX,1200,t,2.2,0.4)
    pop(f,text_img('bugs caught minutes after the push','mont',44,WH),CX,1380,t,2.9,0.4)
    pop(f,tile(560,110,V,'not days later',52),CX,1530+10*math.sin(t*4),t,3.5,0.4)
def analogy(f,t,D):
    caption(f,['Think','BAKERY','belt'],1,Y,t)
    draw_line(f,[(90,1000),(990,1000)],t,0,0.8,GR,16)
    pop(f,tile(240,150,O,'MIX',58),190,860,t,0.1,0.4)
    pop(f,tile(240,150,V,'BAKE',58),CX,860,t,0.6,0.4)
    pop(f,tile(240,150,Y,'TASTE',54),890,860,t,1.1,0.4)
    pop(f,tile(520,160,R,'BAD CAKE: STOP',62),CX+shake(t,2.4,3.2,12),1200,t,1.9,0.4)
    pop(f,tile(520,160,G,'GOOD CAKE: SHELF',58),CX,1400,t,2.7,0.4)
    pop(f,text_img('the taster = your tests','mont',48,WH),CX,1560,t,3.3,0.4)
def d1(f,t,D):
    caption(f,['The','PIPELINE'],1,C,t)
    node(f,t,0,0); arrow(f,t,0,1.2,C); node(f,t,1,1.6)
    for i in (2,3): pop(f,tile(620,170,GR,NODES[i][0],64,filled=False,sub='next'),CX+70,NY[i],t,0.05*i,0.4)
    pop(f,text_img('clean machine, every time','mont',44,WH),CX,1540,t,2.6,0.4)
def d2(f,t,D):
    caption(f,['Tests','=','the','GATE'],3,Y,t)
    node(f,t,0,0,static=True); arrow(f,t,0,0,C,static=True); node(f,t,1,0,static=True)
    arrow(f,t,1,0.1,V); node(f,t,2,0.5,color=Y)
    if t>2.0: paste(f,tile(620,170,R,'TEST FAILED',72,sub='20 != 10'),CX+70+shake(t,2.0,2.8,14),NY[2])
    pop(f,tile(620,130,R,'LINE STOPS HERE',60),CX+70,NY[3],t,2.4,0.4)
    pop(f,text_img('deploy never starts','mont',46,R),CX,1540,t,3.0,0.4)
def d3(f,t,D):
    caption(f,['Green','=','SHIP'],0,G,t)
    for i in range(3): node(f,t,i,0,static=True,color=G if i==2 else None,sub='3 passed' if i==2 else None)
    arrow(f,t,0,0,C,static=True); arrow(f,t,1,0,V,static=True)
    arrow(f,t,2,0.1,G); node(f,t,3,0.5)
    pop(f,tile(900,150,L,'CD = continuous delivery / deployment',44),CX,1560+12*math.sin(t*4),t,1.8,0.4)
    if t>2.6: paste(f,tile(150,64,G,'LIVE',34,r=32),CX+330,NY[3]-100,0.9+0.12*math.sin(t*6))
def fix(f,t,D):
    caption(f,['The','robot','=','1','FILE'],4,V,t)
    pop(f,terminal_card(1000,860,V,'.github/workflows/ci.yml'),CX,940,t,0,0.4,start=0.9)
    lines=[('on: push',C),('jobs:',WH),('  test:',Y),('    runs-on: ubuntu-latest',WH),('    steps:',WH),('      - uses: actions/checkout@v7',WH),('      - run: python3 -m unittest',Y),('  deploy:',G),('    needs: test   # waits for green',G),('    ...',GR)]
    for i,(ln,c) in enumerate(lines):
        if t>=0.2+i*0.22: mono(f,ln,85,650+i*66,36,c)
    pop(f,tile(560,110,G,'needs: test = gate',52),CX,1440,t,3.0,0.4)
    pop(f,text_img('GitHub Actions runs it on every push','mont',42,WH),CX,1570,t,3.6,0.4)
def rerun(f,t,D):
    caption(f,['Push','the','FIX'],2,G,t)
    pop(f,terminal_card(1000,500,G,'terminal'),CX,780,t,0,0.4,start=0.9)
    type_text(f,'-        s += 5',85,660,t,0.1,40,'mono',40,R)
    type_text(f,'+        s -= 5',85,725,t,0.5,40,'mono',40,G)
    type_text(f,'$ git push',85,800,t,0.9,40,'mono',40,WH)
    type_text(f,'Ran 3 tests ... OK',85,870,t,1.4,40,'mono',44,G)
    checks(f,t,1.8,[('PASS','build',G),('PASS','test',G),('LIVE','deploy',G)],1170,100)
    pop(f,text_img('nobody pressed deploy','mont',48,Y),CX,1475+8*math.sin(t*4),t,2.9,0.4)
    pop(f,tile(700,110,G,'push #2: the fix',54),CX,1590,t,0,0.4,start=0.9)
def recap(f,t,D):
    caption(f,['CI/CD','in','3'],0,L,t)
    for i,(txt,c) in enumerate([('PUSH: ROBOT TESTS IT',C),('RED: LINE STOPS',R),('GREEN: GOES LIVE',G)]):
        y=640+i*250; t0=0.1+i*1.0
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,66,44),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,tile(700,120,V,'tool: GitHub Actions',54),CX,1430,t,3.1,0.4)
    pop(f,text_img('CI = test   CD = ship','mont',48,Y),CX,1570,t,3.5,0.4)
def cta(f,t,D):
    caption(f,['Got','CI','YET?'],2,L,t)
    pop(f,tile(900,190,WH,'DOES YOUR PROJECT HAVE CI?',60),CX,680,t,0,0.45,start=0.9)
    pop(f,tile(420,240,G,'YES',110),CX-240,960,t,0.3,0.4)
    pop(f,tile(420,240,R,'NO',110),CX+240,960,t,0.6,0.4)
    pop(f,tile(820,140,C,'comment one word',62),CX+shake(t,2.0,2.8,10),1250+16*math.sin(t*5),t,1.0,0.4)
    pop(f,text_img('send this to a friend who deploys by hand','mont',40,Y),CX,1440+10*math.sin(t*4),t,1.6,0.4)
SC={'hook':hook,'tryit':tryit,'ci':ci,'analogy':analogy,'d1':d1,'d2':d2,'d3':d3,'fix':fix,'rerun':rerun,'recap':recap,'cta':cta}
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
