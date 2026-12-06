# Hypothesis: a multiset on [-k,k] with every value present at least once and sum 0 is a jump multiset.
# Also: variants with 0 absent (punctured) and sparse supports.
import itertools, sys
from jump import is_jump
def test(vals, extra_max, need_all=True):
    bad = []; n = 0
    for extra in itertools.product(range(extra_max+1), repeat=len(vals)):
        cnt = [e + (1 if need_all else 0) for e in extra]
        X = [v for v, c in zip(vals, cnt) for _ in range(c)]
        if sum(X) or not X: continue
        n += 1
        if not is_jump(X): bad.append(tuple(cnt))
    return n, bad
for k in range(1, 5):
    for E in range(0, 6 - k):
        n, bad = test(list(range(-k, k+1)), E)
        print("full k", k, "extra<=", E, "tested", n, "fail", len(bad), bad[:5])
for k in range(1, 5):
    for E in range(0, 6 - k):
        vals = [v for v in range(-k, k+1) if v]
        n, bad = test(vals, E)
        print("punct k", k, "extra<=", E, "tested", n, "fail", len(bad), bad[:5])
