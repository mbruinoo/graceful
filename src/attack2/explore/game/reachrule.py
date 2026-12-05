# Test: a used set S (cells 0..m, 0 and m used, j interior cells used) is reachable
# iff for every t=1..j the 'outer' cells {1..t} u {m-t..m-1} hold at least t used cells.
import sys
from itertools import combinations
from reach import reach
from math import comb
def rule(S,m,j):
    for t in range(1,j+1):
        outer=set(range(1,t+1))|set(range(m-t,m))
        if len(S&outer)<t: return False
    return True
for n in range(4,int(sys.argv[1])+1):
    m=n-1; L=reach(n); ok=True; counts=[]
    for j,l in enumerate(L):
        R={frozenset(S-{0,m}) for S in l}
        P={frozenset(c) for c in combinations(range(1,m),j) if rule(set(c),m,j)}
        if R!=P: ok=False; print(n,j,"mismatch",len(R),len(P))
        k=n-2-j
        cat=comb(2*(j+1),j+1)//(j+2); bal=comb(n-1,k)-comb(n-1,k-1) if k>=1 else 1
        counts.append((len(R),min(cat,bal)))
    print(n,"rule matches reachable sets:",ok,"; layer counts == min(Catalan(j+1), C(n-1,k)-C(n-1,k-1)):",all(a==b for a,b in counts))
