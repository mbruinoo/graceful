# Star-skeleton trees (centre c with >= 3 non-leaf neighbours, all of whose other neighbours are leaves):
# over all buildable placements, the largest number of skeleton vertices (arms, centre) with a removable leaf.
import sys
from lib3 import norm, adj, catalogue, insert, removable, canon
N = int(sys.argv[1])
layer = {norm([(0, 1)])}
for n in range(3, N + 1):
    nxt = set()
    for E in layer:
        for g, t, r in catalogue(E): nxt.add(insert(E, g, t))
    layer = nxt
    best = {}
    for E in layer:
        nb = adj(E); core = [v for v in range(n) if len(nb[v]) > 1]
        sd = {v: sum(1 for w in nb[v] if len(nb[w]) > 1) for v in core}
        cs = [v for v in core if sd[v] >= 3]
        if len(cs) != 1 or any(sd[v] > 1 for v in core if v != cs[0]): continue
        if not all(any(len(nb[w]) == 1 for w in nb[v]) for v in core): continue
        c = cs[0]; W = {nb[v][0] for v in removable(E)}
        arms = [v for v in core if v != c]
        key = canon(list(E)); val = (sum(1 for a in arms if a in W), c in W, c in (0, n - 1))
        best.setdefault(key, set()).add(val)
    from collections import Counter
    cnt = Counter(); 
    for k, vals in best.items():
        cnt[max(v[0] for v in vals)] += 1
    print(f'n={n}: star-skeleton leafy trees {len(best)}; max twinnable arms -> #trees {dict(sorted(cnt.items()))}')
