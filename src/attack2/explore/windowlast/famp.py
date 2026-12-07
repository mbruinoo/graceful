"""Family P(m): top block of k = 6m-1 legs of length 2 at offset m.
Outers X=[m+1,5m-2] and Y=[7m+2,9m+2]. Legs given as (inner, outer)."""
import sys; sys.dont_write_bytecode=True
from check import check
def P_legs(m):
    L=[]
    for x in range(m+1,2*m+1):   L.append((2*x+7*m+2, x))        # d = x+7m+2
    for x in range(2*m+1,3*m+2): L.append((2*x+5*m+1, x))        # d = x+5m+1
    for x in range(3*m+2,4*m+1): L.append((2*x-m, x))            # d = x-m
    for x in range(4*m+1,5*m-1): L.append((2*x-3*m+1, x))        # d = x-3m+1
    L.append((5*m+2, 7*m+2))                                     # d = 2m
    for y in range(7*m+3,8*m):   L.append((2*y-3*m-1, y))        # d = y-3m-1
    L.append((7*m-1, 8*m))                                       # d = m+1
    L.append((5*m, 8*m+1))                                       # d = 3m+1
    for y in range(8*m+2,9*m):   L.append((2*y-5*m, y))          # d = y-5m
    L.append((5*m-1, 9*m))                                       # d = 4m+1
    L.append((5*m+1, 9*m+1))                                     # d = 4m
    L.append((7*m+1, 9*m+2))                                     # d = 2m+1
    return L
if __name__=='__main__':
    M=int(sys.argv[1]) if len(sys.argv)>1 else 300
    res={m:check(m,6*m-1,P_legs(m)) for m in range(1,M+1)}
    bad=[(m,r[1]) for m,r in res.items() if not r[0]]
    print('P: k=6m-1, m=1..%d; failures:'%M, bad[:10], len(bad))
