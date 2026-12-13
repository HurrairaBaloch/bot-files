import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-5-ways-devs-use-ai'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; PK=P['pink']; C=P['cyan']; G=P['green']; Y=P['yellow']; R=P['red']; WH=P['white']; GR=P['grey']; V=P['violet']; L=P['lime']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def bot(c,w=240):
    k=S; im=Image.new('RGBA',(w*k,w*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.line([(w*k/2,10*k),(w*k/2,50*k)],fill=c+(255,),width=10*k); d.ellipse(((w/2-18)*k,0,(w/2+18)*k,36*k),fill=c+(255,))
    d.rounded_rectangle((20*k,50*k,(w-20)*k,(w-20)*k),40*k,fill=(16,16,26,255),outline=c+(255,),width=10*k)
    for x in (w*0.36,w*0.64): d.ellipse(((x-22)*k,(w*0.5-22)*k,(x+22)*k,(w*0.5+22)*k),fill=c+(255,))
    d.rounded_rectangle((w*0.32*k,w*0.7*k,w*0.68*k,w*0.76*k),6*k,fill=c+(255,))
    return glowify(im,20,0.8)
def hook(f,t,D):  # opener: chat message with AI regex + real Node output at frame 0
    caption(f,['AI','regex','BUG'],0,PK,t)
    pop(f,terminal_card(1000,440,PK,'AI chat: JavaScript regex'),CX,760,t,0,0.4,start=1.0)
    pop(f,chat_bubble('regex for a 5-digit ZIP?',GR,True,40),CX+170,665,t,0,0.3,start=1.0)
    pop(f,chat_bubble('Sure: /\\d{5}/',PK,False,44),CX-210,770,t,0,0.3,start=1.0)
    mono(f,'> /\\d{5}/.test("123456")',85,870,40,WH)
    pop(f,text_img('true','mono',64,R),CX+330,870,t,0,0.3,start=1.0)
    pop(f,tile(880,160,R,'6 DIGITS PASSED',80),CX+shake(t,1.5,2.4),1080,t,0,0.4,start=1.0)
    pop(f,tile(820,150,G,'CHECK IT: run a test',62),CX,1270,t,0,0.4,start=1.0)
    pop(f,text_img('5 ways devs use AI daily','mont',50,C),CX,1430,t,0,0.4,start=1.0)
    pop(f,tile(600,100,Y,'+ the check for each',46),CX,1570,t,1.8,0.4)
def tryit(f,t,D):
    caption(f,['Run','IT'],1,C,t)
    pop(f,terminal_card(1000,520,C,'node'),CX,780,t,0,0.4,start=0.9)
    type_text(f,'> /\\d{5}/.test("123456")',85,620,t,0.1,40,'mono',40,WH)
    pop(f,text_img('true','mono',50,R),130,690,t,0.9,0.3)
    type_text(f,'> /^\\d{5}$/.test("123456")',85,790,t,1.6,40,'mono',40,WH)
    pop(f,text_img('false','mono',50,G),140,860,t,2.5,0.3)
    type_text(f,'> /^\\d{5}$/.test("12345")',85,950,t,2.8,40,'mono',40,WH)
    pop(f,text_img('true','mono',50,G),130,1020,t,3.5,0.3)
    pop(f,tile(420,150,PK,'^ = start',62,kind='mono'),CX-235,1220+12*math.sin(t*5),t,0,0.4,start=0.9)
    pop(f,tile(420,150,PK,'$ = end',62,kind='mono'),CX+235,1220-12*math.sin(t*5),t,0,0.4,start=0.9)
    pop(f,tile(820,120,G,'one test caught it',58),CX+20*math.sin(t*3),1420+16*math.sin(t*4),t,0,0.4,start=0.9)
def analogy(f,t,D):
    caption(f,['A','FAST','intern'],1,V,t)
    pop(f,bot(PK,260),CX-240,760,t,0,0.45,start=0.9)
    pop(f,text_img('AI','anton',70,PK),CX-240,940,t,0.2,0.3)
    pop(f,tile(300,300,G,'YOU',90,sub='reviewer'),CX+240,760,t,0.6,0.45)
    draw_line(f,[(CX-100,760),(CX+80,760)],t,1.0,0.6,Y,10)
    pop(f,tile(380,120,C,'fast drafts',52),CX-240,1120,t,0,0.4,start=0.9)
    pop(f,tile(380,120,G,'you check',52),CX+240,1120,t,0,0.4,start=0.9)
    pop(f,tile(860,130,WH,'draft by AI, checked by you',56),CX,1330,t,2.6,0.4)
    pop(f,text_img('never ship unchecked','mont',46,Y),CX,1500,t,3.2,0.4)
WAYS=[('explain an error','reproduce the fix',PK),('write tests','make one fail',C),('read new code','run real input',Y),('draft docs','run every command',V),('regex & SQL','test edge cases',O)]
RY=[560,780,1000,1220,1440]
def row(f,t,i,t0,static):
    lab,chk,c=WAYS[i]; y=RY[i]
    els=[(chip(i+1,c,90),80,y,0),(terminal_card(440,180,c,'chat'),CX-190,y,0.1),(text_img(lab,'mont',fit_size(lab,'mont',400,46,32),WH),CX-190,y+22,0.2),
         (tile(480,180,G,'CHECK IT',48,sub=chk),CX+290,y,0.7)]
    for im,x,yy,d in els:
        if static: paste(f,im,x,yy)
        elif d==0 and t>t0+0.6: paste(f,im,x,yy,scale=1+0.12*math.sin((t-t0)*7))
        else: pop(f,im,x+(shake(t,t0+1.4,t0+2.0,8) if d==0.7 else 0),yy,t,t0+d,0.4)
def rows(f,t,n):
    for i in range(n): row(f,t,i,0,True)
    row(f,t,n,0.1,False)
    for i in range(n+1,5): paste(f,tile(860,110,GR,'next way...',44,filled=False),CX+50,RY[i])
def foot(f,t,txt):
    pop(f,text_img(txt,'mont',42,L),CX+18*math.sin(t*3),1600+14*math.sin(t*4),t,1.8,0.4)
def d1(f,t,D): caption(f,['Way','1:','ERRORS'],2,PK,t); rows(f,t,0); foot(f,t,'paste the error, then verify')
def d2(f,t,D): caption(f,['Way','2:','TESTS'],2,C,t); rows(f,t,1); foot(f,t,'a test that never fails proves nothing')
def d3(f,t,D): caption(f,['Way','3:','READ','code'],2,Y,t); rows(f,t,2); foot(f,t,'ask what it does, then run it')
def d4(f,t,D): caption(f,['Way','4:','DOCS'],2,V,t); rows(f,t,3); foot(f,t,'copy-paste every command once')
def d5(f,t,D): caption(f,['Way','5:','REGEX','& SQL'],2,O,t); rows(f,t,4); foot(f,t,'like 123456 for a ZIP regex')
def vote(f,t,dly=0.0,shk=True):
    pop(f,tile(940,180,WH,'DO YOU USE AI DAILY?',76),CX,660,t,0,0.45,start=0.9)
    pop(f,tile(420,260,G,'1',140,sub='daily'),CX-240+(shake(t,1.4,2.1,10) if shk else 0),960,t,0.4,0.4)
    pop(f,tile(420,260,PK,'2',140,sub='not yet'),CX+240+(shake(t,2.1,2.8,10) if shk else 0),960,t,0.8,0.4)
    pop(f,tile(820,140,C,'type 1 or 2 below',66),CX,1260+(14*math.sin(t*5) if not shk else 0),t,1.2,0.4)
def q(f,t,D):
    caption(f,['Quick','VOTE'],1,Y,t); vote(f,t)
    pop(f,text_img('1 = daily   2 = not yet','anton',76,Y),CX,1450,t,2.0,0.4)
    pop(f,bot(C,180),CX,1620,t,2.4,0.4)
def recap(f,t,D):
    caption(f,['AI','in','3','STEPS'],3,G,t)
    for i,(txt,c) in enumerate([('ASK AI',PK),('CHECK THE ANSWER',Y),('RUN IT, THEN SHIP',G)]):
        y=620+i*250; t0=0.1+i*0.9
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,40),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('errors, tests, code, docs, regex/SQL','mont',42,C),CX,1430,t,2.8,0.4)
    pop(f,tile(560,100,G,'check every answer',48),CX,1570,t,3.2,0.4)
def cta(f,t,D):
    caption(f,['Your','ANSWER?'],1,Y,t); vote(f,t,shk=False)
    pop(f,text_img('send this to a dev friend who uses AI','mont',40,Y),CX,1450+10*math.sin(t*4),t,1.6,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'d1':d1,'d2':d2,'q':q,'d3':d3,'d4':d4,'d5':d5,'recap':recap,'cta':cta}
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
