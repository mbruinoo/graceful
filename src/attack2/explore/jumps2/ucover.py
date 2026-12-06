# Which zero-free interval-support X are disjoint unions of pieces from
# K = T2 (Thm 21.12: negatives in {1,2}, positive value set [1,M]) or its mirror?
import sys
from functools import lru_cache
from collections import Counter
def inK(P,N):
    # P,N tuples of counts indexed by value 1..
    if sum(i*c for i,c in enumerate(P,1))!=sum(i*c for i,c in enumerate(N,1)) or sum(P)==0: return False
    def interval(C):
        vs=[i for i,c in enumerate(C,1) if c]; return vs==list(range(1,len(vs)+1))
    def small(C): return all(c==0 for i,c in enumerate(C,1) if i>2)
    return (small(N) and interval(P)) or (small(P) and interval(N))
def covered(P,N):
    P=tuple(P);N=tuple(N)
    @lru_cache(None)
    def go(P,N):
        if sum(P)==0 and sum(N)==0: return True
        if inK(P,N): return True
        # choose a sub-piece containing the first nonzero positive value (to break symmetry), brute force
        import itertools
        rp=[range(c+1) for c in P]; rn=[range(c+1) for c in N]
        i0=next(i for i,c in enumerate(P) if c)
        for a in itertools.product(*rp):
            if a[i0]==0: continue
            if a==P: continue
            sa=sum(i*c for i,c in enumerate(a,1))
            for b in itertools.product(*rn):
                if sum(i*c for i,c in enumerate(b,1))!=sa: continue
                if inK(a,b):
                    if go(tuple(x-y for x,y in zip(P,a)),tuple(x-y for x,y in zip(N,b))): return True
        return False
    return go(P,N)
for l in sys.stdin:
    x=list(map(int,l.split()))[1:]
    M=max(x); m=-min(x)
    P=[0]*M; N=[0]*m
    for v in x:
        if v>0: P[v-1]+=1
        else: N[-v-1]+=1
    print('COV' if covered(P,N) else 'UNC', l.strip())
