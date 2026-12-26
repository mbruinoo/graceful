"""Independent check of the walls results (plain definitions, own tree list from Pruefer codes; no twins trick).
python3 check.py 7   : regions, single-wall steps and the exchange lemma, levels and shadows for every tree."""
import sys, itertools
from collections import defaultdict
n=int(sys.argv[1]); m=n-1
# every graceful tree placement: one bracket per length
def canon(adj):
    def r(v,p): return "("+"".join(sorted(r(w,v) for w in adj[v] if w!=p))+")"
    return min(r(v,-1) for v in range(n))
def connected(E):
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    seen={0}; st=[0]
    while st:
        for w in adj[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    return adj if len(seen)==n else None
trees=defaultdict(list)
for pos in itertools.product(*[range(n-d) for d in range(1,n)]):
    E=[(p,p+d+1) for d,p in enumerate(pos)]
    adj=connected(E)
    if adj: trees[canon(adj)].append((E,adj))
print("trees",len(trees),"placements",sum(map(len,trees.values())))
def graceful(E,adj,change):
    """re-lay the tree with signed lengths changed: change maps edge -> new signed length (upper minus lower)"""
    x={0:0}; st=[0]; L={}
    for e in E: L[e]=change.get(e,e[1]-e[0])
    while st:
        v=st.pop()
        for w in adj[v]:
            if w not in x:
                x[w]=x[v]+(L[(v,w)] if v<w else -L[(w,v)]); st.append(w)
    return x, len(set(x.values()))==n and max(x.values())-min(x.values())==m
real=defaultdict(int); same=turned=0; flip=steps=exch=other=0; lv=defaultdict(lambda:99); ex=[]; shadow=pairs=0
for t,P in trees.items():
    for E,adj in P:
        x,ok=graceful(E,adj,{E[0]:-1}); flip+=ok
        h={0:0}; st=[0]
        while st:
            v=st.pop()
            for w in adj[v]:
                if w not in h: h[w]=h[v]+(1 if w>v else -1); st.append(w)
        lv[t]=min(lv[t],max(h.values())-min(h.values())+1)
        for v in range(n):
            if len(adj[v])==1:
                d=abs(v-adj[v][0]); y=[a-(a>v) for a in range(n)]
                pairs+=1; shadow+= sorted(abs(y[a]-y[b]) for a,b in E if v not in(a,b))==list(range(1,m))
        for k in range(1,m):
            e,f=E[k-1],E[k]
            for se in ((1,) if k>1 else (1,-1)):   # a length-1 edge may turn over without a wall
              for sf in (1,-1):                       # k=1: turns f (now length 1); k>=2: turns the length-1 edge
                ch={e:se*(k+1),f:sf*k} if k==1 else {e:k+1,f:k,E[0]:sf}
                x,ok=graceful(E,adj,ch)
                if not ok: continue
                steps+=1
                def outer(e,f):      # nodes cut off by e, away from f
                    for s in e:
                        o=e[0]+e[1]-s; S={s}; q=[s]
                        while q:
                            a=q.pop()
                            for w in adj[a]:
                                if w not in S and {a,w}!=set(e): S.add(w); q.append(w)
                        if not set(f)&S - set(e) and not (f[0] in S and f[1] in S): 
                            if not (f[0] in S or f[1] in S): return S
                lo=min(x.values()); new=sorted(tuple(sorted((x[a]-lo,x[b]-lo))) for a,b in E)
                A,C=outer(e,f),outer(f,e); sw=bool(A and C and len(A)==len(C))
                if new==sorted(E): same+=1; assert sw and len(A)==1 and (k==1 or sf==1)
                else: real[k]+=1; turned+=(k>1 and sf==-1); ex.append((k,E,new)); 
# candidate 16: every leaf class (tree with the leaf marked) has a labelling with at most 3 levels and a leaf comes off alone
need=set(); have=set(); have2=set()
for t,P in trees.items():
    for E,adj in P:
        h={0:0}; st=[0]
        while st:
            v=st.pop()
            for w in adj[v]:
                if w not in h: h[w]=h[v]+(1 if w>v else -1); st.append(w)
        H=max(h.values())-min(h.values())+1
        def r(v,p): return "("+"".join(sorted(r(w,v) for w in adj[v] if w!=p))+")"
        for v in range(n):
            if len(adj[v])==1:
                key=r(v,-1); need.add(key); y=[a-(a>v) for a in range(n)]
                if sorted(abs(y[a]-y[b]) for a,b in E if v not in(a,b))==list(range(1,m)):
                    if H<=3: have.add(key)
                    if H<=2: have2.add(key)
        # stretch: f + j m h, j=0..x-1, gives a cyclic decomposition of K_(2mx+1) when H<=3 (x=3 checked)
        if H<=3:
            lo=min(h.values()); N=6*m+1
            for j in range(3):
                g=[v+j*m*(h[v]-lo) for v in range(n)]
                assert len({a%N for a in g})==n and sorted(abs(g[a]-g[b]) for a,b in E)==list(range(j*m+1,j*m+m+1))
print("trees with a marked leaf",len(need),"candidate 16 fails for",len(need-have),"two-level form fails for",len(need-have2),"; stretch check passed")
print("flips of the length-1 edge that stay graceful:",flip)
print("single-wall steps",steps,"only renaming two leaves of one node:",same,"giving a different drawing, by shorter length k:",dict(real),"of these with the length-1 edge turned over:",turned); print("example",ex[:2])
print("least levels:",{l:list(lv.values()).count(l) for l in set(lv.values())}); print("leaf pairs",pairs,"leaf comes off alone",shadow, round(shadow/pairs,4))
