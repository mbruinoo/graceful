# Lobster sub-families and "no pendant P2" families vs buildability (g<n>_shapes.txt), n = N0..N1.
import sys, networkx as nx
from collections import defaultdict
from scan2 import canon, is_cat
def f(G):
    L = {v for v in G if G.degree(v) == 1}; I = [v for v in G if v not in L]; core = G.subgraph(I)
    lf = {v: sum(1 for w in G[v] if w in L) for v in I}
    lob = is_cat(core) if I else True
    nop2 = all(not (G.degree(v) == 2 and lf[v] >= 1) for v in I)        # no pendant path of length 2
    coreleaf2 = all(lf[v] >= 2 for v in I if core.degree(v) <= 1)
    d = {}
    d['lobster'] = lob
    d['lobster, no pendant P2'] = lob and nop2
    d['no pendant P2'] = nop2
    d['lobster, every core-leaf >=2 leaves'] = lob and coreleaf2
    d['no deg-2 vertex adjacent to a leaf, and every internal has leaf'] = nop2 and all(lf[v] >= 1 for v in I)
    d['diam<=6'] = nx.diameter(G) <= 6
    d['diam<=6, no pendant P2'] = nx.diameter(G) <= 6 and nop2
    return d
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    good = set(l.split()[0] for l in open(f'g{n}_shapes.txt'))
    tot = defaultdict(int); bad = defaultdict(int); ex = {}
    for G in nx.nonisomorphic_trees(n):
        ok = canon(G) in good
        for k, v in f(G).items():
            if v:
                tot[k] += 1
                if not ok: bad[k] += 1; ex.setdefault(k, sorted(G.edges()))
    print(f'n={n}')
    for k in tot: print(f'   {k:62s} trees {tot[k]:6d} unbuildable {bad[k]:4d}' + (f'  e.g. {ex[k]}' if bad[k] else ''))
    sys.stdout.flush()
