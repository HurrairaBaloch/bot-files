import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-4-python-errors-beginners'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; C=P['cyan']; L=P['lime']; Y=P['yellow']; V=P['violet']; G=P['green']; R=P['red']; WH=P['white']; K=P['pink']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
ERR=[('TypeError',C),('IndexError',L),('NameError',Y),('ValueError',K)]
def counter(f,t,n):  # Top-N progress row: 4 chips, done ones filled
    for i,(e,c) in enumerate(ERR):
        lab=str(i+1); col=c if i<n else P['grey']
        paste(f,tile(150,90,col,lab,54,filled=i<n),CX-330+i*220,1700)
def hook(f,t,D):  # opener: Top-N tile + python REPL with the real error at frame 0
    caption(f,['4','PYTHON','ERRORS'],1,C,t)
    pop(f,terminal_card(1000,330,C,'python3'),CX,640,t,0,0.4,start=0.95)
    mono(f,">>> print('Age: ' + 25)",60,610,44,WH); mono(f,'TypeError: can only concatenate',60,680,38,R,True); mono(f,'str (not "int") to str',60,730,38,R,True)
    pop(f,tile(760,170,R,'SCRIPT CRASHED',78),CX+shake(t,1.5,2.7),940,t,0,0.4,start=0.9)
    for i,(e,c) in enumerate(ERR):
        pop(f,tile(440,120,c,e,52,kind='mono'),CX-235+(i%2)*470,1170+(i//2)*150,t,0,0.4,start=0.9)
    pop(f,tile(700,110,V,'every beginner hits these',50),CX,1500,t,0,0.4,start=0.9)
    counter(f,t,0)
def tryit(f,t,D):
    caption(f,['Run','it:','TypeError'],2,C,t)
    pop(f,terminal_card(1000,520,C,'age.py'),CX,820,t,0,0.4,start=0.9)
    type_text(f,"age = 25",60,650,t,0.1,30,'mono',46,WH)
    type_text(f,"print('Age: ' + age)",60,720,t,0.6,30,'mono',46,WH)
    type_text(f,'TypeError: can only concatenate',60,820,t,1.6,40,'mono',38,R)
    type_text(f,'str (not "int") to str',60,870,t,2.2,40,'mono',38,R)
    pop(f,tile(330,130,Y,'"Age: "',56,sub='text'),CX-260,1300,t,0,0.4,start=0.9)
    pop(f,text_img('+','anton',110,WH),CX,1300,t,0.4,0.3)
    pop(f,tile(330,130,L,'25',70,sub='number'),CX+260,1300,t,0.6,0.4)
    pop(f,tile(560,110,R,'TypeError',54,kind='mono'),CX,1150,t,2.0,0.4)
    pop(f,tile(700,130,R,"PYTHON WON'T GUESS",58),CX+shake(t,3.6,4.4,18),1490,t,2.7,0.4)
def analogy(f,t,D):
    caption(f,['Read','it','like','a','GPS'],4,L,t)
    pop(f,tile(560,200,L,'GPS ALERT',72,sub='"wrong turn on Main St"'),CX,690,t,0,0.45,start=0.9)
    pop(f,terminal_card(1000,420,L,'traceback'),CX,1060,t,1.0,0.4)
    if t>=1.3: mono(f,'Traceback (most recent call last):',60,960,34,P['grey'])
    if t>=1.6: mono(f,'  File "age.py", line 2',60,1020,34,P['grey'])
    if t>=1.9: mono(f,'TypeError: can only concatenate...',60,1110,36,R,True)
    pop(f,tile(760,130,Y,'READ THE LAST LINE FIRST',54),CX+shake(t,3.4,4.2,10),1390,t,2.8,0.4)
    pop(f,text_img('it names the error + the line','mont',44,WH),CX,1560,t,0.3,0.4)
def err(f,t,n,name,c,code,msg,why,fixs):
    caption(f,['#'+str(n),name],1,c,t)
    pop(f,chip(n,WH,110),110,600,t,0,0.35,start=0.9)
    pop(f,tile(700,150,c,name,74,kind='mono'),CX+70,600,t,0,0.4,start=0.9)
    pop(f,terminal_card(1000,320,c,'python3'),CX,930,t,0,0.4,start=0.9)
    for i,ln in enumerate(code): type_text(f,ln,60,895+i*60,t,0.3+i*0.4,40,'mono',42,WH)
    type_text(f,msg,60,895+len(code)*60,t,1.2,45,'mono',36,R)
    pop(f,tile(860,120,O,why,52),CX,1210,t,0.8,0.4)
    pop(f,tile(860,140,G,fixs,52,kind='mono'),CX+shake(t,3.0,3.6,18),1400,t,2.4,0.4)
    pop(f,tile(420,100,V,f'{n} OF 4 DONE',50),CX,1565,t,3.7,0.45)
    counter(f,t,n)
def e1(f,t,D): err(f,t,1,'TypeError',C,["'Age: ' + 25"],'TypeError: can only concatenate str','mixed text + number',"fix: 'Age: ' + str(25)")
def e2(f,t,D): err(f,t,2,'IndexError',L,['nums = [1, 2, 3]','nums[3]'],'IndexError: list index out of range','3 items: index 0, 1, 2','fix: nums[2]  # last item')
def q(f,t,D):  # FB mid-runtime comment question
    caption(f,['Quick','QUESTION'],1,K,t)
    pop(f,tile(900,200,K,'WHICH HIT YOU FIRST?',72),CX,700,t,0,0.45,start=0.9)
    for i,(e,c) in enumerate(ERR):
        pop(f,tile(440,120,c,e,52,kind='mono'),CX-235+(i%2)*470+shake(t,1.6+i*0.3,2.2+i*0.3,8),960+(i//2)*150,t,0.3+i*0.2,0.4)
    pop(f,tile(820,130,WH,'comment ONE word',62),CX,1300,t,1.0,0.4)
    pop(f,text_img('2 down, 2 to go','mont',50,Y),CX,1480,t,0.5,0.4)
    counter(f,t,2)
def e3(f,t,D): err(f,t,3,'NameError',Y,['total = 10','print(totl)'],"NameError: name 'totl' is not defined",'a typo in a variable name',"Did you mean: 'total'?")
def e4(f,t,D): err(f,t,4,'ValueError',K,["int('abc')"],'ValueError: invalid literal for int()',"right type, wrong value","'abc' is not a number")
def fix(f,t,D):
    caption(f,['Safe','INPUT'],1,G,t)
    pop(f,terminal_card(1000,520,G,'fix.py'),CX,820,t,0,0.4,start=0.9)
    for i,(ln,c) in enumerate([("try:",V),("    n = int('abc')",WH),("except ValueError:",V),("    print('not a number')",WH)]):
        type_text(f,ln,60,640+i*70,t,0.1+i*0.45,40,'mono',44,c)
    type_text(f,'not a number',60,930,t,2.2,40,'mono',46,G)
    pop(f,tile(560,130,G,'NO CRASH',66),CX,1270,t,2.6,0.4)
    pop(f,tile(820,120,C,'try / except = plan B for bad input',46),CX,1450,t,0,0.4,start=0.9)
    counter(f,t,4)
def recap(f,t,D):
    caption(f,['Fix','ANY','error','in','3'],1,C,t)
    for i,(txt,c) in enumerate([('READ THE LAST LINE',C),('FIND THE ERROR TYPE',Y),('FIX THAT ONE LINE',G)]):
        y=640+i*240; t0=0.1+i*1.2
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,50),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('Type / Index / Name / Value','mono',44,L),CX,1420,t,3.6,0.4)
    counter(f,t,4)
def cta(f,t,D):
    caption(f,['Comment','ONE','word'],1,K,t)
    pop(f,tile(900,200,K,'WHICH HIT YOU FIRST?',72),CX,700,t,0,0.45,start=0.9)
    for i,(e,c) in enumerate(ERR):
        pop(f,tile(440,120,c,e,52,kind='mono'),CX-235+(i%2)*470,960+(i//2)*150,t,0.2+i*0.25,0.4)
    pop(f,tile(820,130,WH,'Type, Index, Name or Value?',52),CX+shake(t,2.0,2.8,10),1300,t,1.2,0.4)
    counter(f,t,4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'e1':e1,'e2':e2,'q':q,'e3':e3,'e4':e4,'fix':fix,'recap':recap,'cta':cta}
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
