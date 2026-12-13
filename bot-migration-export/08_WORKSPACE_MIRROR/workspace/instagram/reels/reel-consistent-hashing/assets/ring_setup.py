# Hidden setup for the code card (run by the builder): stable hash + a hash ring with virtual nodes.
import hashlib, bisect

def h(k):
    return int(hashlib.md5(str(k).encode()).hexdigest(), 16)

K = range(100_000)

def ring(n, vnodes=200):
    pts = sorted((h(f"node{i}-{v}"), i) for i in range(n) for v in range(vnodes))
    return [p for p, _ in pts], [i for _, i in pts]

def owner(r, k):
    pts, ids = r
    return ids[bisect.bisect(pts, h(k)) % len(pts)]

def rm(a=4, b=5):
    r1, r2 = ring(a), ring(b)
    return sum(owner(r1, k) != owner(r2, k) for k in K)
