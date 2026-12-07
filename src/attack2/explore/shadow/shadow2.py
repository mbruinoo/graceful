# Shadows of richer hosts.  shadow.py showed the obvious in hindsight: pruning a caterpillar gives a caterpillar, so
# hosts must be richer than targets.  Here: host = (standard caterpillar placement or its mirror, m edges) with a
# Theorem F bundle at its 0-vertex: b two-edge legs and the least number a of leaves.  Shadow = prune removable leaves.
# usage: shadow2.py K MMAX HMAX   targets on 10..K vertices, bases with up to MMAX edges, hosts up to HMAX vertices
import sys, networkx as nx
from collections import defaultdict
sys.path.insert(0, '../moves'); sys.path.insert(0, '../overlap'); sys.path.insert(0, '../blind')
from core import leaves, defect, remove
from sametree import canon
import overlap as ov, tools, shadow as sh
K, MMAX, HMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
found = defaultdict(dict); seen = set(); nh = 0
for m in range(1, MMAX + 1):
    bases = [((0, 1),)] if m == 1 else list(sh.hosts(m + 1))
    bases += [tuple(sorted((m - b, m - a) for a, b in E)) for E in bases]
    for B in set(bases):
        for b in range(1, 2 * m + 2):
            a = max(0, -(-(2 * m + (1 if b % 2 else 2) - b) // 2)); H = m + a + 2 * b + 1
            if H > HMAX: continue
            G = tools.bundle12(frozenset(B), a, b)
            if G is None: continue
            nh += 1; st = [(tuple(sorted(G)), H)]
            while st:
                E, n = st.pop()
                if E in seen: continue
                seen.add(E)
                if n <= K: found[n].setdefault(canon(E, n), (B, a, b))
                if n > 10:
                    for v in leaves(E, n):
                        if defect(E, v) == 0: st.append((remove(E, v), n - 1))
    print(f"bases with {m} edges done: hosts so far {nh}, placements in shadows {len(seen)}", flush=True)
for k in range(10, K + 1):
    tot = unc = cu = 0; ex = []
    for T in nx.nonisomorphic_trees(k):
        L = ov.legs(T); fam = ov.caterpillar(T) or nx.diameter(T) <= 5 or ov.symmetrical(T) or (L is not None and (len(L) <= 4 or L == list(range(1, len(L) + 1)))) or ov.firecracker(T) or ov.banana(T)
        c = canon(tuple(T.edges()), k); tot += 1; unc += not fam
        if c in found[k] and not fam: cu += 1; ex.append((found[k][c], sorted(T.edges())))
    print(f"k={k}: trees {tot}; in a shadow {len(found[k])} ({100*len(found[k])/tot:.1f}%); of the {unc} trees in no known family, in a shadow: {cu}", flush=True)
    for e in ex[:2]: print("      e.g. host (base, leaves, legs)", e[0], "gives", e[1])
