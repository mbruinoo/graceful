# Which gadgets O have a split of Q(O) into two Ferrers halves (lam' u -lam, mu' u -mu)?
import sys, itertools
from collections import Counter
from ferrers2 import search
def T_of(O): return [v for a in O for v in range(1, a+1)]
if __name__ == "__main__":
    N = int(sys.argv[1])
    print("W:")
    for a, b, c in itertools.combinations(range(1, N+1), 3):
        r = search(T_of((a, b, c)), a+b+c, 1)
        if r: print(" ", (a, b, c), r[0])
    print("L:")
    for b in range(1, N+1):
        for c in range(1, N+1):
            if (b, c) == (1, 1): continue
            r = search(T_of((b, c, c)), b+2*c, 1)
            if r: print(" ", (b, c, c), r[0])
