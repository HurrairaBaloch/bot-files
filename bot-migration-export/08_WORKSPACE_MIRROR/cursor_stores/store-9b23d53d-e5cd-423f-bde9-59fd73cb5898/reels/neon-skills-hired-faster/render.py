import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-skills-hired-faster'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; PK=P['pink']; C=P['cyan']; G=P['green']; Y=P['yellow']; R=P['red']; WH=P['white']; GR=P['grey']; V=P['violet']; L=P['lime']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def big(f,txt,y,c,t,t0=0,start=1.0,mx=980,sz=120):
    pop(f,text_img(txt,'anton',fit_size(txt,'anton',mx,sz,60),c),CX,y,t,t0,0.4,start=start)
def hook(f,t,D):
    caption(f,['Skills','that','get','you','HIRED'],4,C,t)
    big(f,'100 APPLICATIONS,',500,WH,t,sz=130)
    pop(f,text_img('0 REPLIES?','anton',140,R),CX,640,t,-1,0.4,start=1.0) if t<2.4 else paste(f,text_img('0 REPLIES?','anton',140,R),CX,640,scale=1+0.05*math.sin((t-2.4)*6))
    pop(f,terminal_card(1000,300,O,'resume.pdf'),CX,900,t,0,0.4,start=1.0)
    mono(f,'Skills: HTML, CSS, JavaScript',80,870,38,WH)
    mono(f,'Project link: localhost:3000',80,940,38,R)
    pop(f,tile(900,150,R,'NO ONE CAN OPEN IT',78),CX+shake(t,1.5,2.4),1160,t,0,0.4,start=1.0)
    pop(f,tile(860,120,G,'Git + SQL + a live link',58),CX+(14*math.sin(t*3) if t>2.2 else 0),1350+(10*math.sin(t*4) if t>2.2 else 0),t,0,0.4,start=1.0)
    pop(f,text_img('6 skills, in order','mont',48,Y),CX-(16*math.sin(t*3) if t>2.2 else 0),1500,t,0,0.4,start=1.0)
    pop(f,tile(250,76,R,'0 replies',38),890,872,t,3.6,0.4)
    pop(f,tile(860,100,C,'Git, SQL, cloud, debug, test, ship',46),CX,1630,t,2.0,0.4)
def tryit(f,t,D):
    caption(f,['Try','IT','yourself'],1,O,t)
    pop(f,terminal_card(1000,420,O,"recruiter's laptop"),CX,780,t,0,0.4,start=0.9)
    type_text(f,'$ curl http://localhost:3000',80,640,t,0.1,32,'mono',38,WH)
    pop(f,text_img('curl: (7) Failed to connect','mono',42,R),CX-130,740,t,1.2,0.3)
    pop(f,text_img('to localhost port 3000','mono',42,R),CX-200,800,t,1.4,0.3)
    pop(f,text_img('Could not connect to server','mono',38,R),CX-150,870,t,1.6,0.3)
    pop(f,tile(440,200,C,'YOUR laptop',56,sub='app running'),CX-240,1180,t,0,0.4,start=0.9)
    pop(f,tile(440,200,R,'THEIR laptop',56,sub='nothing on :3000'),CX+240,1180,t,2.0,0.4)
    pop(f,text_img('localhost = this machine','mont',50,Y),CX+16*math.sin(t*3),1400,t,2.8,0.4)
    pop(f,tile(620,100,L,'so: deploy it',50),CX,1550+10*math.sin(t*4),t,3.4,0.4)
def analogy(f,t,D):
    caption(f,['A','CHEF','trial'],1,Y,t)
    pop(f,tile(420,260,GR,'RECIPE LIST',58,sub='skills on paper'),CX-240,760,t,0,0.45,start=0.9)
    pop(f,tile(420,260,G,'THE DISH',64,sub='a working app'),CX+240,760,t,0.8,0.45)
    draw_line(f,[(CX-20,760),(CX+20,760)],t,0.6,0.3,WH,10)
    pop(f,tile(860,140,Y,'they taste, then decide',58),CX,1100,t,1.6,0.4)
    pop(f,text_img('a live link = the dish','mont',52,C),CX+14*math.sin(t*3),1300,t,2.4,0.4)
    pop(f,tile(520,100,O,'bring the plate',48),CX,1480+10*math.sin(t*4),t,3.0,0.4)
SK=[('Git','clean commits',O),('SQL','a JOIN from memory',C),('ONE CLOUD','AWS or Azure or GCP',V),('DEBUGGING','find the exact line',Y),('TESTING','a test that catches it',L),('SHIP IT','a live link',G)]
POS=[(CX-245,580),(CX+245,580),(CX-245,830),(CX+245,830),(CX-245,1080),(CX+245,1080)]
def skill(f,t,i,t0,static):
    lab,sub,c=SK[i]; x,y=POS[i]
    els=[(tile(450,200,c,lab,64,sub=sub),x,y,0),(chip(i+1,WH,80),x-200,y-85,0.15)]
    for im,xx,yy,d in els:
        if static: paste(f,im,xx,yy)
        else: pop(f,im,xx,yy,t,t0+d,0.4)
    if static or t>t0+0.5: draw_line(f,[(x,y+100),(x,1300),(CX,1300),(CX,1380)],1 if static else t-t0-0.5,0,0.5 if not static else 0.01,c,6)
def grid(f,t,n,a,b):
    for i in range(n): skill(f,t,i,0,True)
    skill(f,t,n,0.1,False); skill(f,t,n+1,a,False)
    for i in range(n+2,6): paste(f,tile(450,200,GR,'next...',44,filled=False),POS[i][0],POS[i][1])
    done=n+2; c=G if done==6 else C
    pop(f,tile(800,150,c,f'CHECKLIST: {done}/6',66),CX+(shake(t,b,b+0.6,8) if done==6 else 0),1460,t,0,0.4,start=0.95)
def foot(f,t,txt,c=Y): pop(f,text_img(txt,'mont',40,c),CX+16*math.sin(t*3),1630+8*math.sin(t*4),t,1.6,0.4)
def d12(f,t,D): caption(f,['Skills','1','&','2'],1,O,t); grid(f,t,0,2.3,9); foot(f,t,'small commits, clear messages')
def d34(f,t,D): caption(f,['Skills','3','&','4'],1,V,t); grid(f,t,2,2.6,9); foot(f,t,'learn one cloud deeply first')
def d56(f,t,D): caption(f,['Skills','5','&','6'],1,G,t); grid(f,t,4,2.3,3.0); foot(f,t,'the live link ties it together',G)
def fix(f,t,D):
    caption(f,['The','FIX'],1,G,t)
    pop(f,terminal_card(1000,380,G,'check your live link'),CX,720,t,0,0.4,start=0.9)
    type_text(f,'$ curl -I https://example.com',80,620,t,0.1,32,'mono',38,WH)
    pop(f,text_img('HTTP/2 200','mono',60,G),220,710,t,1.1,0.3)
    pop(f,text_img('(swap in your deployed URL)','mont',34,GR),CX,800,t,1.4,0.3)
    for k,(lab,c) in enumerate([('1 DEPLOY',C),('2 CHECK',Y),('3 LINK FIRST',G)]):
        pop(f,tile(310,140,c,lab,50),CX-330+k*330,1060+10*math.sin(t*5+k),t,0.2+k*0.6,0.4,start=(0.9 if k==0 else 0))
    pop(f,terminal_card(900,240,O,'resume.pdf'),CX,1340,t,1.8,0.4)
    pop(f,text_img('Live demo: your-app link','mono',38,G),CX-60,1360,t,2.4,0.3)
    pop(f,text_img('top line, before skills','mont',40,L),CX,1560,t,3.0,0.4)
def recap(f,t,D):
    caption(f,['The','LIST','in','3'],1,C,t)
    for i,(txt,c) in enumerate([('GIT + SQL',O),('ONE CLOUD',V),('DEBUG, TEST, SHIP',G)]):
        y=620+i*250; t0=0.1+i*0.9
        if t<t0 and i: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,40),r=95),CX+70,y,t,t0 if i else -1,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,(t0+0.15) if i else -1,0.4)
    pop(f,text_img('skills you can show, not list','mont',44,Y),CX,1430,t,2.6,0.4)
    pop(f,tile(560,100,C,'one live project',48),CX,1570,t,3.0,0.4)
def cta(f,t,D):
    caption(f,['My','VERDICT'],1,G,t)
    big(f,'1 LIVE PROJECT',650,G,t,0,start=0.9,sz=140)
    pop(f,text_img('beats 100 more applications','mont',56,WH),CX,820,t,0.9,0.4)
    pop(f,terminal_card(900,220,R,'inbox'),CX,1080,t,1.8,0.4)
    pop(f,text_img('100 sent, 0 replies','mono',48,R),CX-100,1105,t,2.2,0.3)
    pop(f,tile(640,110,C,'ship it, then apply',54),CX+12*math.sin(t*4),1340,t,0,0.4,start=0.9)
    pop(f,text_img('send this to a friend who is job hunting','mont',38,Y),CX,1520+8*math.sin(t*4),t,2.6,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'d12':d12,'d34':d34,'d56':d56,'fix':fix,'recap':recap,'cta':cta}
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
