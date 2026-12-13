import hashlib, bisect, statistics
def h(s): return int(hashlib.md5(s.encode()).hexdigest()[:16],16)
M=2**64
keys=[f"user:{i}" for i in range(1_000_000)]
kh=[h(k) for k in keys]
# mod N
for a,b in [(4,5),(10,11),(100,101)]:
    moved=sum(1 for x in kh if x%a!=x%b)/len(kh); print("mod",a,b,round(moved*100,2))
def ring(servers,v):
    pts=sorted((h(f"{s}#{i}"),s) for s in servers for i in range(v)); return [p for p,_ in pts],[s for _,s in pts]
def owner(r,x):
    P,S=r; i=bisect.bisect_left(P,x); return S[i%len(S)]
for v in [1,10,100,200]:
    for a in [4]:
        s4=[f"S{i}" for i in range(1,a+1)]; s5=s4+["S5"]
        r4=ring(s4,v); r5=ring(s5,v)
        o4=[owner(r4,x) for x in kh]; o5=[owner(r5,x) for x in kh]
        moved=sum(1 for p,q in zip(o4,o5) if p!=q)/len(kh)
        from collections import Counter
        c=Counter(o5); shares=[c[s]/len(kh)*100 for s in s5]
        print("ring v",v,"moved%",round(moved*100,2),"shares5",[round(x,1) for x in shares], "max/avg",round(max(shares)/20,2),"min/avg",round(min(shares)/20,2))
