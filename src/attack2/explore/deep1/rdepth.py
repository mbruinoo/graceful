"""rdepth.py: for each rooted tree (T, v), m <= M: the least depth r at which v can be fed in some LD-buildable
placement: by L at an L-gap (receiver at depth r), or by D0 at a comb gap (r, s) as a short receiver.
Prints, per m, how many rooted trees need r = 1, 2, 3, ... and the smallest ones that cannot get r <= 1, r <= 2."""
import sys, pickle, collections, pl
from bld import adj

from comb import comb_type
def canon(A, v, p=-1):
    return '(' + ''.join(sorted(canon(A, w, v) for w in A[v] if w != p)) + ')'
M = int(sys.argv[1])
allp, bL, bLD = pickle.load(open('bld%d.pkl' % M, 'rb'))
for m in range(2, M + 1):
    best = {}; bestL = {}; allR = set(); alpha_trees = set(); alltrees = set()
    for lo in allp[m]:
        A = adj(lo); cs = [canon(A, v) for v in range(m + 1)]
        allR.update(cs)
        tcan = min(cs); alltrees.add(tcan)
        if lo not in bLD[m]: continue
        for g in range(0, m + 2):
            t = comb_type(lo, g)
            if not t: continue
            r, s = t
            if r == 1 and s == 1: alpha_trees.add(tcan)
            if r == s:   # L receivers
                for x in (g - r, g + r - 1):
                    if 0 <= x <= m:
                        bestL[cs[x]] = min(bestL.get(cs[x], 99), r); best[cs[x]] = min(best.get(cs[x], 99), r)
        for g1, g2, tx, ty, nlo in pl.D_moves(lo, maxmu=0):
            r, s_ = comb_type(lo, g1)
            X, Y = g1, g1 + 1
            sh = lambda z: z + 2 * (z >= g1)
            for t, P in ((tx, X), (ty, Y)):
                if abs(sh(t) - P) == r: best[cs[t]] = min(best.get(cs[t], 99), r)
    dist = collections.Counter(best.get(c, 99) for c in allR); distL = collections.Counter(bestL.get(c, 99) for c in allR)
    print('m=%d rooted %d | least r (L or D0-short): %s | L only: %s | trees with an LD-buildable alpha placement: %d of %d'
          % (m, len(allR), dict(sorted(dist.items())), dict(sorted(distL.items())), len(alpha_trees), len(alltrees)))
    for k in (1, 2):
        ex = sorted([c for c in allR if best.get(c, 99) > k], key=len)[:2]
        if ex: print('    first rooted trees needing r > %d:' % k, ex)
