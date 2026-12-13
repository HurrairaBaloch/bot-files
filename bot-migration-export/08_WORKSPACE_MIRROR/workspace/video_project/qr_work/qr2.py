import segno, numpy as np, math, zxingcpp
from PIL import Image
q = segno.make('instagram.com/bytecodemedia', error='h', micro=False, boost_error=False)
m = np.array([[1 if v else 0 for v in row] for row in q.matrix], dtype=np.uint8); N=m.shape[0]
def dec(mat):
    s=10;b=4; img=np.ones(((N+2*b)*s,)*2,np.uint8)*255
    for y in range(N):
        for x in range(N):
            if mat[y,x]: img[(y+b)*s:(y+b+1)*s,(x+b)*s:(x+b+1)*s]=0
    r=zxingcpp.read_barcodes(Image.fromarray(img)); return r[0].text if r else ''
def finder(x,y): return (x<9 and y<9) or (x>=N-9 and y<9) or (x<9 and y>=N-9)
def tear(k,jag=1.5,ang=0.55):
    t=np.zeros_like(m)
    for y in range(N):
        for x in range(N):
            off=jag*math.sin(x*1.3)+jag*0.7*math.sin(y*2.1)
            if x+y*ang>k+off and not finder(x,y): t[y,x]=1
    return t
for ang in (0.55,1.0,0.2):
  for k in range(14,40,2):
    t=tear(k,ang=ang); fr=t.sum()/(N*N)
    for fill in (0,):
        mm=m.copy(); mm[t==1]=fill
        print(ang,k,round(fr,3),repr(dec(mm)))
