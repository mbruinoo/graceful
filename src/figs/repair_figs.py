"""Picture for src/repair/WRITEUP.md and the glossary: figures/gloss_repair_parity.png. A leaf moves from q to p with p - q odd; the repair with the fewest changed numbers moves a node of even degree.
Found by trying all numberings with v on 0; checked from the definition. Usage (repo root): python3 src/figs/repair_figs.py"""
import sys, random, itertools; sys.path[:0] = ["src/figs"]
from gloss_lib import *
from jump0_figs import placements, deg_, ident
n = 8; P = list(placements(n)); random.seed(3)
def best(E, T):
    r = None
    for q in itertools.permutations(range(1, n)):
        f = (0,) + q
        if len({abs(f[a] - f[b]) for a, b in T}) == n - 1:
            m = sum(f[i] != i for i in range(n))
            if r is None or m < r[0]: r = (m, f)
    return r
while True:
    E = random.choice(P); lv = [x for x in range(1, n) if deg_(E, x) == 1 and (0, x) not in E]
    if not lv or max(deg_(E, x) for x in range(n)) > 3: continue
    x = random.choice(lv); old = next(e for e in E if x in e); q = sum(old) - x; c = [y for y in range(1, n) if y not in old and deg_(E, y) > 1 and (y - q) % 2]
    if not c: continue
    p = random.choice(c); new = (min(x, p), max(x, p)); T = [e for e in E if e != old] + [new]; r = best(E, T)
    if r and r[0] in (3, 4) and sum(deg_(T, y) % 2 == 0 and r[1][y] != y for y in range(n)) == 1: break
f = {y: r[1][y] for y in range(n)}; mv = [y for y in range(n) if f[y] != y]; ev = [y for y in mv if deg_(T, y) % 2 == 0]; assert ev and graceful(ident(E), E) and graceful(f, T)
assert sum(deg_(T, y) * f[y] for y in range(n)) % 2 == n * (n - 1) // 2 % 2 == sum(deg_(E, y) * y for y in range(n)) % 2
fg, ax = fig(2, 14, 4.8); name = {0: "v", q: "q", p: "p", x: "x"}
line(ax[0], ident(E), E, {0: ROOT, x: AMBER}, {old: AMBER}, "1. Leaf x should move from q to p", "q is on %d and p on %d: an odd difference." % (q, p), names=name)
line(ax[1], f, T, {0: ROOT, x: AMBER, **{y: GREEN for y in ev}}, {new: AMBER}, "2. A repair", "%d nodes have new numbers. One of them (green) has %d edges.\nWith leaves alone it cannot be done." % (len(mv), deg_(T, ev[0])), names=name)
save(fg, "repair_parity")
