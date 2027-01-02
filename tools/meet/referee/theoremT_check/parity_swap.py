"""Section 5, point 3: the trees where the working orientation is p = near (top, 1 inner, row P2),
u = the far pile, and the exchange of names lands in a row that cannot be labelled.
Which numbers of the far pile's node (u) still work?  1 = as on the page; P+1 = a possible mend."""
import random, sys
from core import *
for i, a in [(0, 1), (0, 2), (2, 1), (2, 2)]:
    m = max(i, 1)
    for U in ("1", "P+1"):
        good = 0
        for seed in range(150):
            c = Core(m, rng=random.Random("%d %d %s %d" % (i, a, U, seed)))
            do_p(c, "P2", 1, 1)
            c.U = 1 if U == "1" else c.P + 1
            last = c.small(c.w(i), a); c.pile(last, c.U, "u")
            good += c.feasible() == "ok"
        print("far pile: s = w%d, %d inner; near pile: w1, 1 inner; U = %s: labelled %d of 150" % (i, a, U, good))
