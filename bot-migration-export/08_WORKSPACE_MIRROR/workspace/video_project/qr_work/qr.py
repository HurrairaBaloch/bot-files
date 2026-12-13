import segno, cv2, numpy as np, json, math
q = segno.make('instagram.com/bytecodemedia', error='h', micro=False, boost_error=False)
m = np.array([[1 if v else 0 for v in row] for row in q.matrix], dtype=np.uint8)
N = m.shape[0]
def render(mat, scale=12, border=4):
    img = np.ones(((N+2*border)*scale,)*2, np.uint8)*255
    for y in range(N):
        for x in range(N):
            if mat[y,x]==1: img[(y+border)*scale:(y+border+1)*scale,(x+border)*scale:(x+border+1)*scale]=0
    return img
def dec(mat):
    img = render(mat)
    d = cv2.QRCodeDetector(); t,_,_ = d.detectAndDecode(img); return t
print('clean', dec(m))
# tear mask: module (x,y) torn if x+y > k with jagged offset, excluding finders
def tear(k, jag=1.5):
    t = np.zeros_like(m)
    for y in range(N):
        for x in range(N):
            off = jag*math.sin(x*1.3)+jag*0.7*math.sin(y*2.1)
            if x + y*0.55 > k + off: t[y,x]=1
    return t
for k in range(20, 40):
    t = tear(k)
    frac = t.sum()/(N*N)
    mm = m.copy(); mm[t==1]=0
    r = dec(mm)
    print(k, round(frac,3), repr(r))
