# Stored tree inside a starfish, then prune.  Base = EVERY tree placement with m <= MMAX edges (any shape, any labels).
# Host = base + Theorem F bundle at its 0-vertex (b two-edge legs, least number of leaves).  Prune removable leaves.
# Reported: shapes reached on 10..K vertices; how many lie outside the known families; and how many pruned results
# are "base + arms" with FEWER arms than Theorem F needs (so not obtainable by stacking directly).
# usage: shadow3.py K MMAX HMAX
import sys, itertools, networkx as nx
from collections import defaultdict, Counter
sys.path.insert(0, '../moves'); sys.path.insert(0, '../overlap'); sys.path.insert(0, '../blind')
from core import tree, leaves, defect, remove
from sametree import canon
import overlap as ov, tools
K, MMAX, HMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
found = defaultdict(dict); seen = set(); nh = 0; removed_where = Counter()
for m in range(2, MMAX + 1):
    n0 = m + 1
    for pos in itertools.product(*[range(n0 - d) for d in range(1, m + 1)]):
        B = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if not tree(B, n0): continue
        for b in range(1, 2 * m + 2):
            a = max(0, -(-(2 * m + (1 if b % 2 else 2) - b) // 2)); H = m + a + 2 * b + 1
            if H > HMAX: continue
            G = tools.bundle12(frozenset(B), a, b)
            if G is None: continue
            nh += 1; E0 = tuple(sorted(G)); st = [(E0, H, 0)]     # third entry: number of BASE vertices pruned so far
            while st:
                E, n, pb = st.pop()
                if (E, pb > 0) in seen: continue
                seen.add((E, pb > 0))
                if n <= K: found[n].setdefault(canon(E, n), (B, a, b, pb))
                if n > 10:
                    for v in leaves(E, n):
                        if defect(E, v) == 0:
                            base_leaf = v <= m - pb and v != 0 and not any(0 in e and v in e and False for e in E)
                            st.append((remove(E, v), n - 1, pb + (1 if v <= m - pb else 0)))
    print(f"bases with {m} edges done: hosts {nh}, placements in shadows {len(seen)}", flush=True)
for k in range(10, K + 1):
    tot = unc = cu = 0; ex = []; viab = 0
    for T in nx.nonisomorphic_trees(k):
        L = ov.legs(T); fam = ov.caterpillar(T) or nx.diameter(T) <= 5 or ov.symmetrical(T) or (L is not None and (len(L) <= 4 or L == list(range(1, len(L) + 1)))) or ov.firecracker(T) or ov.banana(T)
        c = canon(tuple(T.edges()), k); tot += 1; unc += not fam
        if c in found[k]:
            viab += found[k][c][3] > 0
            if not fam: cu += 1; ex.append((found[k][c], sorted(T.edges())))
    print(f"k={k}: trees {tot}; in a shadow {len(found[k])} ({100*len(found[k])/tot:.1f}%); first reached after pruning into the base {viab}; of the {unc} trees in no known family, in a shadow: {cu}", flush=True)
    for e in ex[:3]: print("      e.g. base", e[0][0], "leaves", e[0][1], "legs", e[0][2], "->", e[1])
