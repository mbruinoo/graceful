# Same tree, k brackets moved at once.  A placement is its position list (where each bracket starts); two placements
# of the same tree at Hamming distance h differ by moving h brackets.  For h <= 1, 2, 3, 4: components of the graph on
# the placements of each tree, and how many stuck placements cannot reach a free one ("sealed").
import sys, itertools
from collections import defaultdict
from core import tree, leaves, defect
from sametree import canon, free
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; byshape = defaultdict(list)
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if tree(E, n): byshape[canon(E, n)].append((pos, free(E, n)))
    tot = sum(len(P) for P in byshape.values()); stuck = sum(1 for P in byshape.values() for p, f in P if not f)
    line = f"n={n}: trees {len(byshape)}; placements {tot}; stuck {stuck};"
    for h in (1, 2, 3, 4):
        comps = sealed = 0
        for P in byshape.values():
            N = len(P); par = list(range(N))
            def f(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            for i in range(N):
                pi = P[i][0]
                for j in range(i + 1, N):
                    if sum(a != b for a, b in zip(pi, P[j][0])) <= h: par[f(i)] = f(j)
            roots = defaultdict(list)
            for i in range(N): roots[f(i)].append(P[i][1])
            comps += len(roots); sealed += sum(len(v) for v in roots.values() if not any(v))
        line += f"  move<={h}: components {comps}, sealed placements {sealed};"
    print(line, flush=True)
