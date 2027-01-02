"""every tree of the theorem with k nodes off the pile (two stars left out), k and pile sizes from argv"""
import sys
from common import *
def flat(t, parent, out):
    out.append(parent); me = len(out)
    for c in t: flat(c, me, out)
k = int(sys.argv[1]); piles = [int(x) for x in sys.argv[2:]]
for a in range(1, k+1):
    for tv in trees(a):
        for P in forests(k-a):
            if any(s == L for s in P): continue
            if len(tv) == 1 and tv[0] and all(c == L for c in tv[0]) and not P: continue
            out = []                      # out[i-1] = parent of node i; node 1 = v
            flat(tv, 0, out)
            for s in P: flat(s, 0, out)
            for b in piles: print(b, len(out), *out)
