"""Lead: can one rule replace the two tables when some pile's way leaves Q at a top?
Rule: that pile is u and supplies the long length (row U1); the other way is only "small" (no long length)."""
import random, collections
from core import *
NS = range(0, 7)
tot = collections.Counter(); bad = collections.defaultdict(list)
for i in range(6):
    for j in (1, 3, 5):
        for a in NS:
            for b in NS:
                if a + 1 < i or b + 1 < j or (i % 2 == 0 and i and a == 0) or (i >= 3 and i % 2 and a == 0) or (j >= 3 and b == 0): continue
                ok = 0
                for seed in range(60):
                    c = Core(max(i, j), rng=random.Random("L %d %d %d %d %d" % (i, a, j, b, seed)))
                    c.pile(c.small(c.w(i), a), c.P, "p"); do_u(c, "U1", j, b)
                    if c.feasible() == "ok": ok = 1; break
                tot[ok] += 1
                if not ok: bad[(a, b)].append((i, j))
print("shapes", sum(tot.values()), "labelled", tot[1], "not labelled", tot[0])
print("not labelled by (inner to p, inner to u):", {k: len(v) for k, v in sorted(bad.items())})
