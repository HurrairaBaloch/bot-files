import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-linux-folders-plain-english'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; Y=P['yellow']; V=P['violet']; C=P['cyan']; G=P['green']; R=P['red']; WH=P['white']; GR=P['grey']; PK=P['pink']; O=P['orange']; L=P['lime']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def building(c,label,sub,w=300,h=330):
    k=S; im=Image.new('RGBA',(w*k,h*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.polygon([(w*k/2,6*k),(12*k,90*k),((w-12)*k,90*k)],fill=c+(255,))
    d.rounded_rectangle((26*k,90*k,(w-26)*k,(h-8)*k),18*k,fill=(14,14,22,255),outline=c+(255,),width=9*k)
    for r in range(2):
        for q in range(3): d.rounded_rectangle(((52+q*72)*k,(112+r*48)*k,(92+q*72)*k,(140+r*48)*k),6*k,fill=c+(170,))
    fo=font('mono',58); tw,th,b=text_size(label,fo); d.text(((w*k-tw)/2-b[0],215*k-th/2-b[1]),label,font=fo,fill=c+(255,))
    fo=font('mont',30); tw,th,b=text_size(sub,fo); d.text(((w*k-tw)/2-b[0],275*k-th/2-b[1]),sub,font=fo,fill=(245,245,250,255))
    return glowify(im,18,0.8)
def hook(f,t,D):  # opener: LINUX topic tile + real bash error at frame 0
    caption(f,['LINUX','folders'],0,Y,t)
    pop(f,tile(560,150,Y,'LINUX',96),CX,560,t,0,0.4,start=1.0)
    pop(f,terminal_card(1000,300,R,'bash'),CX,820,t,0,0.4,start=1.0)
    mono(f,'$ cd /settings',85,770,46,WH)
    mono(f,'bash: cd: /settings:',85,840,44,R,True); mono(f,'No such file or directory',85,900,44,R,True)
    pop(f,tile(860,150,R,'NO /settings FOLDER',70),CX+shake(t,1.5,2.4),1090,t,0,0.4,start=1.0)
    pop(f,tile(820,170,G,'settings live in /etc',66,kind='mono'),CX,1300,t,0,0.4,start=1.0)
    pop(f,text_img('so what do the other folders hold?','mont',44,C),CX,1470,t,2.2,0.4)
    pop(f,tile(560,100,V,'a city map of Linux',46),CX,1590,t,3.0,0.4)
LS=['bin','boot','dev','etc','home','lib','media','mnt','opt','proc','root','run','sbin','srv','sys','tmp','usr','var']
KEY={'bin':Y,'etc':C,'home':L,'var':PK,'tmp':O}
def tryit(f,t,D):
    caption(f,['Type','ls','/'],1,C,t)
    pop(f,terminal_card(1000,640,C,'terminal'),CX,900,t,0,0.4,start=0.9)
    type_text(f,'$ ls /',85,640,t,0.1,20,'mono',48,WH)
    for i,n in enumerate(LS):
        col,row=i%4,i//4; x=95+col*240; y=730+row*85; tt=0.6+i*0.09
        if t>=tt:
            c=KEY.get(n,GR); hi=n in KEY and t>2.2
            paste(f,text_img(n,'mono',50 if hi else 44,c if (hi or n not in KEY) else WH,hi),x+text_img(n,'mono',50 if hi else 44,c).width/2/S,y)
    pop(f,tile(900,130,Y,'short names, one job each',58),CX,1330,t,0,0.4,start=0.9)
    pop(f,text_img('bin  etc  home  var  tmp','mono',56,L),CX,1500,t,2.4,0.4); pop(f,tile(560,100,V,'the top-level folders',46),CX,1610,t,3.6,0.4)
BL=[('/bin','tool shed',Y),('/etc','city hall',C),('/home','housing',L),('/var','records',PK),('/tmp','scratch',O)]
def analogy(f,t,D):
    caption(f,['A','CITY','map'],1,V,t)
    pos=[(CX-330,760),(CX,760),(CX+330,760),(CX-170,1140),(CX+170,1140)]
    for i,((lab,sub,c),(x,y)) in enumerate(zip(BL,pos)):
        pop(f,building(c,lab,sub),x,y,t,0.15+i*0.35,0.4)
    draw_line(f,[(CX-330,940),(CX+330,940)],t,0.4,1.2,GR,8)
    pop(f,tile(820,120,WH,'one building, one job',58),CX,1420,t,2.2,0.4)
    pop(f,text_img('the root / is the whole city','mont',44,Y),CX,1560,t,2.8,0.4)
ROW_Y=[560,770,980,1190,1400]
INFO=[('/bin','tools: ls, cp, mv',Y),('/etc','settings (text files)',C),('/home','one folder per user',L),('/var','logs & changing data',PK),('/tmp','temporary files',O)]
def rows(f,t,n,t0=0.1):
    for i in range(n+1):
        lab,txt,c=INFO[i]; y=ROW_Y[i]
        if i<n:
            paste(f,chip(i+1,c,96),95,y); paste(f,tile(250,130,c,lab,60,kind='mono'),330,y); paste(f,tile(560,130,c,txt,fit_size(txt,'mont',500,46,32),filled=False),CX+250,y)
        else:
            (pop(f,chip(i+1,c,96),95,y,t,t0,0.35) if t<t0+0.6 else paste(f,chip(i+1,c,96),95,y,scale=1+0.12*math.sin((t-t0)*7))); pop(f,tile(250,130,c,lab,60,kind='mono'),330,y,t,t0+0.15,0.4)
            pop(f,tile(560,130,c,txt,fit_size(txt,'mont',500,46,32),filled=False),CX+250+shake(t,t0+1.6,t0+2.2,8),y,t,t0+0.6,0.4)
            if i>0: draw_line(f,[(95,ROW_Y[i-1]+55),(95,y-55)],t,t0,0.4,c,8)
    for i in range(n+1,5): paste(f,tile(860,120,GR,'next stop...',44,filled=False),CX+50,ROW_Y[i])
def foot(f,t,txt,c,t0=2.2):
    if txt: pop(f,text_img(txt,'mont',46,c),CX+18*math.sin(t*3),1580+14*math.sin(t*4),t,t0,0.4)
def d1(f,t,D): caption(f,['/bin','=','TOOLS'],2,Y,t); rows(f,t,0); foot(f,t,'ls, cp and mv are programs here',WH)
def d2(f,t,D): caption(f,['/etc','=','SETTINGS'],2,C,t); rows(f,t,1); foot(f,t,'e.g. /etc/hostname, /etc/passwd',WH)
def d3(f,t,D): caption(f,['/home','=','USERS'],2,L,t); rows(f,t,2); foot(f,t,'/home/ana  /home/sam',WH)
def d4(f,t,D): caption(f,['/var','=','LOGS'],2,PK,t); rows(f,t,3); foot(f,t,'logs grow in /var/log',WH)
def d5(f,t,D): caption(f,['/tmp','=','SCRATCH'],2,O,t); rows(f,t,4); pop(f,text_img("don't keep files here",'mont',46,R),CX+18*math.sin(t*3),1580+14*math.sin(t*4),t,1.2,0.4)
def fix(f,t,D):
    caption(f,['Lost?','START','here'],1,G,t)
    pop(f,terminal_card(1000,560,G,'terminal'),CX,840,t,0,0.4,start=0.9)
    type_text(f,'$ cd /etc && pwd',85,640,t,0.1,22,'mono',46,WH)
    pop(f,text_img('/etc','mono',50,G),160,710,t,1.0,0.3)
    type_text(f,'$ ls -d /var/log',85,800,t,1.4,22,'mono',46,WH)
    pop(f,text_img('/var/log','mono',50,G),200,870,t,2.3,0.3)
    pop(f,text_img('works on any Linux with these folders','mont',34,GR),CX,1020,t,2.6,0.3)
    pop(f,tile(420,150,C,'SETTINGS',60,sub='/etc'),CX-235,1280+12*math.sin(t*5),t,0,0.4,start=0.9)
    pop(f,tile(420,150,PK,'ERRORS',60,sub='/var/log'),CX+235,1280-12*math.sin(t*5),t,0,0.4,start=0.9)
    pop(f,tile(820,110,G,'check here first',56),CX+20*math.sin(t*3),1500+16*math.sin(t*4),t,0,0.4,start=0.9)
def recap(f,t,D):
    caption(f,['Linux','in','3'],0,Y,t)
    for i,(txt,c) in enumerate([('/bin  =  TOOLS',Y),('/etc  =  SETTINGS',C),('/var  =  LOGS',PK)]):
        y=620+i*250; t0=0.1+i*1.0
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,40),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('+ /home for users, /tmp for scratch','mont',44,L),CX,1430,t,3.0,0.4)
    pop(f,tile(560,100,V,'save this map',48),CX,1570,t,3.4,0.4)
def cta(f,t,D):
    caption(f,['Your','PICK?'],1,Y,t)
    pop(f,tile(940,170,WH,'WHICH FOLDER CONFUSED YOU?',fit_size('WHICH FOLDER CONFUSED YOU?','mont',880,64,40)),CX,620,t,0,0.45,start=0.9)
    for i,(lab,c) in enumerate([('bin',Y),('etc',C),('var',PK),('tmp',O)]):
        pop(f,tile(420,170,c,lab,90,kind='mono'),CX-235+(i%2)*470,880+(i//2)*210,t,0.2+i*0.25,0.4)
    pop(f,tile(820,130,C,'comment one word',62),CX+shake(t,2.0,2.8,10),1360+14*math.sin(t*5),t,1.2,0.4)
    pop(f,text_img('send this to a friend new to Linux','mont',42,Y),CX,1530,t,1.8,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'d1':d1,'d2':d2,'d3':d3,'d4':d4,'d5':d5,'fix':fix,'recap':recap,'cta':cta}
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
