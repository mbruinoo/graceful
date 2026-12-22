# built.py CODE.. : lines of T' ready at p ([ ]), v on 0; which of them can be taken down to one edge by removing one leaf or two leaves at a time, every step graceful (all from the definition).
import sys; from lib import *; from itertools import combinations; from functools import lru_cache
@lru_cache(None)
def down(E):
    if len(E)<=1: return True
    n=len(E)+1; d=[0]*n
    for a,b in E: d[a]+=1; d[b]+=1
    lv=[u for u in range(1,n) if d[u]==1]
    for r in (1,2):
        for c in combinations(lv,r):
            z=lambda x:x-sum(x>q for q in c); F=[(z(a),z(b)) for a,b in E if a not in c and b not in c]
            if len(F)==len(E)-r and graceful(F) and down(tuple(sorted(F))): return True
    return False
for s in sys.argv[1:]:
    P,M=parse(s); n=len(P); p=M['[']; C=[[] for _ in P]; [C[P[i]].append(i) for i in range(1,n)]; x=[0]*n; R={}; tot=set()
    def rec(i,us,ul):
        if i==n:
            E=tuple(sorted(tuple(sorted((x[P[j]],x[j]))) for j in range(1,n))); tot.add(E); g=lambda t,c:t+(t>=c); q=x[p]
            if any(graceful([(g(a,c),g(b,c)) for a,b in E]+[(g(q,c),c)]) for c in range(1,n+1)): R[E,q]=1
            return
        for t in range(1,n):
            d=abs(t-x[P[i]])
            if us>>t&1 or ul>>d&1 or (not C[i] and P[i]==P[i-1] and not C[i-1] and t<x[i-1]): continue
            x[i]=t; rec(i+1,us|1<<t,ul|1<<d)
    rec(1,1,1); print(s,'nodes',n,'lines',len(tot),'built',sum(map(down,tot)),'ready at p',len(R),'of them built',sum(down(E) for E,_ in R),flush=True)
