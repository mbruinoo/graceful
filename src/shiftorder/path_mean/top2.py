"""Numberings that contain both of the two longest lengths: formula 2(n-3)! sum d(d-1) - 2 (n-4)! (paths of 4 nodes), against brute force, and the
claim that the path alone is lowest.  python3 top2.py [n]: brute force to 7, formula for all trees to n."""
import sys, os
from itertools import permutations
from math import factorial as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
top = int(sys.argv[1]) if len(sys.argv) > 1 else 14; T = all_trees(top)
def form(g):
    n = len(g); d = [len(a) for a in g]
    return 2 * F(n - 3) * sum(k * (k - 1) for k in d) - 2 * F(n - 4) * sum((d[a] - 1) * (d[b] - 1) for a in range(n) for b in g[a] if a < b)
for n in range(4, top + 1):
    if n <= 7:
        for s in T[n]:
            g = tree(s); c = sum({n - 1, n - 2} <= {abs(v[a] - v[b]) for a in range(n) for b in g[a]} for v in permutations(range(n)))
            assert c == form(g), (s, c, form(g))
    P = path(n); assert all(form(tree(s)) > form(tree(P)) for s in T[n] if s != P)
    print(n, "formula", "= brute force," if n <= 7 else "", "path alone lowest:", form(tree(P)))
