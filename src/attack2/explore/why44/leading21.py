"""Leading-order (m -> infinity) analysis of spiral deals of (L,2,1).
Holes at x m, y m, z m (leaf a, 2-leg b, c).  Shadow of a hole at t m is |1-2t| m + O(1)
(Spiral Lemma).  Lengths: x, y, |z-y|.  Solve {|1-2x|,|1-2y|,|1-2z|} = {x,y,|z-y|} with
|z-y| <= y, all in [0,1], by enumerating signs and the matching."""
from fractions import Fraction as F
from itertools import permutations, product
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from types21 import solve3

sols = {}
singular = []
for sx, sy, sz, se in product((1, -1), repeat=4):
    # shadow_x = sx*(1-2x) etc ; length e = se*(z-y)
    shadow = [(-2 * sx, 0, 0, sx), (0, -2 * sy, 0, sy), (0, 0, -2 * sz, sz)]  # coeffs on x,y,z, const
    lens = [(1, 0, 0), (0, 1, 0), (0, -se, se)]
    for perm in permutations(range(3)):
        A, r = [], []
        for i in range(3):
            l = lens[perm[i]]
            A.append([shadow[i][k] - l[k] for k in range(3)])
            r.append(F(-shadow[i][3]))
        v = solve3(A, r)
        if v is None:
            singular.append((sx, sy, sz, se, perm)); continue
        x, y, z = v
        ok = all(0 <= t <= 1 for t in v) and sx * (1 - 2 * x) >= 0 and sy * (1 - 2 * y) >= 0 \
            and sz * (1 - 2 * z) >= 0 and se * (z - y) >= 0 and abs(z - y) <= y
        if ok:
            sols.setdefault(tuple(v), set()).add(('xyz'[perm.index(0)], 'xyz'[perm.index(1)], 'xyz'[perm.index(2)]))
for v in sorted(sols, key=lambda v: (max(t.denominator for t in v), v)):
    print([str(t) for t in v], "length a,b,e = shadow of", sorted(sols[v]))
print("singular systems:", len(singular))
for s in singular: print("  ", s)
