import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-git-vs-github'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; O=P['orange']; C=P['cyan']; V=P['violet']; G=P['green']; R=P['red']; WH=P['white']; L=P['lime']; K=P['pink']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def hook(f,t,D):  # opener: comparison topic tiles + failing terminal at frame 0
    caption(f,['GIT','vs','GITHUB'],0,O,t)
    pop(f,tile(420,150,O,'Git',80,sub='on your laptop'),CX-240,600,t,0,0.4,start=0.95)
    pop(f,tile(420,150,V,'GitHub',72,sub='a website'),CX+240,600,t,0,0.4,start=0.95)
    pop(f,terminal_card(1000,330,O,'terminal'),CX,900,t,0,0.4,start=0.95)
    mono(f,'$ git push',60,860,46,WH); mono(f,'fatal: No configured',60,930,46,R,True); mono(f,'push destination.',60,995,46,R,True)
    pop(f,tile(700,170,R,'PUSH FAILED',84),CX+shake(t,1.5,2.7),1230,t,0,0.4,start=0.9)
    pop(f,tile(820,120,C,'but Git is installed?',54),CX,1450,t,0,0.4,start=0.9)
def tryit(f,t,D):
    caption(f,['First','PUSH,','new','project'],1,O,t)
    pop(f,terminal_card(1000,560,O,'terminal'),CX,860,t,0,0.4,start=0.9)
    type_text(f,'$ git init',60,680,t,0.1,30,'mono',44,WH)
    type_text(f,'$ git commit -m "first commit"',60,750,t,0.5,40,'mono',40,WH)
    type_text(f,'$ git push',60,830,t,1.4,30,'mono',44,WH)
    type_text(f,'fatal: No configured',60,910,t,1.9,40,'mono',44,R)
    type_text(f,'push destination.',60,970,t,2.4,40,'mono',44,R)
    pop(f,tile(760,130,V,'commits saved locally',54),CX,1270,t,0,0.4,start=0.9)
    pop(f,tile(640,140,R,'NOWHERE TO PUSH',62),CX+shake(t,3.2,4.0,12),1450,t,2.9,0.4)
def why(f,t,D):
    caption(f,['Two','DIFFERENT','things'],1,C,t)
    pop(f,tile(420,260,O,'Git',100,sub='a tool'),CX-240,760,t,0,0.4,start=0.9)
    pop(f,tile(420,260,V,'GitHub',80,sub='a website'),CX+240,760,t,0.5,0.4)
    pop(f,tile(500,140,R,'NOT THE SAME',60),CX+shake(t,1.6,2.4,12),1080,t,1.2,0.4)
    pop(f,text_img('one program, one service','mont',52,WH),CX,1280,t,1.8,0.4)
    pop(f,tile(820,110,C,'same name start, different jobs',48),CX,1460,t,0.2,0.4)
def analogy(f,t,D):
    caption(f,['CAMERA','roll','vs','CLOUD'],0,O,t)
    pop(f,tile(440,300,O,'CAMERA ROLL',56,sub='= Git'),CX-240,780,t,0,0.45,start=0.9)
    pop(f,tile(440,300,C,'CLOUD ALBUM',56,sub='= GitHub'),CX+240,780,t,1.9,0.45)
    pop(f,text_img('saved on your phone','mont',46,WH),CX-240,1000,t,0.6,0.4)
    pop(f,text_img('shared online','mont',46,WH),CX+240,1000,t,2.4,0.4)
    pop(f,tile(860,140,V,'PHOTOS = COMMITS',62),CX,1260,t,0.3,0.4)
    pop(f,tile(860,120,L,'album = remote repo',54),CX,1450,t,2.9,0.4)
def analogy2(f,t,D):
    caption(f,['Upload','is','a','SEPARATE','step'],3,C,t)
    pop(f,tile(320,200,O,'PHONE',64,sub='saved'),CX-280,760,t,0,0.4,start=0.9)
    draw_line(f,[(CX-110,760),(CX+110,760)],t,1.4,0.6,WH)
    pop(f,tile(320,200,C,'CLOUD',64,sub='empty' if t<2.6 else 'synced'),CX+280,760,t,0,0.4,start=0.9)
    pop(f,tile(560,130,P['yellow'],'UPLOAD = git push',56),CX,1000,t,1.6,0.4)
    pop(f,tile(820,140,R if t<2.6 else G,'NO ALBUM, NO UPLOAD' if t<2.6 else 'ALBUM LINKED, UPLOADED',54),CX,1260,t,0.4,0.4)
    pop(f,text_img('git push needs somewhere to send','mont',46,WH),CX,1450,t,3.0,0.4)
def q(f,t,D):  # FB mid-runtime comment question
    caption(f,['Quick','QUESTION'],1,K,t)
    pop(f,tile(900,220,K,'WHICH CAME FIRST?',80),CX,720,t,0,0.45,start=0.9)
    pop(f,tile(400,220,O,'Git',100),CX-220+shake(t,2.4,3.2,10),1030,t,0.7,0.4)
    pop(f,tile(400,220,V,'GitHub',80),CX+220+shake(t,2.8,3.6,10),1030,t,1.0,0.4)
    pop(f,tile(820,130,WH,'comment ONE word',62),CX,1340,t,1.6,0.4)
    pop(f,text_img('Git or GitHub?','anton',90,P['yellow']),CX,1540,t,2.2,0.4)
def d1(f,t,D):
    caption(f,['What','GIT','does'],1,O,t)
    pop(f,chip(1,WH,100),110,640,t,0,0.35,start=0.9)
    pop(f,tile(760,190,O,'Git = history',70,sub='on your own computer'),CX+60,640,t,0,0.4,start=0.9)
    for i,(m,c) in enumerate([('a1f3  first commit',C),('b72c  add login',L),('d09e  fix typo',P['yellow'])]):
        pop(f,tile(760,110,c,m,46,kind='mono'),CX+60,880+i*140,t,0.8+i*0.6,0.4)
    pop(f,tile(560,130,V,'WORKS OFFLINE',60),CX,1410,t,2.7,0.4)
    pop(f,text_img('Git or GitHub first? comment','mont',40,K),CX,1580,t,0.2,0.4)
def d2(f,t,D):
    caption(f,['What','GITHUB','does'],1,V,t)
    pop(f,chip(1,P['grey'],80),110,560,t,0,0.3,start=0.9); pop(f,tile(560,90,O,'Git = history',44),CX+20,560,t,0,0.3,start=0.9)
    pop(f,chip(2,WH,100),110,760,t,0,0.35,start=0.9)
    pop(f,tile(760,190,V,'GitHub = hosting',66,sub='a website for your repos'),CX+60,760,t,0,0.4,start=0.9)
    pop(f,terminal_card(860,300,V,'github.com/you/app'),CX,1080,t,0.6,0.4)
    if t>=0.9: mono(f,'app  (copy of your repo)',140,1090,40,WH)
    for i,(n,c) in enumerate([('SHARE',C),('BACKUP',L),('TEAMWORK',P['yellow'])]):
        pop(f,tile(290,120,c,n,46),CX-310+i*310,1390,t,1.6+i*0.5,0.4)
def d3(f,t,D):
    caption(f,['The','LINK:','origin'],1,C,t)
    pop(f,chip(3,WH,100),110,620,t,0,0.35,start=0.9)
    pop(f,tile(400,200,O,'Git',80,sub='your laptop'),CX-200,800,t,0,0.4,start=0.9)
    pop(f,tile(400,200,V,'GitHub',70,sub='origin'),CX-200,1300,t,0.3,0.4)
    draw_line(f,[(CX-200,910),(CX-200,1190)],t,0.8,0.5,C)
    pop(f,tile(360,120,G,'git push',52,kind='mono'),CX+250,960,t,1.4,0.4)
    pop(f,tile(360,120,P['yellow'],'git pull',52,kind='mono'),CX+250,1140,t,2.1,0.4)
    pop(f,tile(380,120,C,'REMOTE',56),CX+250,1320,t,2.9,0.4)
    pop(f,text_img('remote "origin" = the link','mono',44,WH),CX,1540,t,3.3,0.4)
def fix(f,t,D):  # 2026-10-25 tech expert FIX: GitHub's 3-line order (plain git init may create master)
    caption(f,['The','FIX'],1,G,t)
    pop(f,terminal_card(1000,560,G,'terminal'),CX,860,t,0,0.4,start=0.9)
    type_text(f,'$ git remote add origin <url>',60,680,t,0.1,40,'mono',40,WH)
    type_text(f,'$ git branch -M main',60,760,t,1.2,40,'mono',40,P['yellow'])
    type_text(f,'$ git push -u origin main',60,840,t,2.3,40,'mono',40,WH)
    type_text(f,"branch 'main' set up to track",60,925,t,3.2,50,'mono',38,G)
    type_text(f,"'origin/main'.",60,980,t,3.6,50,'mono',38,G)
    pop(f,text_img('# plain git init may create "master"','mono',36,P['pink']),CX,1075,t,1.2,0.4)
    pop(f,tile(620,120,O,'1. ADD REMOTE',54),CX,1230,t,0,0.4,start=0.9)
    pop(f,tile(620,120,P['yellow'],'2. RENAME TO MAIN',54),CX,1370,t,1.2,0.4)
    pop(f,tile(620,120,G,'3. PUSH -U',54),CX,1510,t,2.3,0.4)
def recap(f,t,D):
    caption(f,['Git','vs','GitHub','in','3'],4,O,t)
    for i,(txt,c) in enumerate([('GIT SAVES HISTORY',O),('GITHUB SHARES IT',V),('REMOTE CONNECTS THEM',C)]):
        y=660+i*250; t0=0.1+i*1.3
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,50),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('git push -u origin main','mono',46,G),CX,1450,t,3.8,0.4)
def cta(f,t,D):
    caption(f,['Comment','ONE','word'],1,K,t)
    pop(f,tile(900,200,K,'WHICH CAME FIRST?',76),CX,720,t,0,0.45,start=0.9)
    sc=0.03*math.sin(t*4)
    pop(f,tile(400,220,O,'Git',100),CX-220,1010,t,0.4,0.4)
    pop(f,tile(400,220,V,'GitHub',80),CX+220,1010,t,0.7,0.4)
    pop(f,tile(820,130,WH,'Git or GitHub?',66),CX+shake(t,2.0,2.8,10),1300,t,1.2,0.4)
    pop(f,text_img('git push needs a remote','mono',44,G),CX,1500,t,0.3,0.4)
SC={'hook':hook,'tryit':tryit,'why':why,'analogy':analogy,'analogy2':analogy2,'q':q,'d1':d1,'d2':d2,'d3':d3,'fix':fix,'recap':recap,'cta':cta}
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
