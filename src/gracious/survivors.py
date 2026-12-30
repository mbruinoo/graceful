# how many rooted trees with no piece are there, by number of edges?  python3 survivors.py d6.pkl [max]
# (rooted trees with no piece cut away from the root; counted exactly as trees, from the closure's kinds)
import pickle, sys
from math import comb
allst, allty, plants, joins = pickle.load(open(sys.argv[1],'rb'))
M = int(sys.argv[2]) if len(sys.argv)>2 else 45
step = {(i,j): m for i,j,m in joins}
N = [dict() for _ in allst]; N[0][0] = 1          # node state -> {edges: number of trees}
byj = {}
for i,j in step: byj.setdefault(j,[]).append(i)
for s in range(1, M+1):
    c = {}                                          # branch kind -> number of branches with s edges
    for i,j in plants.items():
        if N[i].get(s-1): c[j] = c.get(j,0)+N[i][s-1]
    for j,cj in c.items():
        order = byj.get(j,[])
        # add m copies of branches of kind j and size s: C(cj+m-1, m) multisets
        snap = [(i, dict(N[i])) for i in range(len(N)) if N[i]]
        for i,d in snap:
            st = i
            for m in range(1, M//s+1):
                st = step.get((st,j))
                if st is None: break
                w = comb(cj+m-1, m)
                for n,v in d.items():
                    if n+m*s <= M: N[st][n+m*s] = N[st].get(n+m*s,0)+v*w
    for n in (2*s-1, 2*s):               # every branch at the centroid has at most (n+1)//2 edges
        if s == (n+1)//2 and 20 < n <= M:
            t = sum(N[i].get(n,0) for i in range(len(N)))
            print(f"centroid {n} edges: {t:,} trees with no piece at all", flush=True)
    if s<=M:
        tot = sum(N[i].get(s,0) for i in range(len(N)))
        if s>=18: print(f"{s} edges: {tot:,} rooted trees with no downward piece", flush=True)
