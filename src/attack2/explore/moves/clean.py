# Which same-tree moves unseal stuck placements?  Move sets, each allowing any number of brackets:
#   J  one bracket jumps          S  a group of brackets all slide by the same amount
#   F  a group of brackets is turned over about one centre c: (a,b) -> (c-b, c-a)
# For each set: components and sealed stuck placements (no free placement reachable inside the same tree).
import sys, itertools
from collections import defaultdict
from core import tree
from sametree import canon, free
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; byshape = defaultdict(list)
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if tree(E, n): byshape[canon(E, n)].append((pos, free(E, n)))
    sets = ['J', 'S', 'F', 'JS', 'JF', 'SF', 'JSF']; res = {s: [0, 0] for s in sets}; stuck = 0
    for P in byshape.values():
        N = len(P); stuck += sum(1 for p, f in P if not f); rel = []
        for i in range(N):
            for j in range(i + 1, N):
                mv = [(d + 1, a, b) for d, (a, b) in enumerate(zip(P[i][0], P[j][0])) if a != b]
                t = ''
                if len(mv) == 1: t += 'J'
                if len({b - a for d, a, b in mv}) == 1: t += 'S'
                if len({a + d + b for d, a, b in mv}) == 1: t += 'F'
                if t: rel.append((i, j, t))
        for s in sets:
            par = list(range(N))
            def f(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            for i, j, t in rel:
                if set(t) & set(s): par[f(i)] = f(j)
            roots = defaultdict(list)
            for i in range(N): roots[f(i)].append(P[i][1])
            res[s][0] += len(roots); res[s][1] += sum(len(v) for v in roots.values() if not any(v))
    print(f"n={n}: trees {len(byshape)}; stuck {stuck}; " + "; ".join(f"{s}: {c} pieces, {z} sealed" for s, (c, z) in res.items()), flush=True)
