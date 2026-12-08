"""E9: in final chain placements (band placements), for every pair of arm leaves v,w on different
arms, which must go first (Lemma LR: P(v|w) fails => w before v)?  Compare with chain index of their
arms (index i of S_i)."""
import sys, random
from collections import Counter
from tlib import d4_chain
rng = random.Random(1); c = Counter(); n_ok = 0
for t in range(int(sys.argv[1])):
    k = rng.randint(2, 12); beta = rng.randint(0, 4)
    if (k + beta) % 2 == 0: beta += 1
    sv = [rng.randint(1, 8) for _ in range(k)]
    r = None
    for a in range(30):
        r = d4_chain(sv, ['random'] * k, beta)
        if r: break
    if not r: continue
    n, E, S = r; idx = {a: i for i, a in enumerate(S)}
    leaves = [(a, z) for a, z in E if a != 0]
    for (a, v) in leaves:
        rv = abs(a - v)
        for (b, w) in leaves:
            if (b, w) == (a, v): continue
            rw = abs(b - w); over = min(b, w) < v < max(b, w)
            if over != (rw > rv):  # P(v|w) fails: w must go before v
                ia, ib = idx[a], idx[b]
                c[('v', 'T' if a > v else 'B', 'w', 'T' if b > w else 'B', 'w later' if ib > ia else 'w earlier', 'w ' + ('in' if min(v, 2*0+v) and False else ''))] += 1
print(dict(c))
