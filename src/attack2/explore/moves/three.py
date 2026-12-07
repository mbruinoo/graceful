# What are the same-tree moves that shift h = 1, 2, 3 brackets?  For every pair of placements of one tree that differ
# in exactly h bracket positions, find the relabelling sigma (label -> label) carrying one to the other that moves the
# fewest labels, and record its cycle type and the degrees of the moved vertices.
import sys, itertools, networkx as nx
from collections import defaultdict, Counter
from core import tree
from sametree import canon
def cyc(sig):
    seen = set(); out = []
    for x in sig:
        if x in seen or sig[x] == x: continue
        c = 0; y = x
        while y not in seen: seen.add(y); y = sig[y]; c += 1
        out.append(c)
    return tuple(sorted(out))
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; byshape = defaultdict(list)
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if tree(E, n): byshape[canon(E, n)].append((pos, E))
    tab = {h: Counter() for h in (1, 2, 3)}; ex = {}
    for P in byshape.values():
        G = [nx.Graph(E) for _, E in P]
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                h = sum(a != b for a, b in zip(P[i][0], P[j][0]))
                if h > 3: continue
                best = None
                for iso in nx.isomorphism.GraphMatcher(G[i], G[j]).isomorphisms_iter():
                    k = sum(1 for x in iso if iso[x] != x)
                    if best is None or k < best[0]: best = (k, iso)
                sig = best[1]; moved = [x for x in sig if sig[x] != x]
                mirror = all(sig[x] == m - x for x in sig)
                key = ('mirror' if mirror else cyc(sig), tuple(sorted(G[i].degree(x) for x in moved)) if not mirror else ())
                tab[h][key] += 1; ex.setdefault((h, key), (P[i][1], P[j][1]))
    for h in (1, 2, 3):
        print(f"n={n} h={h}: pairs {sum(tab[h].values())}")
        for key, c in tab[h].most_common(8):
            a, b = ex[(h, key)]; da = [e for e in a if e not in b]; db = [e for e in b if e not in a]
            print(f"    {c:6d}  cycles {key[0]} degrees {key[1]}   e.g. {da} -> {db}")
    sys.stdout.flush()
