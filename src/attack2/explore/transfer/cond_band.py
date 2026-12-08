"""E7: all buildable placements m <= M that are band placements (vertex 0 = centre c, its neighbours
fill 1..p and m-t+1..m, every other vertex a leaf of a c-neighbour lying between the blocks); every
pair transfer between a top and a bottom arm.  Tally preserved/broken with and without NEST."""
import sys
from collections import Counter
from tstep import build_levels, transfers, adj_of
M = int(sys.argv[1]); L = build_levels(M)

def band(m, E):
    A = adj_of(E); N0 = sorted(A[0])
    p = 0
    while p + 1 in A[0]: p += 1
    top = [w for w in N0 if w > p]
    if top and top != list(range(m - len(top) + 1, m + 1)): return None
    lo, hi = p, m - len(top) + 1
    for w in range(lo + 1, hi):
        if len(A[w]) != 1 or A[w][0] not in A[0]: return None
    return lo, hi

for m in range(4, M + 1):
    c = Counter(); ex = {}
    for E in L[m]:
        b = band(m, E)
        if not b: continue
        lo, hi = b; A = adj_of(E)
        c['bandplacements'] += 1
        for kind, u, v, mv, F in transfers(m, E):
            if kind != 'pair' or u == 0 or v == 0: continue
            if not ((u <= lo and v >= hi) or (u >= hi and v <= lo)): continue
            x, y = sorted(mv)
            Lh, Sh = sorted([abs(u - x), abs(u - y)])[::-1]
            nest = True
            for w in range(lo + 1, hi):
                if w in (x, y): continue
                lz = abs(w - A[w][0]); inside = x < w < y
                if inside != (Sh < lz < Lh): nest = False; break
            ok = F in L[m]
            arms = [a for a in A[0] if a != u and any(len(A[w]) == 1 for w in A[a] if w != 0)]
            outer = all(a < min(u, v) or a > max(u, v) for a in arms)
            c[('all', ok)] += 1; c[('nest', ok)] += nest; c[('outer', ok)] += outer; c[('both', ok)] += outer and nest
            if outer and not ok and 'outer' not in ex: ex['outer'] = (sorted(E), u, v, (x, y), sorted(F))
            if outer and nest and not ok and 'both' not in ex: ex['both'] = (sorted(E), u, v, (x, y), sorted(F))
            if nest and not ok and 'nest' not in ex: ex['nest'] = (sorted(E), u, v, (x, y), sorted(F))
            if not ok and 'all' not in ex: ex['all'] = (sorted(E), u, v, (x, y), sorted(F))
    print('m', m, 'band', c['bandplacements'], 'all pres/broken', c[('all', True)], c[('all', False)],
          'NEST', c[('nest', True)], c[('nest', False)], 'OUTER', c[('outer', True)], c[('outer', False)], 'BOTH', c[('both', True)], c[('both', False)], flush=True)
    for k, e in ex.items(): print('   ex', k, e)
