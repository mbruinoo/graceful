# Shrink test (from the author's playground play, 18 Dec 2026): keep ALL BRACKETS DIFFERENT, move one dot at a time,
# never let the line get longer. From which all-different placements is a graceful one (span m) reachable?
# usage: python3 shrink.py N KMAX   (needs networkx; N=7 KMAX=10 takes about 2 min)
import sys, itertools, networkx as nx
from collections import defaultdict
def run(n, KMAX):
    m = n-1; out=[]
    for T in nx.nonisomorphic_trees(n):
        E = list(T.edges())
        def ok(p): 
            s=set()
            for a,b in E:
                d=abs(p[a]-p[b])
                if d in s: return False
                s.add(d)
            return True
        by = defaultdict(set)
        for K in range(m, KMAX+1):
            for slots in itertools.combinations(range(1,K), n-2):
                sl=(0,)+slots+(K,)
                for p in itertools.permutations(sl):
                    if ok(p): by[K].add(p)
        good=set(by[m]); stats={}
        def nbrs(p,k):
            for v in range(n):
                others=[x for i,x in enumerate(p) if i!=v]; lo,hi=min(others),max(others); occ=set(others)
                for t in range(hi-k, lo+k+1):
                    if t in occ or t==p[v]: continue
                    q=list(p); q[v]=t; mn=min(q)
                    q=tuple(x-mn for x in q)
                    yield q, max(q)
        for K in range(m+1, KMAX+1):
            S=by[K]; g=set(); adj=defaultdict(list)
            for p in S:
                for q,sp in nbrs(p,K):
                    if sp<K:
                        if q in good: g.add(p)
                    elif sp==K and q in S: adj[q].append(p)
            st=list(g)
            while st:
                x=st.pop()
                for y in adj[x]:
                    if y not in g: g.add(y); st.append(y)
            good|=g; stats[K]=(len(g),len(S))
        out.append((sorted(d for _,d in T.degree()), len(by[m]), stats))
    return out
n=int(sys.argv[1]); KMAX=int(sys.argv[2])
tot=defaultdict(lambda:[0,0]); worst=None
for deg,ng,stats in run(n,KMAX):
    for K,(g,s) in stats.items(): tot[K][0]+=g; tot[K][1]+=s
    bad=[(K,s-g) for K,(g,s) in stats.items() if g<s]
    if bad: print(' tree degrees',deg,'graceful',ng,'stuck states (span,count):',bad)
print('n=%d'%n, {K:'%d/%d'%tuple(v) for K,v in sorted(tot.items())})
