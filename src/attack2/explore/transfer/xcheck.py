"""Cross-check ./peel against a brute-force removal search (lit7/code/hh.py) on random graceful
labellings with m <= 9 edges (found by random search)."""
import sys, random
sys.path.insert(0, '../lit7/code')
from hh import buildable
from tlib import peel_batch, graceful
rng = random.Random(5)
items = []
while len(items) < 400:
    m = rng.randint(3, 9)
    # random graceful labelling: random tree via random edge lengths assignment
    lab = list(range(m + 1)); E = []; used = {0}
    ok = True
    # build by attaching for lengths m..1 greedily random
    verts = set(); E = []
    for L in range(m, 0, -1):
        opts = [(a, a + L) for a in range(0, m + 1 - L)]
        rng.shuffle(opts)
        for a, b in opts:
            if not E and True:
                E.append((a, b)); verts |= {a, b}; break
            if (a in verts) != (b in verts):
                E.append((a, b)); verts |= {a, b}; break
        else:
            ok = False; break
    if ok and len(verts) == m + 1:
        items.append((m, E))
res = peel_batch(items, restarts=5, budget=100000)
agree = 0; nb = 0
for (m, E), r in zip(items, res):
    b = buildable(m, E)
    nb += (not b)
    agree += (b == r.startswith('B'))
print('placements', len(items), 'nonbuildable', nb, 'agree', agree)
