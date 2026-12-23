"""trees3.py NMAX : every tree with at most 3 edges at a node (grown leaf by leaf, unrooted canonical names).  For each:
balance by direct placement search per side (no degree-data shortcut shared with balance3.py) against the parity property."""
import sys
from itertools import combinations
from functools import lru_cache
def canon(adj):
    def rt(x,p): return "("+"".join(sorted(rt(y,x) for y in adj[x] if y!=p))+")"
    n=len(adj);d=[len(a) for a in adj];lv=[i for i in range(n) if d[i]<=1];left=n
    while left>2:
        left-=len(lv);nx=[]
        for x in lv:
            for y in adj[x]:
                d[y]-=1
                if d[y]==1: nx.append(y)
            d[x]=0
        lv=nx
    return min(rt(c,-1) for c in lv)
@lru_cache(None)
def values(degs):
    f=len(degs);two=degs.count(2);three=degs.count(3);r=set();P=[2*i-(f-1) for i in range(f)]
    for A in combinations(P,three):
        s=2*sum(A);R=[x for x in P if x not in A]
        for B in combinations(R,two): r.add(s+sum(B))
    return frozenset(r)
cur={"(())":[[1],[0]]}
for n in range(2,int(sys.argv[1])+1):
    if n>2:
        nx={}
        for adj in cur.values():
            for x in range(n-1):
                if len(adj[x])<3:
                    b=[a[:] for a in adj]+[[x]];b[x].append(n-1);nx.setdefault(canon(b),b)
        cur=nx
    dis=0;forb=[]
    for c,adj in cur.items():
        col=[-1]*n;col[0]=0;st=[0]
        while st:
            x=st.pop()
            for y in adj[x]:
                if col[y]<0: col[y]=1-col[x];st.append(y)
        A,B=(tuple(sorted(len(adj[i]) for i in range(n) if col[i]==k)) for k in (0,1))
        none=not any(-v in values(B) for v in values(A))
        par=any(all(d%2 for d in X) and all(d%2==0 for d in Y) and (len(X)*(len(X)-1)//2-n*(n-1)//2)%2 for X,Y in((A,B),(B,A)))
        dis+=none!=par
        if none: forb.append(c)
    print(n,"trees",len(cur),"disagree",dis,"forbidden",len(forb),forb[:2],flush=True)
