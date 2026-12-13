import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-tabs-vs-spaces'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; K=P['pink']; L=P['lime']; C=P['cyan']; Y=P['yellow']; G=P['green']; R=P['red']; WH=P['white']; O=P['orange']; V=P['violet']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
TAB='→   '; SP='····'
def hook(f,t,D):  # opener: crashed Python terminal + tabs/spaces split at frame 0
    caption(f,['TABS','vs','SPACES'],0,K,t)
    pop(f,terminal_card(1000,420,R,'python3 total.py'),CX,690,t,0,0.4,start=0.95)
    mono(f,'File "total.py", line 3',85,610,40,WH)
    mono(f,'TabError: inconsistent use',85,680,42,R,True); mono(f,'of tabs and spaces in',85,740,42,R,True); mono(f,'indentation',85,800,42,R,True)
    pop(f,tile(700,160,R,'PYTHON CRASHED',78),CX+shake(t,1.5,2.5),1010,t,0,0.4,start=0.9)
    pop(f,tile(420,200,K,'TAB',96,sub='1 character'),CX-240,1260,t,0,0.4,start=0.95)
    pop(f,tile(420,200,L,'4 SPACES',80,sub='4 characters'),CX+240,1260,t,0,0.4,start=0.95)
    pop(f,tile(820,110,C,'one invisible tab on line 3',50),CX,1460,t,1.9,0.4)
def tryit(f,t,D):
    caption(f,['Spot','the','TAB'],2,K,t)
    pop(f,terminal_card(1000,560,C,'total.py'),CX,850,t,0,0.4,start=0.9)
    lines=[('1','def total(items):',WH,''),('2','s = 0',WH,SP),('3','for x in items:',K,TAB),('4','s += x',WH,SP+SP),('5','return s',WH,SP)]
    for i,(n,code,c,ws) in enumerate(lines):
        if t<0.1+i*0.35: continue
        y=680+i*82; mono(f,n,70,y+22,38,P['grey'])
        x=130
        if ws: mono(f,ws,x,y+22,40,K if ws==TAB else L); x+=len(ws)*24
        mono(f,code,x,y+22,40,c)
    pop(f,tile(440,130,K,'LINE 3 = TAB',56),CX-250+shake(t,2.0,2.8,10),1290,t,0.3,0.4)
    pop(f,tile(440,130,L,'REST = SPACES',52),CX+250,1290,t,0.7,0.4)
    pop(f,tile(820,110,C,'→ = tab   · = space',52,kind='mono'),CX,1460+16*math.sin(t*4),t,1.1,0.4)
def why(f,t,D):
    caption(f,['Looks','the','SAME'],2,C,t)
    pop(f,tile(440,200,K,'    for',70,kind='mono',sub='tab'),CX-240,720,t,0,0.4,start=0.9)
    pop(f,tile(440,200,L,'    for',70,kind='mono',sub='4 spaces'),CX+240,720,t,0.5,0.4)
    pop(f,text_img('your eyes: identical','mont',48,WH),CX,880,t,1.0,0.4)
    pop(f,tile(440,150,K,'\\t',80,kind='mono'),CX-240,1060,t,1.8,0.4)
    pop(f,tile(440,150,L,"' ' x 4",64,kind='mono'),CX+240,1060,t,2.2,0.4)
    pop(f,text_img('Python: different characters','mont',48,Y),CX,1220,t,2.6,0.4)
    pop(f,tile(700,140,R,'NOT THE SAME',70),CX+shake(t,3.3,4.0,12),1420,t,3.0,0.4)
def analogy(f,t,D):
    caption(f,['Think','STAIRS'],1,Y,t)
    # big step (tab) on the left, small steps (spaces) on the right
    draw_line(f,[(110,1100),(110,800),(420,800)],t,0.0,0.6,K,14)
    pop(f,tile(300,110,K,'1 big step',48),265,700,t,0,0.4,start=0.9)
    pts=[(600,1100)]; x,y=600,1100
    for i in range(4): y-=75; pts.append((x,y)); x+=78; pts.append((x,y))
    draw_line(f,pts,t,0.5,0.8,L,14)
    pop(f,tile(330,110,L,'4 small steps',48),780,700,t,0,0.4,start=0.9)
    pop(f,text_img('same height?','mont',52,WH),CX,1180,t,0.0,0.4)
    pop(f,tile(820,150,R,'MIX THEM = YOU TRIP',66),CX+shake(t,3.0,3.8,12),1360,t,2.4,0.4)
    pop(f,tile(700,100,C,'Python trips with TabError',46),CX,1530,t,3.2,0.4)
def d1(f,t,D):
    caption(f,['Python','says','SPACES'],2,L,t)
    pop(f,chip(1,WH,100),110,620,t,0,0.35,start=0.9)
    pop(f,tile(760,190,L,'PEP 8: SPACES',70,sub='4 per indentation level'),CX+60,620,t,0,0.4,start=0.9)
    pop(f,terminal_card(900,330,L,'style.py'),CX,930,t,0.8,0.4)
    for i,(ws,code) in enumerate([('','def hi():'),(SP,'if ok:'),(SP+SP,'print("hi")')]):
        if t>=1.1+i*0.4: mono(f,ws,130,880+i*70,40,L); mono(f,code,130+len(ws)*24,880+i*70,40,WH)
    pop(f,tile(820,120,Y,'spaces = the preferred method',48),CX,1220,t,2.4,0.4)
    pop(f,tile(820,110,K,'tabs: only to match old tab code',44),CX,1355,t,2.9,0.4)
    pop(f,text_img('vote coming up: 1 or 2','mont',44,K),CX,1530,t,3.6,0.4)
def q(f,t,D):  # FB mid-runtime comment question (~45-53%)
    caption(f,['Quick','VOTE'],1,K,t)
    pop(f,tile(900,200,WH,'TABS OR SPACES?',84),CX,700,t,0,0.45,start=0.9)
    pop(f,tile(420,260,K,'1',140,sub='tabs'),CX-240+shake(t,1.6,2.3,10),1000,t,0.5,0.4)
    pop(f,tile(420,260,L,'2',140,sub='spaces'),CX+240+shake(t,2.3,3.0,10),1000,t,1.0,0.4)
    pop(f,tile(820,140,C,'type 1 or 2 below',66),CX,1300,t,1.6,0.4)
    pop(f,text_img('1 = tabs   2 = spaces','anton',80,Y),CX,1500,t,2.2,0.4)
def d2(f,t,D):
    caption(f,['Go','says','TABS'],2,C,t)
    pop(f,chip(1,P['grey'],80),110,560,t,0,0.3,start=0.9); pop(f,tile(560,90,L,'Python: spaces',44),CX+20,560,t,0,0.3,start=0.9)
    pop(f,chip(2,WH,100),110,750,t,0,0.35,start=0.9)
    pop(f,tile(760,180,C,'gofmt: TABS',72,sub="Go's own formatter"),CX+60,750,t,0,0.4,start=0.9)
    pop(f,terminal_card(1000,300,C,'terminal'),CX,1080,t,0.6,0.4)
    type_text(f,'$ gofmt main.go | cat -A',85,1020,t,0.8,40,'mono',38,WH)
    type_text(f,'^Ifmt.Println("hi")$',85,1090,t,1.6,40,'mono',40,K)
    pop(f,tile(600,120,K,'^I = a tab',58,kind='mono'),CX,1400,t,2.4,0.4)
    pop(f,text_img('tabs to indent, spaces to align','mont',42,WH),CX,1540,t,2.8,0.4)
def d3(f,t,D):
    caption(f,['Mixing','=','CRASH'],2,R,t)
    pop(f,chip(3,WH,100),110,600,t,0,0.35,start=0.9)
    pop(f,tile(760,170,R,'Python 3: NO MIXING',62,sub='in the same block'),CX+60,600,t,0,0.4,start=0.9)
    pop(f,tile(380,150,K,'tab',70),CX-240,860,t,0.8,0.4)
    pop(f,tile(380,150,L,'4 spaces',62),CX+240,860,t,1.3,0.4)
    draw_line(f,[(CX-240,935),(CX,1080)],t,1.8,0.5,K); draw_line(f,[(CX+240,935),(CX,1080)],t,1.8,0.5,L)
    pop(f,tile(560,170,R,'TabError',90,kind='mono'),CX+shake(t,3.2,4.0,12),1160,t,2.4,0.45)
    pop(f,text_img('Python stops before line 1 runs','mont',44,WH),CX,1340,t,3.2,0.4)
    pop(f,tile(820,110,Y,'pick ONE style per file',52),CX,1500,t,3.8,0.4)
def fix(f,t,D):
    caption(f,['The','FIX'],1,G,t)
    pop(f,terminal_card(1000,200,V,'editor command palette'),CX,640,t,0,0.4,start=0.9)
    type_text(f,'> Convert Indentation to Spaces',85,650,t,0.2,40,'mono',38,Y)
    pop(f,tile(460,100,L,'Spaces: 4',50,kind='mono'),CX+240,820,t,0.5,0.4)
    pop(f,terminal_card(1000,300,G,'terminal'),CX,1060,t,0.3,0.4)
    type_text(f,'$ python3 total.py',85,1030,t,0.9,40,'mono',40,WH)
    type_text(f,'6',85,1095,t,1.8,20,'mono',80,G)
    pop(f,tile(560,130,G,'IT RUNS: 6',62),CX,1330+16*math.sin(t*4),t,2.3,0.4)
    pop(f,text_img('1 + 2 + 3 = 6, no TabError','mont',44,WH),CX,1500+10*math.sin(t*3),t,3.0,0.4)
def recap(f,t,D):
    caption(f,['Tabs','vs','spaces','in','3'],4,K,t)
    for i,(txt,c) in enumerate([('NEVER MIX THEM',R),('PYTHON: 4 SPACES',L),('GO: TABS (gofmt)',C)]):
        y=660+i*250; t0=0.1+i*1.1
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,50),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('your editor can convert for you','mont',46,Y),CX,1450,t,3.4,0.4)
def cta(f,t,D):
    caption(f,['Pick','a','TEAM'],2,K,t)
    pop(f,tile(900,190,WH,'TEAM TABS OR SPACES?',72),CX,680,t,0,0.45,start=0.9)
    pop(f,tile(420,260,K,'1',140,sub='tabs'),CX-240,980,t,0.4,0.4)
    pop(f,tile(420,260,L,'2',140,sub='spaces'),CX+240,980,t,0.7,0.4)
    pop(f,tile(820,140,C,'type 1 or 2 below',66),CX+shake(t,2.2,3.0,10),1280+18*math.sin(t*5),t,1.2,0.4)
    pop(f,text_img('send this to your tabs friend','mont',44,Y),CX,1460+10*math.sin(t*4),t,2.0,0.4)
SC={'hook':hook,'tryit':tryit,'why':why,'analogy':analogy,'d1':d1,'q':q,'d2':d2,'d3':d3,'fix':fix,'recap':recap,'cta':cta}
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
