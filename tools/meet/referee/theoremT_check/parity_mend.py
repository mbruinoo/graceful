"""The far pile on P (even), the near pile on 1: search for ANY numbering of the three inner nodes."""
import random, sys
from core import *
for i, a in [(0, 1), (0, 2), (2, 2)]:
    m = max(i, 1); rng = random.Random(100 * i + a); found = []; tried = 0
    while tried < 3000 and len(found) < 4:
        c = Core(m, P=10008, r=4, rng=rng)
        def pick():
            k = rng.choice(["P+", "low", "P-", "free", "tiny", "top"])
            v = rng.randrange(1, c.T)
            return {"P+": c.P + v, "low": v, "P-": c.P - v, "free": c.free(), "tiny": rng.randrange(2, 30), "top": c.M - v}[k], k
        xs = [pick() for _ in range(a)]; y = pick()
        par = c.w(i)
        for x, _ in xs: par = c.node(par, x)
        if a == 1: c.node(par, pick()[0], "branch e")
        c.pile(par, c.P, "p")
        c.pile(c.node(c.w(1), y[0]), 1, "u")
        res = c.feasible()
        if res == "clash-num" or res == "clash-len" or res.startswith("range") or res == "len-range": continue
        tried += 1
        if res == "ok": found.append(([x for x in xs], y, c.count))
    print("far pile on P: s = w%d, %d inner. cores tried %d, labelled" % (i, a, tried), len(found), found[:3])

# The mend in the shape of the tables: far pile on P (even or odd) reached "small", near pile on 1 supplies (row U1).
for i, a in [(0, 1), (0, 2), (2, 1), (2, 2)]:
    for P in (200003, 200002):
        good = 0
        for seed in range(150):
            c = Core(max(i, 1), P=P, rng=random.Random("%d %d %d %d" % (i, a, P, seed)))
            if a == 1:
                x = c.node(c.w(i), c.rng.choice([c.t(), c.free(), c.l()])); c.node(x, c.rng.choice([c.l(), c.t(), c.free()]), "e"); c.pile(x, P, "p")
            else:
                c.pile(c.small(c.w(i), a), P, "p")
            do_u(c, "U1", 1, 1)
            good += c.feasible() == "ok"
        print("mend: far w%d %d inner on P=%d, near on 1 by row U1: labelled %d of 150" % (i, a, P, good))
