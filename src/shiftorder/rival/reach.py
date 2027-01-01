"""python3 reach.py <dir> : three-legged labellings within 1, 2, 3, 4 slides of the path's (sets of arcs), per set of the path; 7 to 13 nodes."""
import sys
for n in range(7, 14):
    K = {}
    for l in open(f"{sys.argv[1]}/l{n}"): v = tuple(map(int, l.split())); K[v[3:]] = v[0]
    L = [n - 1 - i for i in range(n - 1)]
    nb = lambda X: [Y for i, l in enumerate(L) for s in range(n - l) if s != X[i] for Y in [X[:i] + (s,) + X[i + 1:]] if Y in K]
    lev = {X for X in K if K[X] == 0}; p = len(lev); mn = min(sum(K[Y] > 0 for Y in nb(X)) for X in lev); seen = set(lev); r = []
    for t in range(4): lev = {Y for X in lev for Y in nb(X)} - seen; seen |= lev; r.append(round(sum(K[Y] > 0 for Y in seen) / p, 2))
    print(n, "fewest slides out", mn, "reached", r, "needed", round((n - 2) * (n - 3) / 6, 2), "all", round((len(K) - p) / p, 2), flush=True)
