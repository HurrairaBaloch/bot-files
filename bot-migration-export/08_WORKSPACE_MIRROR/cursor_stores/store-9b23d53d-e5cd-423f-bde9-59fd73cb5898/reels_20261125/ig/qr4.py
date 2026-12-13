exec(open('qr2.py').read().split('for ang in')[0])
import json
B=2; M=N+2*B
def ext_tear(k,ang=0.2,jag=1.5):
    t=np.zeros((M,M),np.uint8)
    for Y in range(M):
        for X in range(M):
            x,y=X-B,Y-B
            off=jag*math.sin(x*1.3)+jag*0.7*math.sin(y*2.1)
            if x+y*ang>k+off and not finder(x,y) and not (x>=N-9 and y<9) : t[Y,X]=1
    # keep top-right finder + its quiet zone
    for Y in range(0,9+B):
        for X in range(M-9-B,M): t[Y,X]=0
    return t
def render(t, bgval, s=10, outer=6):
    S=(M+2*outer)*s; img=np.full((S,S),bgval,np.uint8)
    for Y in range(M):
        for X in range(M):
            if t[Y,X]: continue
            x,y=X-B,Y-B
            v = 0 if (0<=x<N and 0<=y<N and m[y,x]) else 255
            img[(Y+outer)*s:(Y+outer+1)*s,(X+outer)*s:(X+outer+1)*s]=v
    return img
for k in (24,26,28,30):
    t=ext_tear(k); inner=t[B:B+N,B:B+N]; fr=inner.sum()/(N*N)
    res=[]
    for bg in (13,128,255):
        r=zxingcpp.read_barcodes(Image.fromarray(render(t,bg))); res.append(r[0].text if r else '')
    print(k, round(fr,3), res)
t=ext_tear(28); Image.fromarray(render(t,13)).save('torn28.png')
json.dump({'n':int(N),'b':B,'m':m.tolist(),'tear':t.tolist(),'tearFrac':float(t[B:B+N,B:B+N].sum()/(N*N))},open('qr.json','w'))
