# Ladder lemma check: after a block a^x (or b^y) at a usable gap g of length r, the gaps
# g, g+1, ..., g+x are usable with lengths r, r+1, ..., r+x and left receiver the fed vertex,
# right receiver g+r+2i-1 (mirror for b^y: gaps g+y-i, length r+i, right receiver the fed vertex,
# left receiver g+y-r-2i).  Random buildable placements, random gaps and blocks, n <= 40.
import random
from lib3 import norm, catalogue, insert
random.seed(7); checks = 0
for trial in range(3000):
    E = norm([(0, 1)])
    for _ in range(random.randint(1, 25)):
        g, t, r = random.choice(catalogue(E)); E = insert(E, g, t)
    m = len(E)
    gaps = [(g, r) for g, t, r in catalogue(E) if 1 <= g <= m]
    if not gaps: continue
    g, r = random.choice(gaps); side = random.choice('ab'); x = random.randint(1, 8)
    t = g - r if side == 'a' else g + r - 1
    if not (0 <= t <= m): continue
    F = E; gg = g; v = t
    for _ in range(x):
        F = insert(F, gg, v)
        if v >= gg: v += 1
        if side == 'b': gg += 1
    cat = {(G, R): set() for G, T, R in catalogue(F)}
    for G, T, R in catalogue(F): cat[(G, R)].add(T)
    for i in range(x + 1):
        if side == 'a': G, R, L_, Rr = g + i, r + i, v, g + r + 2 * i - 1
        else: G, R, L_, Rr = g + x - i, r + i, g + x - r - 2 * i, v
        assert (G, R) in cat, ('rung not usable', E, g, r, side, x, i)
        for rec in (L_, Rr):
            if 0 <= rec <= len(F) - 1: assert rec in cat[(G, R)], ('receiver', rec)
        checks += 1
print(f'ladder lemma: {checks} rungs checked on random buildable placements, 0 failures')
