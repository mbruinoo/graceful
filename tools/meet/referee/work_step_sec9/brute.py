# brute force A-cordiality of all small trees, and the leaf put-back step
from ref9_lib import G
import itertools as it
def trees(n):
    seen=set()
    def canon(adj):
        def enc(u,p): return '('+''.join(sorted(enc(v,u) for v in adj[u] if v!=p))+')'
        return min(enc(r,-1) for r in range(n))
    for par in it.product(*[range(i) for i in range(1,n)]):
        adj=[[] for _ in range(n)]
        for i,p in enumerate(par,1): adj[i].append(p); adj[p].append(i)
        c=canon(adj)
        if c not in seen: seen.add(c); yield par,adj
def cordial(A,n,par):
    k=A.k; hn=-(-n//k); he=-(-(n-1)//k)
    nc=[0]*k; ec=[0]*k; x=[0]*n
    def rec(i):
        if i==n: return max(nc)-min(nc)<=1 and max(ec)-min(ec)<=1
        for a in range(k):
            if nc[a]>=hn: continue
            if i:
                e=A.add[a][x[par[i-1]]]
                if ec[e]>=he: continue
                ec[e]+=1
            nc[a]+=1; x[i]=a
            r=rec(i+1)
            nc[a]-=1
            if i: ec[e]-=1
            if r: return True
        return False
    return rec(0)
for m,top in [((2,2),10),((2,4),9),((2,2,2),9),((3,3),9),((4,),9),((5,),9)]:
    A=G(*m); bad=[]
    for n in range(1,top+1):
        for par,adj in trees(n):
            if not cordial(A,n,par): bad.append((n,sorted(map(len,adj),reverse=True)))
    print(m,"n<=%d"%top,"non-cordial trees (n, degrees):",bad)
