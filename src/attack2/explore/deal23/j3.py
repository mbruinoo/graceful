# J = 3, three distinct sizes: general deals (exact jump test) at every seam of the 174 stored
# J = 3 bases (../unequal/bases3.json) plus Theorem 20.3; deals at several seams add up.
import json, os, itertools, sys
from lib23 import seams, theorem203, check
from jump import is_jump
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
bases = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'unequal', 'bases3.json')))
bases = [[(a, b, list(c)) for a, b, c in st] for st in bases] + [theorem203(3, 1)]
def seam_set(st, p, tau):
    c = p - tau; el = [i for i, s in enumerate(st) if s[0] > p]
    R = set()
    for d in itertools.product(range(N + 1), repeat=len(el)):
        X = [st[i][1] - c for i, k in zip(el, d) for _ in range(k)]
        if sum(X) == 0 and is_jump(X):
            v = [0, 0, 0]
            for i, k in zip(el, d): v[i] = k
            R.add(tuple(v))
    return R
cover = set()
for st in bases:
    assert check(st) is None
    b0 = tuple(len(s[2]) for s in st)
    reach = {b0}
    for p, tau, el in seams(st):
        R = seam_set(st, p, tau)
        reach = {tuple(min(N+1, x + y) for x, y in zip(u, v)) for u in reach for v in R}
    for v in reach:
        if max(v) <= N: cover.add(tuple(sorted(v, reverse=True)))
allv = list(itertools.combinations_with_replacement(range(N, 0, -1), 3))
unc = [v for v in allv if v not in cover]
three = [v for v in allv if len(set(v)) == 3]
print("sizes <=", N, "vectors", len(allv), "covered", len(allv) - len(unc), "uncovered", len(unc))
print("three distinct sizes:", len(three), "covered", sum(1 for v in three if v in cover))
print("uncovered sample:", unc[:30])
