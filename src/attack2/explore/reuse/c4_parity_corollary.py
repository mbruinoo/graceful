# C4 corollary. Parity rule (checked on every graceful labelling, m <= 12, in enum_checks.py):
#   the labels on the vertices of even degree have an even sum.
# Corollary: if a tree has exactly one vertex v of even degree, v carries only even labels.
# Count such trees, and confirm on every graceful labelling with m <= M that v never sits on an odd label,
# and that v does sit on every even label for which some labelling exists (just report which labels occur).
# usage: python3 c4_parity_corollary.py M
import sys
from collections import defaultdict
from common import all_graceful, adjacency, ahu
M = int(sys.argv[1])
for m in range(1, M + 1):
    n = m + 1
    occ = defaultdict(set); odd_hits = 0
    for E in all_graceful(m):
        adj = adjacency(E, n)
        X = [v for v in range(n) if len(adj[v]) % 2 == 0]
        if len(X) != 1: continue
        v = X[0]
        key = min(ahu(adj, r) for r in range(n))
        occ[key].add(v)
        odd_hits += v % 2
    if occ:
        ex = max(occ, key=lambda k: (len(occ[k]), k))
        print(f'm={m}: trees with exactly one even-degree vertex: {len(occ)}; labellings putting it on an odd label: {odd_hits};'
              f' most labels taken: tree {ex} (as unrooted canonical form), labels {sorted(occ[ex])}')
