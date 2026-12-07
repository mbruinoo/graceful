# Twin then sprout: for every buildable placement and every removable leaf l (parent p), insert the twin s of l
# (Twin lemma: gap next to l on p's side); then ask whether s or l can receive a leaf.
import sys
from lib import *
N = int(sys.argv[1])
level = {norm([(0, 1)])}
for n in range(2, N + 1):
    tot = ok = 0; ex = None
    for E in level:
        m = len(E); nb = adj(E)
        for l in removable(E):
            p = nb[l][0]
            g = l + 1 if p > l else l          # gap next to l on p's side
            assert (g, p, abs(p - l)) in catalogue(E), (E, l)
            F = insert(E, g, p)
            s = g; l2 = l if l < g else l + 1
            recv = {t for _, t, _ in catalogue(F)}
            tot += 1
            if s in recv or l2 in recv: ok += 1
            elif ex is None: ex = (E, l, F)
    print(f'n={n}: (placement, removable leaf) pairs {tot}, twin then sprout possible {ok}')
    if ex: print(f'   first failure: placement {list(ex[0])} leaf {ex[1]} -> after twin {list(ex[2])}')
    sys.stdout.flush()
    if n < N: level = {insert(E, g, t) for E in level for g, t, r in catalogue(E)}
