from itertools import combinations_with_replacement as cwr
from collections import Counter
from truth import solve
def hyp(sz):
    c = Counter(sz); vs = sorted(c, reverse=True); N = 0
    for v in vs:
        N += c[v]
        if not (N == 1 or (N % 2 == 0 and N >= 4)): return False
    return True
vecs = [list(s) for s in cwr(range(4, 0, -1), 8) if min(s) == 1 and hyp(list(s))]
print(len(vecs), "J=8 vectors, sizes 1..4, min 1, satisfying U.7 partial-sum hypothesis", flush=True)
res = Counter()
for v in vecs:
    r, err = solve(8, v, tl=300, workers=4)
    res[r] += 1
    if r != "SAT" or err: print("NOT SAT", v, r, err, flush=True)
print(dict(res))
