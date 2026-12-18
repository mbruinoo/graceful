# Shrink test, variant from the author's recording (18 Dec 2026): when stuck under shrink.py's rule, ONE move may lengthen
# the line by one slot; all brackets stay different throughout. usage: python3 shrink_lift.py N KMAX (7 10 takes about 5 min)
import sys, itertools, networkx as nx
from collections import defaultdict
n=int(sys.argv[1]); KMAX=int(sys.argv[2]); m=n-1; AB="ABCDEFGH"
tot=defaultdict(lambda:[0,0,0]); ex=None
for T in nx.nonisomorphic_trees(n):
    E=list(T.edges())
    def ok(p):
        s=set()
        for a,b in E:
            d=abs(p[a]-p[b])
            if d in s: return False
            s.add(d)
        return True
    by={K:{p for sl in itertools.combinations(range(1,K),n-2) for p in itertools.permutations((0,)+sl+(K,)) if ok(p)} for K in range(m,KMAX+1)}
    def nbrs(p,k):
        for v in range(n):
            occ=set(p)-{p[v]}
            for t in range(-k-1,2*k+2):
                if t in occ or t==p[v]: continue
                q=list(p); q[v]=t; mn=min(q); q=tuple(x-mn for x in q)
                if max(q)<=k and ok(q): yield q
    good=set(by[m])
    for K in range(m+1,KMAX+1):
        S=by[K]; g=set(); adj=defaultdict(list)
        for p in S:
            for q in nbrs(p,K):
                if max(q)<K:
                    if q in good: g.add(p)
                elif q in S: adj[q].append(p)
        st=list(g)
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in g: g.add(y); st.append(y)
        good|=g
    for K in range(m+1,KMAX):
        for p in by[K]:
            if p in good: continue
            tot[K][0]+=1
            if any(max(q)==K+1 and q in good for q in nbrs(p,K+1)): tot[K][1]+=1
            else:
                tot[K][2]+=1
                if ex is None or K<ex[0]: ex=(K,E,p)
print('n=%d'%n,{K-m:'stuck %d, freed by one lengthening %d, still stuck %d'%tuple(v) for K,v in sorted(tot.items())})
if ex: K,E,p=ex; print(' still-stuck example: #e='+'.'.join('%d-%d'%e for e in E)+'&p='+'.'.join(map(str,p))+'&k=%d'%K)
