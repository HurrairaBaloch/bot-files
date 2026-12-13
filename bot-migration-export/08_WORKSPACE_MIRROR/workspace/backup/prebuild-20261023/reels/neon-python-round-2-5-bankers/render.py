import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-python-round-2-5-bankers'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2
def py_tile(sz=220): return tile(sz,sz,P['cyan'],'PY',int(sz*0.42))
def hook(f,t,D):  # opener: demo terminal at frame 0
    caption(f,['round(2.5)','is','NOT','3'],2,P['pink'],t)
    pop(f,py_tile(),CX-330,560,t,0,0.45,start=0.85)
    pop(f,text_img('PYTHON','mont',84,P['cyan']),CX+110,560,t,0,0.45,start=0.85)
    pop(f,terminal_card(980,420,P['violet'],'python3'),CX,900,t,0,0.4,start=0.9)
    paste(f,text_img('>>> round(2.5)','mono',84,P['white'],False),CX-60,860)
    paste(f,text_img('2','mono',130,P['pink']),180,1000)
    if t>=0.3: paste(f,tile(620,150,P['red'] if t>=1.5 else P['lime'],'EXPECTED 3',72),CX+shake(t,1.5,3.0),1270)
    pop(f,text_img('got 2 ?!','mont',90,P['red']),CX,1420,t,1.7,0.4)
    pop(f,tile(560,140,P['violet'],'NOT A BUG',76),CX,1570,t,3.8,0.45)
def analogy(f,t,D):
    caption(f,['A','fair','TIE','break'],2,P['orange'],t)
    pop(f,tile(240,240,P['cyan'],'A',140,sub='runner'),CX-320,680,t,0,0.45)
    pop(f,tile(240,240,P['pink'],'B',140,sub='runner'),CX+320,680,t,0.4,0.45)
    draw_line(f,[(CX-320,800),(CX-320,900),(CX-120,900)],t,1.0,0.6,P['cyan']); draw_line(f,[(CX+320,800),(CX+320,900),(CX+120,900)],t,1.0,0.6,P['pink'])
    pop(f,tile(240,140,P['yellow'],'TIE',80),CX,900,t,1.5,0.4) if t<6.4 else pop(f,tile(340,140,P['lime'],'TIE: EVEN',70),CX,900,t,6.4,0.4,start=0.8)
    if t>=2.8: pop(f,tile(760,150,P['red'],'ALWAYS A = UNFAIR',62),CX+shake(t,3.2,4.0,14),1150,t,2.8,0.45)
    draw_line(f,[(CX,1230),(CX,1340)],t,4.8,0.5,P['lime'])
    pop(f,tile(760,190,P['lime'],'PYTHON: FAIR TIE',70,sub='breaks ties by a rule'),CX,1470,t,5.3,0.45)
def rule(f,t,D):
    caption(f,['Ties','go','to','EVEN'],3,P['lime'],t)
    pop(f,chip(1,P['white'],100),CX-260,620,t,0,0.4); pop(f,tile(280,150,P['cyan'],'2.5',96),CX,620,t,0,0.45)
    draw_line(f,[(CX,700),(CX,790)],t,0.6,0.4,P['cyan'])
    pop(f,chip(2,P['white'],100),CX-330,860,t,1.0,0.4); pop(f,tile(440,140,P['yellow'],'HALFWAY?',70),CX,860,t,1.0,0.45)
    draw_line(f,[(CX-120,935),(CX-260,1020)],t,2.0,0.5,P['lime']); draw_line(f,[(CX+120,935),(CX+260,1020)],t,2.0,0.5,P['grey'])
    pop(f,tile(260,170,P['lime'],'2',110,sub='even'),CX-260,1100,t,2.6,0.45)
    pop(f,tile(260,170,P['grey'],'3',110,sub='odd'),CX+260,1100,t,3.2,0.45)
    if t>=3.8: pop(f,text_img('X','mont',110,P['red']),CX+260,1100,t,3.8,0.3)
    pop(f,tile(600,100,P['lime'],'round(2.5) = 2',56),CX,1255,t,4.5,0.4)
    pop(f,chip(3,P['white'],100),80,1400,t,5.6,0.4)
    pop(f,tile(220,130,P['pink'],'3.5',72),270,1400,t,5.8,0.4); draw_line(f,[(390,1400),(470,1400)],t,6.2,0.4,P['pink'])
    pop(f,tile(170,130,P['lime'],'4',80),570,1400,t,6.6,0.4)
    pop(f,tile(300,130,P['violet'],'4.5 = 4',64),850,1400,t,7.4,0.4)
    pop(f,tile(700,110,P['lime'],'NEAREST EVEN WINS',56),CX,1560,t,8.6,0.4)
def why(f,t,D):
    caption(f,["Banker's",'ROUNDING'],1,P['cyan'],t)
    for i,(a,b,c) in enumerate([('0.5','0',P['pink']),('1.5','2',P['lime']),('2.5','2',P['pink']),('3.5','4',P['lime'])]):
        x=150+i*260; t0=0.2+i*0.5
        pop(f,tile(220,130,P['violet'],a,76),x,680,t,t0,0.4)
        draw_line(f,[(x,750),(x,880)],t,t0+0.3,0.4,c)
        pop(f,tile(220,130,c,b,80),x,950,t,t0+0.6,0.4)
    pop(f,tile(700,140,P['orange'],'ERRORS CANCEL',70),CX,1170,t,3.2,0.45)
    pop(f,tile(470,170,P['lime'],'SUM 8 = 8',64,sub='ties to even'),CX-250,1430,t,4.6,0.45)
    pop(f,tile(470,170,P['red'],'SUM 10 != 8',64,sub='always round up'),CX+250,1430,t,5.6,0.45)
def fix(f,t,D):
    caption(f,['The','FIX'],1,P['green'],t)
    slide(f,terminal_card(1000,620,P['green'],'fix.py'),CX,880,t,0,0.5)
    type_text(f,'from decimal import *',70,700,t,0.3,16,'mono',54,P['white'])
    type_text(f,"Decimal('2.5').quantize(",70,790,t,1.5,16,'mono',54,P['white'])
    type_text(f,"  Decimal('1'),",70,870,t,3.0,14,'mono',54,P['white'])
    type_text(f,'  rounding=ROUND_HALF_UP)',70,950,t,3.8,14,'mono',54,P['green'])
    pop(f,text_img('# 3','mono',80,P['lime']),180,1090,t,5.6,0.4)
    pop(f,tile(420,110,P['lime'],'HALF UP = 3',56),CX+180,1090,t,6.1,0.4)
    pop(f,terminal_card(980,330,P['cyan'],'team chat'),CX,1400,t,0.2,0.4)
    b1=chat_bubble('round(2.5) gave 2??',P['pink']); b2=chat_bubble('Use ROUND_HALF_UP',P['lime'])
    if t>=0.8: slide(f,b1,90+b1.width/2/S-30,1360,t,0.8,0.4,fromx=0,fromy=60)
    if t>=4.6: slide(f,b2,990-b2.width/2/S+30,1480,t,4.6,0.4,fromx=0,fromy=60)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,P['pink'],t)
    for i,(txt,c,n) in enumerate([('TIES GO TO EVEN',P['lime'],'1'),('SUMS STAY FAIR',P['orange'],'2'),('DECIMAL = HALF UP',P['violet'],'3')]):
        y=660+i*240; t0=0.2+i*1.3
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',740,80,70),r=100),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],130),95,y,t,t0+0.15,0.4)
    pop(f,py_tile(240),CX-140,1440,t,4.2,0.45); pop(f,tile(240,240,P['pink'],'2.5',90,sub='= 2'),CX+140,1440,t,4.6,0.45)
SC={'hook':hook,'analogy':analogy,'rule':rule,'why':why,'fix':fix,'recap':recap}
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
