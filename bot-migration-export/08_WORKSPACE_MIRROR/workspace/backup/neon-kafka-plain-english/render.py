import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-kafka-plain-english'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2
SV=[('EMAIL',P['cyan']),('STOCK',P['lime']),('BILLING',P['orange'])]
def hook(f,t,D):
    caption(f,['KAFKA','in','plain','English'],0,P['violet'],t)
    pop(f,tile(260,200,P['violet'],'KAFKA',64),CX-310,580,t,0,0.45,start=0.85)
    pop(f,text_img('EXPLAINED','anton',120,P['white']),CX+150,580,t,0,0.45,start=0.85)
    pop(f,terminal_card(980,360,P['pink'],'terminal  checkout'),CX,900,t,0,0.4,start=1.0)
    for txt,sz,c,y,g in [('POST /checkout',56,P['white'],820,False),('email-service: timeout',50,P['orange'],905,False),('500 ORDER FAILED',84,P['red'],1005,True)]:
        im=text_img(txt,'mono',sz,c,g); paste(f,im,100+im.width/2/S,y)
    for i,(n,c) in enumerate(SV):
        x=CX-320+i*320
        if i==0:
            col=P['red'] if t>=1.5 else c
            paste(f,tile(280,150,col,n,56,sub='SLOW' if t>=1.5 else None),x+shake(t,1.5,3.0),1250)
        else: paste(f,tile(280,150,c,n,56),x,1250)
    pop(f,tile(900,150,P['red'],'1 SLOW SERVICE = NO ORDER',58),CX+shake(t,4.2,5.0,14),1460,t,3.8,0.45)
def tryit(f,t,D):
    caption(f,['Direct','CALLS'],1,P['orange'],t)
    pop(f,tile(380,150,P['pink'],'CHECKOUT',66),CX,620,t,0,0.45)
    for i,(n,c) in enumerate(SV):
        x=CX-330+i*330; t0=0.6+i*0.5
        draw_line(f,[(CX,700),(CX,770),(x,770),(x,860)],t,t0,0.5,c)
        down=(i==0 and t>=3.0)
        pop(f,tile(290,150,P['red'] if down else c,n,56,sub='DOWN' if down else None),x+(shake(t,3.0,3.8) if i==0 else 0),935,t,t0+0.4,0.4)
    pop(f,terminal_card(980,220,P['orange'],'log'),CX,1200,t,1.6,0.4)
    type_text(f,'email: connection refused',90,1205,t,2.4,26,'mono',50,P['red'])
    pop(f,tile(700,150,P['red'],'ORDER BREAKS',74),CX+shake(t,4.4,5.2,14),1450,t,4.0,0.45)
def analogy(f,t,D):
    caption(f,['Like','a','GROUP','CHAT'],2,P['yellow'],t)
    pop(f,terminal_card(980,760,P['yellow'],'team chat'),CX,930,t,0,0.45,start=0.9)
    b=chat_bubble('Order #42 placed!',P['pink'],size=54)
    if t>=0.1: slide(f,b,990-b.width/2/S+30,690,t,0.1,0.3,fromy=60)
    for i,(nm,c,t0) in enumerate([('Email: seen',P['cyan'],2.6),('Stock: seen',P['lime'],3.4),('Billing: seen later',P['orange'],4.2)]):
        bb=chat_bubble(nm,c,size=48)
        if t>=t0: slide(f,bb,90+bb.width/2/S-30,830+i*130,t,t0,0.4,fromy=60)
    pop(f,tile(820,150,P['lime'],'POST ONCE, READ ANYTIME',58),CX,1470,t,5.4,0.45)
def diagram(f,t,D):
    caption(f,['How','KAFKA','works'],1,P['violet'],t)
    pop(f,tile(380,170,P['pink'],'PRODUCER',62,sub='checkout'),CX,600,t,0,0.45)
    pop(f,chip(1,P['white'],90),CX-210,520,t,0.3,0.35)
    if 1.2<=t: slide(f,chat_bubble('order placed',P['yellow'],size=44),CX+300,720,t,1.2,0.4,fromx=-120,fromy=0)
    draw_line(f,[(CX,690),(CX,770)],t,2.4,0.4,P['violet'])
    pop(f,terminal_card(980,420,P['violet'],'topic: orders'),CX,990,t,3.0,0.45)
    pop(f,chip(2,P['white'],90),CX+470,780,t,5.3,0.35)
    rows=[(4,P['violet']),(3,P['pink']),(5,P['cyan'])]
    for r,(n,c) in enumerate(rows):
        y=900+r*105; t0=5.4+r*0.7
        if t>=t0: paste(f,text_img(f'P{r}','mono',52,P['white'],False),CX-430,y-28)
        for k in range(n): pop(f,tile(100,80,c,str(k),40),CX-280+k*120,y,t,t0+k*0.12,0.3)
    for i,(n,c,off,x) in enumerate([('EMAIL',P['cyan'],'stopped at 2',CX-250),('STOCK',P['lime'],'stopped at 4',CX+250)]):
        t0=9.2+i*0.9
        draw_line(f,[(CX,1200),(CX,1260),(x,1260),(x,1320)],t,t0,0.5,c)
        pop(f,tile(440,190,c,n,64,sub=off if t>=12.0 else 'consumer group'),x,1420,t,t0+0.4,0.45)
    pop(f,chip(3,P['white'],90),CX-470,1330,t,9.5,0.35)
    pop(f,tile(760,120,P['yellow'],'EACH READS AT ITS OWN PACE',48),CX,1610,t,13.0,0.4)
def fix(f,t,D):
    caption(f,['Checkout','just','PUBLISHES'],2,P['lime'],t)
    pop(f,terminal_card(980,400,P['lime'],'terminal  checkout'),CX,780,t,0,0.45,start=0.9)
    pop(f,tile(300,140,P['violet'],'KAFKA',60),CX,1440,t,0.05,0.35,fade=max(0,min(1,(7.5-t)/0.3)))
    type_text(f,'POST /checkout',80,680,t,0.0,30,'mono',52,P['white'])
    type_text(f,'publish -> orders',80,770,t,1.1,24,'mono',52,P['lime'])
    type_text(f,'200 OK  order saved',80,860,t,2.2,24,'mono',52,P['lime'])
    up=t>=6.2
    pop(f,tile(400,170,P['lime'] if up else P['red'],'EMAIL',62,sub='back up' if up else 'down'),CX-260+(0 if up else shake(t,3.4,4.2)),1150,t,3.2,0.4)
    draw_line(f,[(CX-50,1150),(CX+50,1150)],t,4.6,0.4,P['cyan'])
    pop(f,tile(400,170,P['cyan'],'CATCHES UP',58,sub='reads missed events'),CX+260,1150,t,4.9,0.45)
    pop(f,tile(820,190,P['violet'],'KEPT 7 DAYS',80,sub='default retention'),CX,1440,t,7.6,0.45)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,P['violet'],t)
    for i,(txt,c,n) in enumerate([('PRODUCERS WRITE',P['pink'],'1'),('TOPICS STORE',P['violet'],'2'),('CONSUMERS READ',P['cyan'],'3')]):
        y=660+i*240; t0=0.2+i*1.2
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',780,80,70),r=100),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],130),95,y,t,t0+0.15,0.4)
    pop(f,tile(300,150,P['violet'],'KAFKA',64),CX,1450,t,3.9,0.4)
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
    with Pool(8) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
