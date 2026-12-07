# Coordinator's independent check of explore/onestep: leaf-by-leaf builds by cell insertion.
# A placement on n labels = frozenset of edges (u,w), u<w, differences 1..n-1 once each, forming a tree.
# Step with c = 0: insert a cell at x (labels >= x move up; allowed only if the stretched brackets keep all lengths
#   distinct), then add one bracket of the freed length touching x.
# Step with c = 1: same, but one old bracket may also be removed and two brackets of the two missing lengths added,
#   the result being a tree whose shape is (old shape + one leaf).
# Usage: own_chain.py N c
import sys
from itertools import product
def canon(n,edges):
    adj={i:[] for i in range(1,n+1)}
    for u,w in edges: adj[u].append(w); adj[w].append(u)
    deg={v:len(adj[v]) for v in adj}; leaves=[v for v in adj if deg[v]<=1]; rem=n
    while rem>2:
        rem-=len(leaves); nl=[]
        for v in leaves:
            for u in adj[v]:
                deg[u]-=1
                if deg[u]==1: nl.append(u)
            deg[v]=0
        leaves=nl
    def enc(v,p): return '('+''.join(sorted(enc(u,v) for u in adj[v] if u!=p))+')'
    if len(leaves)==1: return enc(leaves[0],0)
    a,b=leaves; return min(enc(a,b)+enc(b,a),enc(b,a)+enc(a,b))
def is_tree(n,edges):
    par=list(range(n+1))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for u,w in edges:
        a,b=f(u),f(w)
        if a==b: return False
        par[a]=b
    return True
def leafless_shapes(n,edges):
    deg={}
    for u,w in edges: deg[u]=deg.get(u,0)+1; deg[w]=deg.get(w,0)+1
    out=set()
    for u,w in edges:
        for l in (u,w):
            if deg[l]==1:
                rest=[e for e in edges if e!=(u,w)]
                m={v:i+1 for i,v in enumerate(sorted(set(range(1,n+1))-{l}))}
                out.add(canon(n-1,[(m[a],m[b]) for a,b in rest]))
    return out
N=int(sys.argv[1]); c=int(sys.argv[2])
S={frozenset({(1,2)})}
for n in range(2,N):
    T=set()
    for P in S:
        shape=canon(n,P) if c else None
        for x in range(1,n+2):
            st=[(u+(u>=x),w+(w>=x)) for u,w in P]
            have={w-u for u,w in st}
            miss=[d for d in range(1,n+1) if d not in have]
            if len(miss)==1:      # brackets over x are exactly the longest ones: clean insertion
                d=miss[0]
                for e in ((x-d,x),(x,x+d)):
                    if e[0]>=1 and e[1]<=n+1: T.add(frozenset(st+[e]))
            if c:
                for rm in st:
                    rest=[e for e in st if e!=rm]
                    hv={w-u for u,w in rest}
                    if len(hv)!=n-2: continue
                    d1,d2=[d for d in range(1,n+1) if d not in hv]
                    for p1 in range(1,n+2-d1):
                        for p2 in range(1,n+2-d2):
                            Q=rest+[(p1,p1+d1),(p2,p2+d2)]
                            fq=frozenset(Q)
                            if fq in T or not is_tree(n+1,Q): continue
                            if shape in leafless_shapes(n+1,Q): T.add(fq)
    S=T
    shapes={canon(n+1,P) for P in S}
    print(f"n={n+1}: placements reached {len(S)}, tree shapes reached {len(shapes)}",flush=True)
