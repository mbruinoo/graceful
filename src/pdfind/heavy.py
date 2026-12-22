# heavy.py N D MIN: all rooted trees on N nodes whose root v has exactly D branches, each with at least MIN nodes, and no node of degree more than D (so v is a node of largest degree, bare of leaves)
import sys
from functools import lru_cache
from itertools import combinations_with_replacement as C
N,D,MIN=map(int,sys.argv[1:4])
@lru_cache(None)
def rooted(n,c):            # rooted trees on n nodes, every node with at most c children
    if n==1: return ['()']
    return ['('+''.join(sorted(f,reverse=True))+')' for k in range(1,c+1) for f in forests(n-1,k,1,c)]
def parts(n,k,lo):
    if k==1:
        if n>=lo: yield (n,)
        return
    for a in range(lo,n//k+1):
        for r in parts(n-a,k-1,a): yield (a,)+r
def forests(n,k,lo,c):
    for q in parts(n,k,lo):
        def go(i):
            if i==len(q): yield ();return
            j=i
            while j<len(q) and q[j]==q[i]: j+=1
            for f in C(rooted(q[i],c),j-i):
                for r in go(j): yield f+r
        yield from go(0)
for f in forests(N-1,D,MIN,D-1): print('('+''.join(sorted(f,reverse=True))+')')
