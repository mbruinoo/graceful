# Shrink test, variant from the author's note "create the longest branch" (18 Dec 2026): under shrink.py's strict rule, does a placement
# whose two END dots are joined by a bracket (wall-to-wall bracket) get stuck less often? usage: python3 shrink_span.py N KMAX
import sys, itertools, networkx as nx
from collections import defaultdict
n=int(sys.argv[1]); KMAX=int(sys.argv[2]); m=n-1
tot=defaultdict(lambda:[0,0,0,0]); ex=None
for T in nx.nonisomorphic_trees(n):
    E=list(T.edges()); ES={frozenset(e) for e in E}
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
            for t in range(-k,2*k+1):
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
        for p in S:
            sp=frozenset((p.index(0),p.index(K))) in ES
            t=tot[K-m]; t[0 if sp else 2]+=1
            if p not in g:
                t[1 if sp else 3]+=1
                if sp and (ex is None or K<ex[0]): ex=(K,E,p)
print('n=%d'%n)
for s,(a,b,c,d) in sorted(tot.items()): print('  %d spare: wall-to-wall bracket present %d, of which stuck %d | absent %d, of which stuck %d'%(s,a,b,c,d))
if ex: K,E,p=ex; print('  stuck despite wall-to-wall: #e='+'.'.join('%d-%d'%e for e in E)+'&p='+'.'.join(map(str,p))+'&k=%d'%K)
