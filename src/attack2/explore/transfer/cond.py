"""E5: which simple conditions make a pair transfer (x+y = u+v) preserve buildability?
All buildable placements m <= M, all pair transfers; tally preserved/broken per condition."""
import sys
from collections import Counter
from tstep import build_levels, transfers, removable_set, adj_of
M = int(sys.argv[1]); L = build_levels(M)
for m in range(4, M + 1):
    c = Counter(); ex = {}
    for E in L[m]:
        A = adj_of(E)
        for kind, u, v, mv, F in transfers(m, E):
            if kind != 'pair': continue
            x, y = mv
            ok = F in L[m]
            cross = min(u, v) < min(x, y) and max(x, y) < max(u, v)
            common = set(A[u]) & set(A[v])           # u, v at distance 2 (siblings)
            sib = bool(common)
            # all leaves of u that lie strictly between u and v are moved?  ("whole pool")
            conds = {'all': True, 'cross': cross, 'cross&sib': cross and sib,
                     'cross&sib0': cross and sib and 0 in common,
                     'cross&u-leaves-only-x,y': cross and sorted(w for w in A[u] if len(A[w]) == 1) == sorted(mv)}
            for name, val in conds.items():
                if val:
                    c[(name, ok)] += 1
                    if not ok and name not in ex: ex[name] = (sorted(E), u, v, mv, sorted(F))
    print('m', m, {k: (c[(k, True)], c[(k, False)]) for k in ['all', 'cross', 'cross&sib', 'cross&sib0', 'cross&u-leaves-only-x,y']})
    for k, e in ex.items(): print('   ex', k, e)
