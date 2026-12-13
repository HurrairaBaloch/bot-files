import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-every-api-style-explained'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2

STY=[('REST',PAL['green'],'GET /users/1'),('GraphQL',PAL['pink'],'{ user { name } }'),('gRPC',PAL['orange'],'binary, service to service'),('WebSocket',PAL['violet'],'open connection, live')]
def hook(f,t,D):
    caption(f,['Every','API','STYLE','explained'],2,P['green'],t)
    pop(f,tile(220,220,P['green'],'API',80),CX-330,580,t,0,0.45,start=0.85)
    pop(f,text_img('STYLES','anton',130,P['white']),CX+110,580,t,0,0.45,start=0.85)
    pop(f,terminal_card(980,330,P['cyan'],'browser  GET /users/1'),CX,900,t,0,0.4,start=0.9)
    paste(f,text_img('GET /users/1','mono',62,P['white'],False),CX-200,860)
    paste(f,text_img('-> 40 fields','mono',92,P['red']),CX-120,970)
    pop(f,tile(440,140,P['lime'],'NEEDED: 2',66),CX-250,1220,t,0.3,0.4)
    if t>=0.6: paste(f,tile(440,140,P['red'] if t>=1.5 else P['orange'],'SENT: 40',66),CX+250+shake(t,1.5,3.0),1220)
    for i,(n,c,_) in enumerate(STY): pop(f,tile(235,120,c,n,46),150+i*260,1450,t,3.6+i*0.5,0.4)
def tryit(f,t,D):
    caption(f,['Fixed','ENDPOINTS'],1,P['orange'],t)
    slide(f,terminal_card(980,620,P['orange'],'browser  /users/1'),CX,880,t,0,0.5)
    for j,(ln,c) in enumerate([('GET /users/1',P['white']),('{ "id": 1, "name": "Ana",',P['lime']),('  "email": ..., "address": ...,',P['lime']),('  ...36 more fields }',P['red'])]):
        type_text(f,ln,80,700+j*95,t,0.3+j*0.8,24,'mono',48,c)
    if t<3.1: pop(f,tile(760,150,P['cyan'],'SAME SHAPE, EVERY TIME',58),CX,1420,t,0.05,0.4,fade=max(0,min(1,(3.1-t)/0.3)))
    pop(f,tile(640,150,P['red'],'OVER-FETCHING',74),CX+shake(t,3.6,4.4,14),1420,t,3.0,0.45)
def analogy(f,t,D):
    caption(f,['Ordering','FOOD'],1,P['yellow'],t)
    pop(f,tile(440,190,P['orange'],'SET MENU',70,sub='like REST'),CX-250,660,t,0,0.45)
    for k,d in enumerate(['MAIN','SIDE','DRINK','CAKE']):
        pop(f,tile(200,110,P['orange'],d,46,filled=False),CX-360+(k%2)*220,890+(k//2)*130,t,0.8+k*0.25,0.35)
    pop(f,tile(440,190,P['pink'],'YOU PICK',70,sub='like GraphQL'),CX+250,660,t,2.6,0.45)
    for k,d in enumerate(['MAIN','DRINK']):
        pop(f,tile(200,110,P['pink'],d,46),CX+140+k*220,890,t,3.3+k*0.3,0.35)
    draw_line(f,[(CX,1180),(CX,1300)],t,4.3,0.4,P['lime'])
    pop(f,tile(820,160,P['lime'],'GET ONLY WHAT YOU ASK',62),CX,1420,t,4.6,0.45)
def diagram(f,t,D):
    caption(f,['4','API','STYLES'],0,P['cyan'],t)
    pop(f,tile(320,150,P['cyan'],'CLIENT',72),CX,620,t,0,0.45)
    pos=[(CX-250,960),(CX+250,960),(CX-250,1330),(CX+250,1330)]; ts=[0.4,4.3,8.4,12.4]
    for i,((n,c,sub),(x,y),t0) in enumerate(zip(STY,pos,ts)):
        draw_line(f,[(CX,700),(CX,780),(x,780),(x,y-115)],t,t0,0.7,c)
        pop(f,tile(460,220,c,n,72,sub=sub),x,y,t,t0+0.6,0.45)
        pop(f,chip(i+1,P['white'],90),x-200,y-110,t,t0+0.8,0.35)
def fix(f,t,D):
    caption(f,['Which','one','to','PICK?'],3,P['lime'],t)
    pop(f,terminal_card(980,1000,P['cyan'],'team chat'),CX,1060,t,0,0.45)
    qa=[('Public API?','REST'),('Flexible front end?','GraphQL'),('Fast service calls?','gRPC'),('Live chat?','WebSocket')]
    tq=[0.2,2.2,4.6,7.0]
    for i,((q,a),t0) in enumerate(zip(qa,tq)):
        b1=chat_bubble(q,P['grey'] if False else P['white'],size=50); b2=chat_bubble(a,STY[i][1],size=56)
        y=700+i*230
        if t>=t0: slide(f,b1,90+b1.width/2/S-30,y,t,t0,0.4,fromy=60)
        if t>=t0+1.0: slide(f,b2,990-b2.width/2/S+30,y+105,t,t0+1.0,0.4,fromy=60)
def recap(f,t,D):
    caption(f,['REMEMBER','this'],0,P['green'],t)
    for i,(txt,c,n) in enumerate([('REST = SIMPLE',P['green'],'1'),('GRAPHQL = EXACT',P['pink'],'2'),('gRPC FAST, WS LIVE',P['orange'],'3')]):
        y=660+i*240; t0=0.2+i*1.5
        if t<t0: continue
        slide(f,tile(840,200,c,txt,fit_size(txt,'mont',780,80,70),r=100),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],130),95,y,t,t0+0.15,0.4)
    for i,(n,c,_) in enumerate(STY): pop(f,tile(235,120,c,n,46),150+i*260,1450,t,4.8+i*0.3,0.4)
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
