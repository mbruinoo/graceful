"""anyD.py: after any D move (any mu), is one of the gaps next to X or Y a comb gap?"""
import sys, collections, pl
from comb import comb_type
M = int(sys.argv[1]); c = collections.Counter()
for m in range(1, M + 1):
    for lo in pl.placements(m):
        for g1, g2, tx, ty, nlo in pl.D_moves(lo):
            X, Y = g1, g2 + 1
            n = sum(1 for h in {X, X + 1, Y, Y + 1} if comb_type(nlo, h))
            c[(min(g2 - g1, 3), n > 0)] += 1
print(sorted(c.items()))
