import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-aws-vs-azure'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; O=P['orange']; B=(50,140,255); Y=P['yellow']; G=P['green']; R=P['red']; WH=P['white']; GR=P['grey']; C=P['cyan']; V=P['violet']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def hook(f,t,D):  # opener: comparison split + real AWS CLI error at frame 0
    caption(f,['AWS','vs','AZURE'],0,O,t)
    pop(f,terminal_card(1000,420,R,'terminal'),CX,700,t,0,0.4,start=0.95)
    mono(f,'$ aws vm create',85,615,42,WH)
    mono(f,'aws: [ERROR]: An error occurred',85,685,38,R,True); mono(f,'(ParamValidation): argument',85,740,38,R,True); mono(f,"command: Found invalid choice 'vm'",85,795,38,R,True)
    pop(f,tile(820,150,R,'"vm" IS AN AZURE WORD',66),CX+shake(t,1.5,2.4),1000,t,0,0.4,start=0.9)
    pop(f,tile(440,200,O,'AWS',90,sub='server = EC2'),CX-240,1220,t,0,0.4,start=0.95)
    pop(f,tile(440,200,B,'AZURE',84,sub='server = VM'),CX+240,1220,t,0,0.4,start=0.95)
    pop(f,text_img('same job, different name','mont',50,Y),CX,1410,t,0,0.4,start=0.95)
    pop(f,tile(700,110,WH,'which cloud first?',54),CX,1550,t,1.2,0.4)
def tryit(f,t,D):
    caption(f,['Same','job','2','NAMES'],3,Y,t)
    pop(f,terminal_card(480,520,O,'AWS console'),CX-255,820,t,0,0.4,start=0.9)
    pop(f,terminal_card(480,520,B,'Azure portal'),CX+255,820,t,0.5,0.4,start=0.9)
    type_text(f,'search: server',75,700,t,0.3,30,'mono',34,GR); type_text(f,'search: server',585,700,t,0.8,30,'mono',34,GR)
    pop(f,tile(400,150,O,'EC2',90,kind='mono'),CX-255,880,t,1.4,0.4)
    pop(f,tile(400,150,B,'Virtual',52,sub='machines'),CX+255,880,t,2.6,0.4)
    pop(f,text_img('Elastic Compute Cloud','mont',30,WH),CX-255,1010,t,1.8,0.4)
    pop(f,text_img('Azure VMs','mont',30,WH),CX+255,1010,t,3.0,0.4)
    pop(f,tile(820,140,G,'BOTH = A SERVER YOU RENT',56),CX+shake(t,3.6,4.4,10),1250,t,3.4,0.4)
    pop(f,text_img('Linux or Windows, billed per second','mont',42,WH),CX,1420,t,4.0,0.4)
    pop(f,tile(760,110,V,'same search, two clouds',52),CX,1570,t,0,0.4,start=0.9)
def phone(c,label):
    k=S; w,h=300,460; im=Image.new('RGBA',(w*k,h*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((6*k,6*k,(w-6)*k,(h-6)*k),46*k,fill=(14,14,20,255),outline=c+(255,),width=10*k)
    d.rounded_rectangle((110*k,26*k,190*k,40*k),7*k,fill=c+(255,))
    fo=font('anton',70); tw,th,b=text_size(label,fo); d.text(((w*k-tw)/2-b[0],(h*k-th)/2-b[1]),label,font=fo,fill=c+(255,))
    return glowify(im,20,0.8)
def analogy(f,t,D):
    caption(f,['Like','2','PHONE','brands'],2,B,t)
    pop(f,phone(O,'BRAND A'),CX-240,780,t,0,0.45,start=0.9)
    pop(f,phone(B,'BRAND B'),CX+240,780,t,0.4,0.45,start=0.9)
    for i,(txt,c) in enumerate([('calls',G),('photos',Y),('apps',C)]):
        pop(f,tile(280,110,c,txt,52),CX-320+i*320,1130,t,i*0.4,0.4,start=0.9)
    pop(f,tile(820,140,WH,'different names, same jobs',58),CX,1330,t,2.6,0.4)
    pop(f,text_img('learn one phone, you can use the other','mont',40,Y),CX,1500,t,3.2,0.4)
ROWS=[('SERVERS','EC2','Virtual Machines'),('STORAGE','S3','Blob Storage'),('SERVERLESS','Lambda','Functions')]
RY=[640,900,1160]
def row(f,t,i,t0,static=False):
    lab,a,z=ROWS[i]; y=RY[i]
    items=[(chip(i+1,WH,96),90,y,0),(tile(400,150,O,a,fit_size(a,'mont',350,64,36)),CX-170,y,0.15),(tile(400,150,B,z,fit_size(z,'mont',350,56,34)),CX+275,y,0.45)]
    for im,x,yy,d in items:
        if static: paste(f,im,x,yy)
        else: pop(f,im,x,yy,t,t0+d,0.4)
    if static: paste(f,text_img(lab,'mont',34,GR),CX+50,y-105)
    else: pop(f,text_img(lab,'mont',34,GR),CX+50,y-105,t,t0,0.3)
def header(f):
    paste(f,text_img('AWS','anton',60,O),CX-170,470); paste(f,text_img('AZURE','anton',60,B),CX+275,470)
def ghosts(f,t,frm):
    for i in range(frm,3): paste(f,tile(860,150,GR,'next: '+ROWS[i][0].lower(),48,filled=False),CX+50,RY[i])
def d1(f,t,D):
    caption(f,['Job','1:','SERVERS'],2,O,t); header(f); row(f,t,0,0); ghosts(f,t,1)
    pop(f,tile(820,120,Y,'a computer in the cloud',52),CX,1420+12*math.sin(t*4),t,1.6,0.4)
    pop(f,text_img('you pick CPU, RAM, OS','mont',44,WH),CX,1560,t,2.4,0.4)
def d2(f,t,D):
    caption(f,['Job','2:','STORAGE'],2,B,t); header(f); row(f,t,0,0,True); row(f,t,1,0.1); ghosts(f,t,2)
    pop(f,tile(820,120,Y,'files: images, backups, videos',50),CX,1420+12*math.sin(t*4),t,1.6,0.4)
    pop(f,text_img('pay for what you store','mont',44,WH),CX,1560,t,2.4,0.4)
def q(f,t,D):
    caption(f,['Quick','VOTE'],1,Y,t)
    pop(f,tile(900,190,WH,'WHICH CLOUD FIRST?',80),CX,700,t,0,0.45,start=0.9)
    pop(f,tile(420,260,O,'1',140,sub='AWS'),CX-240+shake(t,1.4,2.1,10),1000,t,0.4,0.4)
    pop(f,tile(420,260,B,'2',140,sub='Azure'),CX+240+shake(t,2.1,2.8,10),1000,t,0.8,0.4)
    pop(f,tile(820,140,C,'type 1 or 2 below',66),CX,1300,t,1.4,0.4)
    pop(f,text_img('1 = AWS   2 = Azure','anton',80,Y),CX,1490,t,2.0,0.4)
def d3(f,t,D):
    caption(f,['Job','3:','SERVERLESS'],2,G,t); header(f); row(f,t,0,0,True); row(f,t,1,0,True); row(f,t,2,0.1)
    pop(f,tile(820,120,G,'your code runs, no server to manage',44),CX,1400+12*math.sin(t*4),t,1.8,0.4)
    pop(f,text_img('runs on events, pay per run','mont',44,WH),CX,1550,t,2.6,0.4)
def wins(f,t,D):
    caption(f,['Each','one','WINS'],2,G,t)
    pop(f,tile(460,130,O,'AWS WINS IF',56),CX-245,600,t,0,0.4,start=0.9)
    pop(f,tile(460,130,B,'AZURE WINS IF',52),CX+245,600,t,0.2,0.4,start=0.9)
    for i,(a,z) in enumerate([(('LOCAL JOBS','ask for AWS'),('MICROSOFT','shops & Microsoft 365')),(('1st CERT','Cloud Practitioner'),('1st CERT','AZ-900 Fundamentals'))]):
        y=820+i*230
        pop(f,tile(460,190,O,a[0],58,filled=False,sub=a[1]),CX-245,y,t,0.6+i*1.2,0.4)
        pop(f,tile(460,190,B,z[0],58,filled=False,sub=z[1]),CX+245,y,t,1.2+i*1.2,0.4)
    pop(f,tile(820,130,Y,'Azure sign-in = Microsoft Entra ID',46),CX,1310,t,3.2,0.4)
    pop(f,tile(700,120,WH,'NO WRONG PICK',64),CX+shake(t,4.6,5.4,10),1480,t,4.0,0.4)
def fix(f,t,D):
    caption(f,['Learn','ONE','first'],1,Y,t)
    pop(f,terminal_card(1000,640,V,'chat'),CX,900,t,0,0.4,start=0.9)
    pop(f,chat_bubble('Which cloud do I learn first?',GR,True,42),CX+130,700,t,0.1,0.35)
    pop(f,chat_bubble('Pick one. Learn servers,',Y,False,42),CX-120,830,t,0.6,0.35)
    pop(f,chat_bubble('storage, serverless.',Y,False,42),CX-160,940,t,1.0,0.35)
    pop(f,chat_bubble('The ideas carry over.',G,False,42),CX-150,1060,t,1.5,0.35)
    pop(f,tile(820,130,G,'SKILLS TRANSFER',64),CX,1380+10*math.sin(t*4),t,2.0,0.4)
    pop(f,text_img('2nd cloud = mostly new names','mont',44,WH),CX,1540,t,2.5,0.4)
def recap(f,t,D):
    caption(f,['AWS','vs','Azure','in','3'],0,O,t)
    for i,(txt,c) in enumerate([('SERVERS: EC2 / VMs',O),('STORAGE: S3 / BLOB',B),('LAMBDA / FUNCTIONS',G)]):
        y=640+i*250; t0=0.1+i*1.0
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,66,40),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('same ideas, different names','mont',48,Y),CX,1450,t,3.2,0.4)
    pop(f,tile(560,100,WH,'start with either one',46),CX,1570,t,3.6,0.4)
def cta(f,t,D):
    caption(f,['Your','PICK?'],1,Y,t)
    pop(f,tile(900,190,WH,'WHICH CLOUD FIRST?',80),CX,680,t,0,0.45,start=0.9)
    pop(f,tile(420,260,O,'1',140,sub='AWS'),CX-240,980,t,0.3,0.4)
    pop(f,tile(420,260,B,'2',140,sub='Azure'),CX+240,980,t,0.6,0.4)
    pop(f,tile(820,140,C,'type 1 or 2 below',66),CX+shake(t,2.2,3.0,10),1280+18*math.sin(t*5),t,1.1,0.4)
    pop(f,text_img('send this to a friend picking a cloud','mont',42,Y),CX,1460+10*math.sin(t*4),t,1.8,0.4)
SC={'hook':hook,'tryit':tryit,'analogy':analogy,'d1':d1,'d2':d2,'q':q,'d3':d3,'wins':wins,'fix':fix,'recap':recap,'cta':cta}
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
