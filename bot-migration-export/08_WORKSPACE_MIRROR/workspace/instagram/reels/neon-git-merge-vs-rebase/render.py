import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-git-merge-vs-rebase'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2
GIT=P['orange']
def node(lbl,c,sz=120): return tile(sz,sz,c,lbl,int(sz*0.5),r=sz//2)
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def hook(f,t,D):
    caption(f,['GIT','MERGE','vs','REBASE'],0,GIT,t)
    pop(f,tile(230,170,GIT,'GIT',70),CX-330,560,t,0,0.45,start=0.85)
    pop(f,text_img('PUSH FAILS','anton',118,P['white']),CX+120,560,t,0,0.45,start=0.85)
    pop(f,terminal_card(980,470,P['red'],'terminal  ~/app'),CX,915,t,0,0.4,start=1.0)
    mono(f,'$ git push',90,775,56,P['white'])
    mono(f,'! [rejected]',90,870,88,P['red'],True)
    mono(f,'main -> main (fetch first)',90,965,46,P['orange'])
    mono(f,'error: failed to push some refs',90,1045,42,P['red'])
    pop(f,tile(820,160,P['red'],'PUSH REJECTED',80),CX+shake(t,1.5,3.0),1270,t,1.5,0.4)
    pop(f,tile(380,170,P['cyan'],'MERGE',70),CX-230,1490,t,3.6,0.45)
    pop(f,tile(380,170,P['lime'],'REBASE',70),CX+230,1490,t,4.1,0.45)
    pop(f,text_img('?','anton',130,P['yellow']),CX,1490,t,4.5,0.4)
def tryit(f,t,D):
    caption(f,['Remote','has','NEW','work'],2,P['yellow'],t)
    pop(f,terminal_card(980,330,P['yellow'],'git hint'),CX,700,t,0,0.4,start=0.9)
    type_text(f,'hint: Updates were rejected',80,620,t,0.2,40,'mono',42,P['yellow'])
    type_text(f,'because the remote contains',80,690,t,0.9,40,'mono',42,P['white'])
    type_text(f,'work that you do not have locally.',80,760,t,1.6,40,'mono',38,P['white'])
    pop(f,tile(400,180,P['pink'],'TEAMMATE',58,sub='pushed B'),CX-250,1060,t,0.1,0.45)
    pop(f,tile(400,180,P['cyan'],'YOU',66,sub='committed C'),CX+250,1060,t,0.5,0.45)
    draw_line(f,[(CX-250,1150),(CX-250,1230),(CX,1230),(CX,1290)],t,2.6,0.5,P['pink'])
    draw_line(f,[(CX+250,1150),(CX+250,1230),(CX,1230)],t,2.8,0.5,P['cyan'])
    pop(f,tile(820,170,P['yellow'],'PULL FIRST: 2 WAYS',70),CX,1400,t,3.2,0.45)
def analogy(f,t,D):
    caption(f,['Like','a','SHARED','NOTEBOOK'],2,P['pink'],t)
    for i,(lbl,c,t0) in enumerate([('PAGE A',P['grey'],0.2),('PAGE B',P['pink'],2.2),('PAGE C',P['cyan'],2.9)]):
        pop(f,tile(290,330,c,lbl,52,sub=['shared','teammate','you'][i]),CX-320+i*320,700,t,t0,0.45)
    pop(f,tile(440,300,P['cyan'],'MERGE',70,sub='staple + note'),CX-245,1150,t,4.6,0.45)
    if t>=5.9: slide(f,chat_bubble('note: merged B + C',P['cyan'],size=40),CX-245,935,t,5.9,0.4,fromy=50)
    pop(f,tile(440,300,P['lime'],'REBASE',70,sub='rewrite after B'),CX+245,1150,t,7.2,0.45)
    pop(f,tile(900,150,P['violet'],'SAME CODE, DIFFERENT HISTORY',52),CX,1450,t,8.6,0.45)
def diagram(f,t,D):
    caption(f,['How','HISTORY','looks'],1,GIT,t)
    pop(f,chip(1,P['white'],90),CX-340,560,t,0.0,0.35)
    pop(f,node('A',P['grey']),CX,560,t,0.2,0.4)
    draw_line(f,[(CX,625),(CX,1045)],t,1.0,0.8,P['grey'],8) if t<5.6 else None
    pop(f,chip(2,P['white'],90),CX-340,760,t,2.5,0.35)
    draw_line(f,[(CX,620),(CX,660),(CX-200,660),(CX-200,700)],t,2.6,0.4,P['pink'])
    pop(f,node('B',P['pink']),CX-200,760,t,2.9,0.4)
    draw_line(f,[(CX,660),(CX+200,660),(CX+200,700)],t,3.6,0.4,P['cyan'])
    pop(f,node('C',P['cyan']),CX+200,760,t,3.9,0.4)
    pop(f,tile(820,200,P['grey'],'SHARED START: A',66,sub='same commit on both laptops'),CX,1150,t,0.2,0.45,fade=max(0,min(1,(5.6-t)/0.3)))
    pop(f,chip(3,P['white'],90),CX,920,t,5.6,0.35)
    L=CX-250; Rx=CX+250
    pop(f,tile(400,130,P['cyan'],'MERGE',60),L,1000,t,5.8,0.4)
    pop(f,node('B',P['pink'],100),L-90,1150,t,6.2,0.35); pop(f,node('C',P['cyan'],100),L+90,1150,t,6.4,0.35)
    draw_line(f,[(L-90,1200),(L,1260)],t,7.0,0.4,P['violet']); draw_line(f,[(L+90,1200),(L,1260)],t,7.0,0.4,P['violet'])
    pop(f,node('M',P['violet'],110),L,1310,t,7.4,0.4)
    pop(f,tile(420,110,P['violet'],'+1 MERGE COMMIT',40),L,1450,t,7.8,0.4)
    pop(f,tile(400,130,P['lime'],'REBASE',60),Rx,1000,t,9.6,0.4)
    pop(f,node('B',P['pink'],100),Rx,1150,t,10.0,0.35)
    draw_line(f,[(Rx,1200),(Rx,1255)],t,10.6,0.4,P['lime'])
    pop(f,node("C'",P['cyan'],110),Rx,1310,t,10.9,0.4)
    pop(f,tile(420,110,P['lime'],'ONE STRAIGHT LINE',40),Rx,1450,t,11.6,0.4)
    pop(f,tile(900,120,P['yellow'],"C' = C REPLAYED ON TOP OF B",46),CX,1600,t,12.4,0.4)
def fix(f,t,D):
    caption(f,['Pull','with','REBASE'],2,P['lime'],t)
    pop(f,terminal_card(980,520,P['lime'],'terminal  ~/app'),CX,820,t,0,0.45,start=0.9)
    type_text(f,'$ git pull --rebase',80,630,t,0.0,26,'mono',52,P['white'])
    type_text(f,'Successfully rebased and',80,715,t,1.0,30,'mono',46,P['lime'])
    type_text(f,'updated refs/heads/main.',80,780,t,1.7,30,'mono',46,P['lime'])
    type_text(f,'$ git push',80,870,t,2.6,26,'mono',52,P['white'])
    type_text(f,'f1a8716..32ff1ef  main -> main',80,955,t,3.2,30,'mono',42,P['lime'])
    pop(f,tile(600,160,P['lime'],'PUSH OK',80),CX,1210,t,4.3,0.45,fade=max(0,min(1,(7.6-t)/0.3)))
    pop(f,tile(900,160,P['cyan'],'REBASE ONLY YOUR LOCAL COMMITS',48),CX,1210,t,7.7,0.45)
    pop(f,tile(940,200,P['red'],'NEVER REBASE SHARED COMMITS',52,sub='already pulled by others'),CX+shake(t,6.3,7.0,12),1450,t,5.9,0.45)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,GIT,t)
    for i,(txt,c,n) in enumerate([('MERGE KEEPS HISTORY',P['cyan'],'1'),('REBASE = STRAIGHT',P['lime'],'2'),("DON'T REBASE SHARED",P['red'],'3')]):
        y=660+i*240; t0=0.2+i*1.3
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',780,80,70),r=100),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],130),95,y,t,t0+0.15,0.4)
    pop(f,tile(300,150,GIT,'GIT',70),CX,1450,t,4.2,0.4)
    pop(f,text_img('MERGE vs REBASE','anton',90,P['white']),CX,1610,t,5.0,0.4)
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
