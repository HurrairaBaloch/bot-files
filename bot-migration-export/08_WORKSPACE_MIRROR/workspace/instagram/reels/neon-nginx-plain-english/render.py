import sys,json,subprocess
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-nginx-plain-english'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; G=P['green']; O=P['orange']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def fo(t,t1): return max(0,min(1,(t1-t)/0.3))
def hook(f,t,D):  # opener: topic tile + demo terminal with the real broken output at frame 0
    caption(f,['NGINX','in','PLAIN','English'],0,G,t)
    pop(f,tile(330,170,G,'NGINX',78),CX-300,560,t,0,0.45,start=0.85)
    pop(f,text_img('SITE DOWN?','anton',120,P['white']),CX+170,560,t,0,0.45,start=0.85) if t<5.5 else pop(f,text_img('WHY?','anton',150,P['yellow']),CX+170,560,t,5.5,0.4)
    pop(f,terminal_card(1000,440,P['red'],'terminal'),CX,890,t,0,0.4,start=1.0)
    mono(f,'$ curl https://localhost',70,800,46,P['white'])
    mono(f,'curl: (7) Failed to connect to',70,890,42,P['red'],True)
    mono(f,'localhost port 443:',70,955,42,P['red'],True)
    mono(f,'Could not connect to server',70,1020,42,P['red'],True)
    pop(f,tile(820,150,P['red'],'CONNECTION REFUSED',64),CX+shake(t,1.5,3.0)+shake(t,5.5,6.7,16),1250,t,0,0.4,start=0.85)
    pop(f,tile(700,140,O,'APP ONLY ON :3000',62),CX,1440,t,0,0.45,start=0.85)
    pop(f,tile(640,110,P['cyan'],'port 443 = HTTPS',52),CX,1610,t,4.0,0.4)
def tryit(f,t,D):
    caption(f,['Try','it','in','a','TERMINAL'],4,G,t)
    pop(f,terminal_card(1000,540,G,'terminal'),CX,880,t,0,0.4,start=0.9)
    type_text(f,'$ curl localhost:443',70,720,t,0.1,40,'mono',50,P['white'])
    type_text(f,'Could not connect',70,800,t,0.8,40,'mono',56,P['red'])
    type_text(f,'$ curl -I localhost:3000',70,910,t,2.2,40,'mono',50,P['white'])
    type_text(f,'HTTP/1.0 200 OK',70,990,t,3.0,40,'mono',56,P['green'])
    pop(f,tile(420,140,P['red'],':443 CLOSED',60),CX-250,1270,t,1.0,0.4)
    pop(f,tile(420,140,P['green'],':3000 OPEN',60),CX+250,1270,t,3.2,0.4)
    pop(f,tile(700,140,O,'TEST BOTH PORTS',60),CX,1470,t,0,0.4,start=0.8,fade=fo(t,4.0)) if t<4.0 else pop(f,tile(860,150,P['violet'],'NOBODY AT THE DOOR',62),CX,1470,t,4.0,0.45)
def analogy(f,t,D):
    caption(f,['Like','a','HOTEL','desk'],2,O,t)
    pop(f,tile(360,170,P['pink'],'GUESTS',70,sub='users'),CX-270,640,t,0,0.45)
    draw_line(f,[(CX-90,640),(CX+80,640),(CX+80,760)],t,0.6,0.4,P['white'])
    pop(f,tile(480,190,G,'FRONT DESK',70,sub='NGINX'),CX+80,880,t,0.8,0.45)
    draw_line(f,[(CX+80,975),(CX+80,1060)],t,1.8,0.3,P['white'])
    pop(f,tile(300,160,P['cyan'],'ROOM',60,sub='app :3000'),CX-80,1150,t,2.0,0.4)
    pop(f,tile(300,160,P['cyan'],'ROOM',60,sub='app :3001'),CX+260,1150,t,2.3,0.4)
    pop(f,tile(880,150,P['violet'],'NO WALK-INS TO ROOMS',62),CX,1400,t,3.3,0.45)
    pop(f,text_img('desk = NGINX','mono',58,G),CX,1570,t,4.2,0.4)
def diagram(f,t,D):
    caption(f,['How','NGINX','works'],1,G,t)
    pop(f,tile(420,140,P['pink'],'USERS',64,sub='browser'),CX,640,t,0,0.4)
    draw_line(f,[(CX,715),(CX,790)],t,0.5,0.3,P['white'])
    pop(f,chip(1,P['white'],90),120,880,t,0.6,0.35)
    pop(f,tile(560,170,G,'NGINX',80,sub='HTTPS on :443'),CX,880,t,0.7,0.45)
    pop(f,tile(170,90,P['lime'],'TLS',44),CX+380,880,t,2.0,0.35)
    draw_line(f,[(CX-150,970),(CX-240,1090)],t,3.6,0.3,O)
    pop(f,chip(2,P['white'],90),62,1180,t,3.8,0.35)
    pop(f,tile(360,170,O,'STATIC',64,sub='images, CSS'),CX-225,1180,t,3.9,0.45)
    draw_line(f,[(CX+150,970),(CX+240,1090)],t,7.0,0.3,P['cyan'])
    pop(f,chip(3,P['white'],90),1018,1180,t,7.2,0.35)
    pop(f,tile(360,170,P['cyan'],'YOUR APP',64,sub='localhost:3000'),CX+225,1180,t,7.3,0.45)
    pop(f,tile(330,90,O,'NO APP CALL',44),CX-225,1330,t,5.6,0.4)
    pop(f,tile(880,150,P['violet'],'ONE DOOR, MANY ROOMS',64),CX,1480,t,9.0,0.45)
    pop(f,tile(700,110,P['cyan'],':3000 stays private',52),CX,1640,t,10.4,0.4)
def fix(f,t,D):
    caption(f,['A','few','CONFIG','lines'],2,P['lime'],t)
    pop(f,terminal_card(1000,640,P['lime'],'nginx.conf'),CX,860,t,0,0.45,start=0.9)
    L=[('server {',P['white']),('  listen 443 ssl;',P['lime']),('  server_name localhost;',P['white']),('  ssl_certificate     cert.pem;',P['grey']),
       ('  ssl_certificate_key key.pem;',P['grey']),('  location / {',P['white']),('    proxy_pass http://127.0.0.1:3000;',P['cyan']),('  }',P['white']),('}',P['white'])]
    for i,(s,c) in enumerate(L): type_text(f,s,60,640+i*52,t,0.1+i*0.45,60,'mono',36,c,cursor=False)
    pop(f,tile(330,110,P['lime'],'443 IN',54),CX-260,1300,t,1.0,0.4)
    pop(f,tile(420,110,P['cyan'],'-> :3000',54),CX+220,1300,t,3.6,0.4)
    pop(f,tile(560,130,P['lime'],'NGINX CONFIG',62),CX,1470,t,0,0.4,start=0.8,fade=fo(t,5.0)) if t<5.0 else pop(f,tile(820,150,P['green'],'SITE IS UP',72),CX,1470,t,5.0,0.45)
    pop(f,text_img('proxy_pass = hand-off','mono',52,P['white']),CX,1630,t,6.0,0.4)
def recap(f,t,D):
    caption(f,['Save','THIS'],1,G,t)
    for i,(txt,c,n) in enumerate([('NGINX = FRONT DOOR',G,'1'),('HTTPS + STATIC FILES',O,'2'),('proxy_pass -> YOUR APP',P['cyan'],'3')]):
        y=640+i*230; t0=0.2+i*1.6
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,76,60),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(n,P['white'],120),95,y,t,t0+0.15,0.4)
    pop(f,tile(360,150,G,'NGINX',72),CX+shake(t,7.2,8.3,16),1420,t,5.0,0.4)
    pop(f,tile(820,110,P['pink'],'which server do you use?',52),CX,1600,t,6.0,0.4)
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
    with Pool(6) as p:
        for b in p.imap(render,range(N),chunksize=8): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print('frames',N)
