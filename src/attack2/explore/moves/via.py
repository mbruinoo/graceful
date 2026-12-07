# Are the essential 2- and 3-bracket same-tree moves just single jumps taken one at a time THROUGH OTHER TREES?
# For each essential pair (see three_b.py) try every order of moving the brackets one by one; a route counts if every
# intermediate position list is a tree (of any shape).
import sys, itertools
from collections import defaultdict, Counter
from core import tree
from sametree import canon
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; byshape = defaultdict(list)
    def E(pos): return tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        if tree(E(pos), n): byshape[canon(E(pos), n)].append(pos)
    out = []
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
            for i, j in pairs[h]:
                if h > 1 and f(i) != f(j):
                    idx = [d for d in range(m) if P[i][d] != P[j][d]]; ok = False
                    for order in itertools.permutations(idx):
                        cur = list(P[i]); good = True
                        for d in order[:-1]:
                            cur[d] = P[j][d]
                            if not tree(E(cur), n): good = False; break
                        if good: ok = True; break
                    out.append((h, ok))
            for i, j in pairs[h]: par[f(i)] = f(j)
    c = Counter(out)
    print(f"n={n}: essential 2-bracket moves {c[(2,True)]+c[(2,False)]}, of which two jumps through another tree {c[(2,True)]}; essential 3-bracket moves {c[(3,True)]+c[(3,False)]}, of which three jumps through other trees {c[(3,True)]}", flush=True)
