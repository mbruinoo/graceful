# Bracket view of same-tree moves.  For pairs of placements of one tree differing in exactly h brackets (h = 1, 2, 3),
# keeping only ESSENTIAL pairs (not already joined by moves of fewer brackets), classify the moved brackets:
#   shift    every moved bracket slides by the same amount s
#   flip     every moved bracket (a,b) goes to (c-b, c-a) for one centre c   (a group of brackets turned over in place)
#   mixed    neither
# and whether the moved brackets are connected as a subgraph (one piece) and how many labels they touch.
import sys, itertools
from collections import defaultdict, Counter
from core import tree
from sametree import canon
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; byshape = defaultdict(list)
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if tree(E, n): byshape[canon(E, n)].append(pos)
    tab = {h: Counter() for h in (1, 2, 3)}; ex = {}; ess = Counter(); allp = Counter()
    for P in byshape.values():
        N = len(P); par = list(range(N))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        pairs = defaultdict(list)
        for i in range(N):
            for j in range(i + 1, N):
                h = sum(a != b for a, b in zip(P[i], P[j]))
                if h <= 3: pairs[h].append((i, j))
        for h in (1, 2, 3):
            new = [(i, j) for i, j in pairs[h] if f(i) != f(j)]; allp[h] += len(pairs[h]); ess[h] += len(new)
            for i, j in new:
                mv = [(d + 1, P[i][d], P[j][d]) for d in range(m) if P[i][d] != P[j][d]]
                sh = {b - a for d, a, b in mv}; cs = {a + d + b for d, a, b in mv}
                kind = 'shift' if len(sh) == 1 else 'flip' if len(cs) == 1 else 'mixed'
                if kind == 'shift': kind += f" by {abs(sh.pop())}"
                old = [(a, a + d) for d, a, b in mv]; comp = {}
                for a, b in old: comp.setdefault(a, a); comp.setdefault(b, b)
                def g(x):
                    while comp[x] != x: x = comp[x]
                    return x
                for a, b in old: comp[g(a)] = g(b)
                key = (kind, 'one piece' if len({g(x) for x in comp}) == 1 else 'separate')
                tab[h][key] += 1; ex.setdefault((h, key), (old, [(b, b + d) for d, a, b in mv]))
            for i, j in pairs[h]: par[f(i)] = f(j)
    for h in (1, 2, 3):
        print(f"n={n} h={h}: pairs {allp[h]}, essential {ess[h]}")
        for key, c in tab[h].most_common(10):
            a, b = ex[(h, key)]; print(f"    {c:6d}  {key[0]:12s} {key[1]:10s} e.g. {a} -> {b}")
    sys.stdout.flush()
