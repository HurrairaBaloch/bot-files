import sys,json,subprocess,math
sys.path.insert(0,'/workspace/instagram/pipeline/neon_motion')
import neon
from neon import *
from multiprocessing import Pool
D='/workspace/instagram/reels/neon-java-char-plus-char'
FPS=30; T=json.load(open(D+'/work/timing.json')); starts={};acc=0
for s in T: starts[s['id']]=(acc,s['dur']); acc+=s['dur']
TOTAL=acc; P=PAL; CX=W/2; O=P['orange']; C=P['cyan']; Y=P['yellow']; G=P['green']; R=P['red']; WH=P['white']; L=P['lime']; K=P['pink']; V=P['violet']
def mono(f,txt,x,y,sz,c,g=False):
    im=text_img(txt,'mono',sz,c,g); paste(f,im,x+im.width/2/S,y)
def hook(f,t,D):  # opener: demo terminal at frame 0 with the wrong output in giant type
    caption(f,['JAVA','CHAR','BUG'],0,O,t)
    pop(f,tile(560,150,O,'Java',86,sub="'a' + 'b'"),CX,590,t,0,0.4,start=0.95)
    pop(f,terminal_card(1000,440,O,'CharDemo.java'),CX,900,t,0,0.4,start=0.95)
    mono(f,"System.out.println('a' + 'b');",85,830,40,WH)
    pop(f,text_img('195','anton',190,R),CX+shake(t,1.5,2.6,18),990,t,0,0.4,start=0.95)
    pop(f,tile(640,150,R,'EXPECTED: ab',72),CX+shake(t,1.5,2.6),1240,t,0,0.4,start=0.9)
    pop(f,tile(820,120,C,'two letters became a number?',50),CX,1440,t,0,0.4,start=0.9)
    pop(f,tile(170,120,Y,'?!',80),CX+390,1240,t,2.7,0.4)
def tryit(f,t,D):
    caption(f,['Run','it','YOURSELF'],2,O,t)
    pop(f,terminal_card(1000,470,O,'terminal'),CX,840,t,0,0.4,start=0.9)
    type_text(f,'$ javac CharDemo.java',60,700,t,0.1,40,'mono',42,WH)
    type_text(f,'$ java CharDemo',60,780,t,0.7,40,'mono',42,WH)
    type_text(f,'195',60,870,t,1.2,20,'mono',90,R)
    pop(f,tile(300,150,O,"'a' + 'b'",60,kind='mono'),CX-300,1250,t,0.2,0.4)
    draw_line(f,[(CX-140,1250),(CX-10,1250)],t,0.5,0.4,WH)
    pop(f,tile(260,150,R,'195',80),CX+140,1250,t,0.8,0.4)
    pop(f,tile(200,150,G,'ab?',70),CX+390,1250,t,1.1,0.4)
    pop(f,tile(560,120,R,'NOT TEXT AT ALL',56),CX+shake(t,2.4,3.2,12),1450,t,1.8,0.4)
def why(f,t,D):
    caption(f,['SINGLE','quotes','matter'],0,C,t)
    pop(f,tile(420,260,O,"'a'",110,kind='mono',sub='char'),CX-240,760,t,0,0.4,start=0.9)
    pop(f,tile(420,260,V,'"a"',110,kind='mono',sub='String'),CX+240,760,t,0.9,0.4)
    pop(f,text_img('single quotes','mont',44,WH),CX-240,935,t,0.3,0.4)
    pop(f,text_img('double quotes','mont',44,WH),CX+240,935,t,1.1,0.4)
    pop(f,tile(700,150,Y,'char = a NUMBER',70),CX+shake(t,2.6,3.3,10),1150,t,2.2,0.4)
    pop(f,text_img('a 16-bit code, stored as a number','mont',44,WH),CX,1330,t,2.9,0.4)
    pop(f,tile(760,110,C,'same letter, different type',50),CX,1490,t,0.4,0.4)
def analogy(f,t,D):
    caption(f,['Think','CINEMA','seats'],1,K,t)
    pop(f,tile(860,130,K,'SCREEN',64),CX,620,t,0,0.4,start=0.9)
    for i,n in enumerate(['95','96','97','98','99']):
        pop(f,tile(170,170,[V,C,O,Y,L][i],n,62),CX-400+i*200,880,t,0.3+i*0.35,0.35)
    pop(f,text_img('every seat has a number','mont',48,WH),CX,1050,t,1.8,0.4)
    pop(f,tile(820,150,O,'LETTER = SEAT NUMBER',66),CX,1260,t,2.4,0.4)
    pop(f,tile(700,110,C,'Java stores the number',52),CX,1450,t,3.0,0.4)
def analogy2(f,t,D):
    caption(f,["'a'",'is','SEAT','97'],2,O,t)
    pop(f,tile(320,220,O,'97',100,sub="'a'"),CX-250,760,t,0,0.4,start=0.9)
    pop(f,tile(320,220,Y,'98',100,sub="'b'"),CX+250,760,t,1.8,0.4)
    draw_line(f,[(CX-250,880),(CX-250,980)],t,0.5,0.4,O)
    draw_line(f,[(CX+250,880),(CX+250,980)],t,2.2,0.4,Y)
    pop(f,text_img("(int) 'a'  ->  97",'mono',46,O),CX-0,1040,t,0.8,0.4)
    pop(f,text_img("(int) 'b'  ->  98",'mono',46,Y),CX-0,1120,t,2.5,0.4)
    pop(f,tile(820,140,K,'letters are seat numbers',58),CX,1300,t,0.3,0.4)
    pop(f,tile(560,110,C,'real run, Java 17',50),CX,1470,t,3.0,0.4)
def d1(f,t,D):
    caption(f,['char','+','char','=','MATHS'],4,Y,t)
    pop(f,chip(1,WH,100),110,620,t,0,0.35,start=0.9)
    pop(f,tile(760,170,Y,'+ does MATHS here',66,sub='no String involved'),CX+60,620,t,0,0.4,start=0.9)
    pop(f,tile(260,200,O,"'a'",90,kind='mono'),CX-320,900,t,0.6,0.4)
    pop(f,text_img('+','anton',120,WH),CX-140,900,t,0.9,0.3)
    pop(f,tile(260,200,Y,"'b'",90,kind='mono'),CX+40,900,t,1.1,0.4)
    pop(f,tile(300,200,R,'int',90),CX+340,900,t,1.7,0.4)
    pop(f,tile(820,130,C,'not "ab" text',62),CX,1180,t,2.3,0.4)
    pop(f,text_img('both chars -> number addition','mont',46,WH),CX,1380,t,2.8,0.4)
    pop(f,tile(560,100,K,'String + anything = text',44),CX,1530,t,0.3,0.4)
def d2(f,t,D):
    caption(f,['Java','makes','them','INTS'],3,O,t)
    pop(f,chip(1,P['grey'],80),110,560,t,0,0.3,start=0.9); pop(f,tile(560,90,Y,'+ does maths',44),CX+20,560,t,0,0.3,start=0.9)
    pop(f,chip(2,WH,100),110,740,t,0,0.35,start=0.9)
    pop(f,tile(760,170,O,'char -> int',70,sub='numeric promotion'),CX+60,740,t,0,0.4,start=0.9)
    pop(f,tile(280,160,O,'97',90),CX-260,1000,t,0.9,0.4)
    pop(f,tile(280,160,Y,'98',90),CX+260,1000,t,1.5,0.4)
    draw_line(f,[(CX-260,1090),(CX,1230)],t,2.1,0.5,O); draw_line(f,[(CX+260,1090),(CX,1230)],t,2.1,0.5,Y)
    pop(f,tile(380,180,R,'195',110),CX+shake(t,3.2,4.0,12),1320,t,2.6,0.45)
    pop(f,text_img('97 + 98 = 195','mono',48,WH),CX,1530,t,3.4,0.4)
def d3(f,t,D):
    caption(f,['LEFT','to','right'],0,C,t)
    pop(f,chip(3,WH,100),110,600,t,0,0.35,start=0.9)
    pop(f,tile(760,150,C,"'a' + 'b' + \"c\"",60,kind='mono'),CX+60,600,t,0,0.4,start=0.9)
    pop(f,tile(700,130,O,'step 1: 97 + 98 = 195',54,kind='mono'),CX,830,t,0.9,0.4)
    draw_line(f,[(CX,900),(CX,960)],t,1.5,0.3,WH)
    pop(f,tile(700,130,Y,'step 2: 195 + "c"',54,kind='mono'),CX,1030,t,1.7,0.4)
    draw_line(f,[(CX,1100),(CX,1160)],t,2.4,0.3,WH)
    pop(f,tile(500,150,R,'195c',90),CX+shake(t,3.4,4.2,12),1250,t,2.6,0.45)
    pop(f,text_img('"c" + \'a\' + \'b\'  ->  cab','mono',44,G),CX,1440,t,3.8,0.4)
    pop(f,text_img('string first = text all the way','mont',40,WH),CX,1550,t,4.4,0.4)
def fix(f,t,D):
    caption(f,['The','FIX'],1,G,t)
    pop(f,terminal_card(1000,430,G,'CharDemo.java'),CX,830,t,0,0.4,start=0.9)
    type_text(f,'System.out.println("" + \'a\' + \'b\');',60,735,t,0.1,40,'mono',38,WH)
    type_text(f,'$ java CharDemo',60,815,t,1.3,40,'mono',38,WH)
    type_text(f,'ab',60,880,t,1.8,20,'mono',90,G)
    pop(f,tile(700,130,G,'1. START WITH A STRING',54),CX,1180,t,0.4,0.4)
    pop(f,tile(700,130,C,"2. or String.valueOf('a')",50),CX,1330,t,2.4,0.4)
    pop(f,tile(500,120,L,'ab  (not 195)',56),CX,1480,t,3.2,0.4)
def recap(f,t,D):
    caption(f,['Java','chars','in','3'],3,O,t)
    for i,(txt,c) in enumerate([('SINGLE QUOTES = CHAR',O),('CHARS ARE NUMBERS',Y),('START WITH A STRING',G)]):
        y=660+i*250; t0=0.1+i*1.2
        if t<t0: continue
        slide(f,tile(840,190,c,txt,fit_size(txt,'mont',780,70,50),r=95),CX+70,y,t,t0,0.5,fromx=0,fromy=120)
        pop(f,chip(i+1,WH,120),95,y,t,t0+0.15,0.4)
    pop(f,text_img('"" + \'a\' + \'b\'  ->  ab','mono',46,G),CX,1450,t,3.6,0.4)
def cta(f,t,D):
    caption(f,['Your','TURN'],1,K,t)
    pop(f,tile(860,180,K,'SAVE FOR YOUR INTERVIEW',60),CX,640,t,0,0.45,start=0.9)
    pop(f,terminal_card(900,260,O,'jshell?'),CX,930,t,0.8,0.4)
    if t>=1.0: mono(f,"System.out.println('x' + 'y');",110,950,36,WH)
    pop(f,tile(420,180,Y,'= ?',100),CX+shake(t,2.6,3.4,10),1200+18*math.sin(t*5),t,1.6,0.4)
    pop(f,tile(820,130,WH,'comment THE NUMBER',62),CX,1400,t,2.2,0.4)
    pop(f,text_img('hint: x is seat 120','mont',44,C),CX,1540+10*math.sin(t*4),t,3.2,0.4)
SC={'hook':hook,'tryit':tryit,'why':why,'analogy':analogy,'analogy2':analogy2,'d1':d1,'d2':d2,'d3':d3,'fix':fix,'recap':recap,'cta':cta}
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
