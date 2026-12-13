exec(open('qr2.py').read().split('for ang in')[0])
import json
for s in range(5,20):
    a=(N-s)//2; mm=m.copy(); mm[a:a+s,a:a+s]=0
    print('hole',s,round(s*s/(N*N),3),repr(dec(mm)))
t=tear(28,ang=0.2); mm=m.copy(); mm[t==1]=0
print('hook tear',t.sum()/(N*N),dec(mm))
json.dump({'n':int(N),'m':m.tolist(),'tear':t.tolist(),'version':q.version,'error':q.error,'data':'instagram.com/bytecodemedia'},open('qr.json','w'))
