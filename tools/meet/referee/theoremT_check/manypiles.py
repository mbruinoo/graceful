"""Section 4, "Further piles": k-1 piles next to the node before q (v is that node, k piles round it).
p on P, u on 1, every further pile on a number d near 0; single steps by u only, as section 3 says.
Is there any filling of the leaves?  Random d, two readings of 'near 0'."""
import random
from core import *
for k in (3, 4, 5, 6, 7, 8):
    for reading in ("d above T, each more than double the last", "d below T, each more than double the last", "any d below 40T"):
        good = tried = 0
        for seed in range(200):
            rng = random.Random("%d %s %d" % (k, reading, seed))
            c = Core(1, P=400009, r=4, rng=rng); T = c.T
            g = c.w(1)
            c.pile(g, c.P, "p"); c.pile(g, 1, "u")
            ds, d = [], rng.randrange(T + 10, 2 * T) if reading.startswith("d above") else rng.randrange(3, 40)
            for _ in range(k - 3):
                if reading.startswith("any"):
                    d = rng.randrange(2, 40 * T)
                ds.append(d); d = int(d * rng.uniform(2.05, 3))
            if reading.startswith("d below") and ds and ds[-1] >= T:
                continue
            for x in ds: c.pile(g, x, "further")
            r = c.feasible()
            if r.startswith("clash"): continue
            tried += 1; good += r == "ok"
        print("k=%d  %-46s labelled %d of %d" % (k, reading, good, tried))

# A mend to try for the cost of section 6: further piles on P+d ("same count, no cost for p"), d below T.
print("further piles on P+d:")
for k in (4, 5, 6, 8):
    for reading in ("d about T/2, alternately above and below", "d small, each more than double the last"):
        good = tried = 0
        for seed in range(200):
            rng = random.Random("m %d %s %d" % (k, reading, seed))
            c = Core(1, P=400009, r=4, rng=rng); T = c.T; g = c.w(1)
            c.pile(g, c.P, "p"); c.pile(g, 1, "u"); d = rng.randrange(3, 40)
            for i in range(k - 3):
                if reading.startswith("d about"):
                    x = (T + 1) // 2 + (-1) ** i * (3 * i + 2)
                else:
                    x = d; d = int(d * rng.uniform(2.05, 3))
                c.pile(g, c.P + x, "further")
            r = c.feasible()
            if r.startswith("clash"): continue
            tried += 1; good += r == "ok"
        print("k=%d  %-46s labelled %d of %d" % (k, reading, good, tried))
