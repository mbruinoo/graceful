"""Section 8 (ii): exact mu of T_b over every rooting.  python3 floor.py"""
from itertools import combinations
def tree(b):
    e=[(i,i+1) for i in range(b-1)]; n=b
    for p in range(b):
        for c in range(b):
            x=n; n+=1; e.append((p,x))
            for l in range(b): e.append((x,n)); n+=1
    return n,e
def order(n,adj,r):
    par=[-1]*n; o=[r]
    for v in o:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; o.append(w)
    return par,o
def mu(n,o,par,limit):
    best=10**9
    for k in range(0,limit-1):
        for U in combinations(range(n),k):
            out=bytearray(n)
            for u in U: out[u]=1
            sz=[1]*n; ch=[[] for _ in range(n)]
            for v in reversed(o):
                p=par[v]
                if p>=0 and not out[v] and not out[p]: sz[p]+=sz[v]; ch[p].append(sz[v])
            for h in range(2,limit-k+1):
                d=max((sum(s>=h for s in ch[v]) for v in range(n) if not out[v]),default=0)
                best=min(best,k+h+d)
    return best
for b,roots in ((2,None),(3,None)):
    n,e=tree(b); adj=[[] for _ in range(n)]
    for x,y in e: adj[x].append(y); adj[y].append(x)
    res={}
    for r in (roots if roots else range(n)):
        par,o=order(n,adj,r); res[r]=mu(n,o,par,b+2)
    print(b,n,"mu over roots",min(res.values()),max(res.values()),"claimed",b+2,"| roots above claim:",[r for r in res if res[r]>b+2],"leaves:",[v for v in range(n) if len(adj[v])==1][:6],flush=True)
