"""Runs that must fail: each drops one hypothesis."""
import random
from common import *
from thm_a import check, bound
from thm_b import shape, exact
rng = random.Random(8)
def fails(f):
    try: f(); return False
    except AssertionError: return True
def in_order(nb, order):
    """the numbering of section 1 in an arbitrary order; largest |error|"""
    n = len(nb); col = [0] * n; seen = [0]; up = {0: -1}
    for u in seen:
        for v in nb[u]:
            if v != up[u]: up[v] = u; col[v] = 1 - col[u]; seen.append(v)
    x = [0] * n; lo = 0; hi = n - 1
    for u in order:
        if col[u] == 0: x[u] = lo; lo += 1
        else: x[u] = hi; hi -= 1
    L = sorted(abs(x[u] - x[v]) for u in range(n) for v in nb[u] if u < v)
    return max(abs(l - k) for k, l in enumerate(L, 1))
nb = [[v for v in (i - 1, i + 1) if 0 <= v < 20000] for i in range(20000)]; o = list(range(20000)); rng.shuffle(o)
print("path of 20000 nodes, |k-th length - k| at most: in a random order (not growing)", in_order(nb, o), "; along the path", in_order(nb, range(20000)))
# the biggest branch first instead of last: the bound on w breaks
nb = shape("subdiv40", 200000, rng); n = len(nb); r = next(u for u in range(n) if len(nb[u]) == 1)
par = depth_first(nb, r); kids = [[] for _ in range(n)]
for i in range(1, n): kids[par[i]].append(i)
size = [1] * n
for i in range(n - 1, 0, -1): size[par[i]] += size[i]
name = [0] * n; p2 = []; st = [0]
while st:
    u = st.pop(); name[u] = len(p2); p2.append(-1 if u == 0 else name[par[u]]); st.extend(sorted(kids[u], key=lambda v: size[v]))
print("largest branch last: w =", max(cuts(par)[1:]), " first: w =", max(cuts(p2)[1:]), " bound", round(bound(n, 3), 1))
# C below the theorem's
print("C one below 56 D^2 w refused:", fails(lambda: exact(par, C=56 * 9 * max(cuts(par)[1:]) - 1)))
