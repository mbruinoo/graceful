"""Family Q(m): top block of k = 6m+1 legs of length 2 at offset m.
Outers X=[m+1,5m] and Y=[7m+3,9m+3]. Legs given as (inner, outer)."""
import sys; sys.dont_write_bytecode=True
from check import check
def Q_legs(m):
    L=[]
    for x in range(m+1,2*m+1):   L.append((2*x+7*m+3, x))        # d = x+7m+3
    for x in range(2*m+1,3*m+2): L.append((2*x+5*m+2, x))        # d = x+5m+2
    for x in range(3*m+2,4*m+1): L.append((2*x-m, x))            # d = x-m
    for x in range(4*m+1,5*m+1): L.append((2*x-3*m+1, x))        # d = x-3m+1
    for y in range(7*m+3,8*m+2): L.append((2*y-3*m-1, y))        # d = y-3m-1
    L.append((5*m+1, 8*m+2))                                     # d = 3m+1
    L.append((7*m+2, 8*m+3))                                     # d = m+1
    for y in range(8*m+4,9*m+3): L.append((2*y-5*m-2, y))        # d = y-5m-2
    L.append((5*m+2, 9*m+3))                                     # d = 4m+1
    return L
if __name__=='__main__':
    M=int(sys.argv[1]) if len(sys.argv)>1 else 300
    bad=[m for m in range(1,M+1) if not check(m,6*m+1,Q_legs(m))[0]]
    print('Q: k=6m+1, m=1..%d; failures:'%M, bad[:20], len(bad))
