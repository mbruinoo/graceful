"""The same case with the way nodes made of odd degree (one leaf at each, so that section 5's case 1 does not
apply): page's numbers P+l+t, l (row P3) for the far pile, y tiny or free for the near one, and the three
leaves on any numbers (half, free, or small)."""
import random, collections
from core import *
for i, how in [(i, h) for i in (0, 2) for h in ("half or a generic free number, as the page says", "also a small number")]:
    tot = collections.Counter()
    for seed in range(3000):
        rng = random.Random("B %d %d %s" % (i, seed, how))
        c = Core(max(i, 1), rng=rng); P = c.P; t, l = c.t(), c.l()
        x1 = c.node(c.w(i), P + l + t); x2 = c.node(x1, l); c.pile(x2, P, "p")
        y = c.node(c.w(1), rng.choice([c.t() + 40, c.free()])); c.pile(y, 1, "u")
        for g in (x1, x2, y):
            half = (g % P) * (P + 1) // 2 % P
            c.node(g, rng.choice([half, c.free()] + ([rng.randrange(2, c.T)] if how[0] == "a" else [])))
        r = c.feasible()
        if not r.startswith(("clash", "range", "len")):
            tot[r == "ok"] += 1
    print("far pile on P from s = w%d by row P3, near on 1, leaves on %s: labelled %d of %d" % (i, how, tot[1], tot[1] + tot[0]))
