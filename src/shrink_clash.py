# From the author's recording (18 Dec 2026): tighten the line even if ONE clash appears, then fix the clash locally.
# Rule tested: single-dot moves (to an empty slot, or a swap with another dot); the line never gets longer; at most MAXC clashes at any time.
# Question: from every all-different placement, is a graceful one reachable?  usage: python3 shrink_clash.py N KMAX [MAXC=1]
import sys, itertools, networkx as nx
from collections import defaultdict, Counter
n=int(sys.argv[1]); KMAX=int(sys.argv[2]); MAXC=int(sys.argv[3]) if len(sys.argv)>3 else 1; m=n-1
tot=defaultdict(lambda:[0,0]); ex=None
for T in nx.nonisomorphic_trees(n):
    E=list(T.edges())
    def cl(p):
        c=Counter(abs(p[a]-p[b]) for a,b in E); return sum(v-1 for v in c.values())
    by={K:{p:cl(p) for sl in itertools.combinations(range(1,K),n-2) for p in itertools.permutations((0,)+sl+(K,))} for K in range(m,KMAX+1)}
    for K in by: by[K]={p:c for p,c in by[K].items() if c<=MAXC}
    def nbrs(p,k):
        for v in range(n):
            for t in range(-k,2*k+1):
                if t==p[v]: continue
                q=list(p)
                if t in p: q[p.index(t)]=p[v]
                q[v]=t; mn=min(q); q=tuple(x-mn for x in q)
                if max(q)<=k: yield q
    good={p for p,c in by[m].items() if c==0}
    # same-span closure at K=m too (clashed tight states that reach graceful)
    for K in range(m,KMAX+1):
        S=by[K]; g=set(p for p in S if p in good); adj=defaultdict(list)
        for p in S:
            for q in nbrs(p,K):
                mq=max(q)
                if mq<K:
                    if q in good: g.add(p)
                elif q in S: adj[q].append(p)
        st=list(g)
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in g: g.add(y); st.append(y)
        good|=g
        if K>m:
            for p,c in S.items():
                if c==0:
                    tot[K-m][1]+=1
                    if p not in g:
                        tot[K-m][0]+=1
                        if ex is None or K<ex[0]: ex=(K,E,p)
print('n=%d, at most %d clash:'%(n,MAXC),{s:'%d stuck of %d'%tuple(v) for s,v in sorted(tot.items())})
if ex: K,E,p=ex; print('  stuck example: #e='+'.'.join('%d-%d'%e for e in E)+'&p='+'.'.join(map(str,p))+'&k=%d'%K)
