import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/proto-neon-js-float-0-1-plus-0-2'
FPS=30; T=json.load(open(D+'/work/timing.json'))
starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2
def js_tile(sz=300): return tile(sz,sz,P['yellow'],'JS',int(sz*0.42))
def hook(f,t,D):
    caption(f,['0.1','+','0.2','is','NOT','0.3'],4,P['red'],t)
    pop(f,js_tile(),CX,720,t,0,0.45,start=0.85)
    pop(f,text_img('0.1 + 0.2','anton',190,P['white']),CX,1010,t,0,0.5,start=0.85)
    pop(f,text_img('JAVASCRIPT: NOT 0.3','mont',64,P['cyan']),CX,1150,t,0,0.5,start=0.85)
    if t>=0.4: paste(f,tile(640,150,P['red'] if t>=1.5 else P['lime'],'=== 0.3',80),CX+shake(t,1.5,3.0),1340)
    pop(f,text_img('false','mono',96,P['red']),CX,1490,t,1.7,0.4)
    pop(f,tile(300,110,P['pink'],'WHY?',64),CX+330,560,t,4.0,0.4)
    pop(f,tile(260,100,P['violet'],'IEEE 754',44),CX-330,560,t,5.5,0.4)
def terminal(f,t,D):
    caption(f,['Try','it','in','the','CONSOLE'],4,P['green'],t)
    slide(f,terminal_card(980,600,P['green'],'browser console'),CX,880,t,0,0.5)
    if t>0.35:
        type_text(f,'> 0.1 + 0.2',110,720,t,0.4,10,'mono',72,P['white'])
        n=type_text(f,'0.30000000000000004',110,880,t,1.7,9,'mono',72,P['yellow'])
        if n>=19: pop(f,text_img('4','mono',72,P['red']),110+font('mono',72,800).getlength('0.3000000000000000')/S+24,930,t,1.7+19/9,0.4)
    if t<4.1: pop(f,tile(520,150,P['lime'],'RUN IT',70),CX,1360,t,0.05,0.4,fade=max(0,min(1,(4.1-t)/0.3)))
    slide(f,tile(460,150,P['cyan'],'EXPECTED',54,sub='0.3'),CX-250,1360,t,3.9,0.5,fromx=-300,fromy=0)
    slide(f,tile(460,150,P['red'],'ERROR',54,sub='0.00000000000000004'),CX+250,1360,t,5.4,0.5,fromx=300,fromy=0)
def analogy(f,t,D):
    caption(f,['Think','of','ONE','THIRD'],2,P['orange'],t)
    pop(f,tile(360,200,P['orange'],'1 ÷ 3',96),CX,640,t,0,0.45)
    draw_line(f,[(CX,745),(CX,850)],t,0.5,0.5,P['orange'])
    pop(f,terminal_card(980,240,P['orange'],'decimal'),CX,980,t,0.8,0.4)
    type_text(f,'0.33333333333',130,975,t,1.0,5.5,'mono',100,P['white'])
    slide(f,text_img('...forever','mont',88,P['pink']),CX,1200,t,3.2,0.5)
    if t>=4.6: pop(f,tile(700,160,P['red'],'NEVER EXACT',86),CX+shake(t,5.0,6.0,16),1400,t,4.6,0.45)
def binary(f,t,D):
    caption(f,['Computers','think','in','BINARY'],3,P['lime'],t)
    pop(f,tile(300,180,P['cyan'],'0.1',100,sub='decimal'),CX,640,t,0,0.45)
    draw_line(f,[(CX,735),(CX,790),(130,790),(130,850)],t,0.6,1.0,P['cyan'])
    pop(f,chip(1,P['yellow']),CX-260,640,t,0.2,0.4)
    pop(f,chip(2,P['yellow']),CX-370,1230,t,5.1,0.4)
    for i,b in enumerate('00011001'):
        pop(f,tile(104,140,P['lime'] if b=='1' else P['violet'],b,84,kind='mono'),130+i*117,930,t,1.5+i*0.3,0.35)
    pop(f,text_img('...repeats','mont',70,P['lime']),CX,1080,t,4.0,0.4)
    if t>=5.0: pop(f,tile(520,140,P['orange'],'ROUNDED',80),CX+shake(t,5.3,6.3,14),1230,t,5.0,0.45)
    pop(f,tile(250,120,P['pink'],'ERR',64,sub='0.1'),CX-340,1440,t,7.0,0.4)
    pop(f,text_img('+','anton',100,P['white']),CX-170,1440,t,7.3,0.3)
    pop(f,tile(250,120,P['pink'],'ERR',64,sub='0.2'),CX,1440,t,7.5,0.4)
    pop(f,text_img('=','anton',100,P['white']),CX+170,1440,t,7.8,0.3)
    pop(f,tile(250,120,P['red'],'BUG',64),CX+340,1440,t,8.1,0.4)
def fix(f,t,D):
    caption(f,['The','safe','FIX'],2,P['green'],t)
    slide(f,terminal_card(1000,640,P['green'],'fix.js'),CX,900,t,0,0.5)
    type_text(f,'const a = 0.1 + 0.2;',80,720,t,0.4,14,'mono',50,P['white'])
    type_text(f,'const b = 0.3;',80,800,t,1.9,14,'mono',50,P['white'])
    type_text(f,'Math.abs(a - b)',80,930,t,3.0,12,'mono',66,P['green'])
    type_text(f,'  < Number.EPSILON',80,1020,t,4.3,12,'mono',66,P['green'])
    pop(f,text_img('// true','mono',56,P['lime']),250,1135,t,6.0,0.4)
    if t<7.0:
        fd=max(0,min(1,(7.0-t)/0.3)); pop(f,terminal_card(980,300,P['cyan'],'team chat'),CX,1400,t,0.05,0.4,fade=fd)
        b1=chat_bubble('0.1+0.2 === 0.3 safe?',P['pink']); b2=chat_bubble('No! Use EPSILON',P['lime'])
        if t>=0.6: slide(f,b1,90+b1.width/2/S-30,1365,t,0.6,0.4,fromx=-120,fromy=0,fade=fd)
        if t>=2.0: slide(f,b2,990-b2.width/2/S+30,1470,t,2.0,0.4,fromx=120,fromy=0,fade=fd)
    pop(f,tile(440,150,P['orange'],'MONEY?',64,sub='use whole cents'),CX-250,1390,t,7.0,0.45)
    pop(f,tile(440,150,P['lime'],'10 + 20',64,sub='= 30 exactly'),CX+250,1390,t,8.0,0.45)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,P['yellow'],t)
    for i,(txt,c,n) in enumerate([('FLOATS = APPROX',P['cyan'],'1'),('0.1 NEVER EXACT',P['pink'],'2'),('USE A TOLERANCE',P['green'],'3')]):
        y=700+i*250; t0=0.2+i*1.6
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',760,80,70),r=100),CX+70,y,t,t0,0.5,fromx=400,fromy=0)
        slide(f,tile(130,130,P['white'],n,80,r=65),95,y,t,t0+0.15,0.4,fromx=-200,fromy=0)
    pop(f,js_tile(200),CX,1480,t,5.2,0.45)
SC={'hook':hook,'terminal':terminal,'analogy':analogy,'binary':binary,'fix':fix,'recap':recap}
XF=0.3
def render(i):
    gt=i/FPS; f=Image.new('RGBA',(W*S,H*S),(0,0,0,255))
    for sid,(s0,dur) in starts.items():
        lt=gt-s0
        if 0<=lt<dur+(XF if sid!='recap' else 0):
            lay=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); SC[sid](lay,lt,dur)
            if lt>dur:
                fade=max(0,1-(lt-dur)/XF); lay.putalpha(lay.getchannel('A').point(lambda a:int(a*fade)))
            f.alpha_composite(lay)
    return finish(f).tobytes()
if __name__=='__main__':
    N=int(TOTAL*FPS)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',D+'/work/video.mp4'],stdin=subprocess.PIPE)
    with Pool(8) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
