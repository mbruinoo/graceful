# verify.py -- Theorem B checks.  (1) exhaustive: every size vector with sizes in [2, H] and exactly one odd
# multiplicity; build by assemble.py, check the tree (check.py); for small J also compare with the exact
# decision of cover.py.  (2) random vectors for larger J.   Usage: python3 verify.py gadgets_N.jsonl.gz
import sys, random
from collections import Counter
from assemble import load_gadgets, build, profile, excluded
from check import check
from cover import vectors, reached, odd_mults

G = load_gadgets(sys.argv[1]); N = max(max(O) for O in G)

def one(J, v):
    c, z, f, O = profile(J, v)
    if excluded(z, O): return "excluded"
    m, e, s = build(J, list(v), G)
    r = check(J, 4, list(v), m, e)
    assert r is True, (J, v, r)
    return "built"

exh = [(5, 9, True), (7, 6, True), (9, 5, True), (11, 4, False), (13, 4, False), (15, 3, False)]
for J, H, exact in exh:
    st = Counter()
    for v in vectors(J, 2, H):
        if odd_mults(v) != 1: continue
        r = one(J, v); st[r] += 1
        if exact:
            ex = reached(J, v) is not None
            assert ex == (r == "built"), (J, v, r, ex)
    print("J=%d sizes 2..%d: %s%s" % (J, H, dict(st), " (agrees with exact decision)" if exact else ""))
rng = random.Random(1); st = Counter()
for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    k = rng.randint(2, N); J = 2 * k + 1; top = rng.choice([3, 4, 6, 10, 30])
    p = [rng.randint(2, top) for _ in range(k)]; c = rng.randint(2, top)
    v = sorted([c] + p + p, reverse=True)
    if odd_mults(v) != 1: continue
    st[one(J, v)] += 1
print("random, odd J <= %d: %s" % (2 * N + 1, dict(st)))
