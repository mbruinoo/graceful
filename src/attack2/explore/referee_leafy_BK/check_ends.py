"""Referee BK: rooted trees (tree, vertex orbit) that sit at label 0 (equivalently, by the
complement x -> m-x, at label m) in some buildable placement; n <= NMAX."""
import sys
from bk_lib import *
import networkx as nx
NMAX = int(sys.argv[1])
def rooted(nv, el, r):
    nb = [[] for _ in range(nv)]
    for a, b in el: nb[a].append(b); nb[b].append(a)
    def enc(v, p): return "(" + "".join(sorted(enc(w, v) for w in nb[v] if w != p)) + ")"
    return enc(r, -1)
B = {to_placement([(0, 1)])}
for n in range(3, NMAX + 1):
    B = {F for E in B for g, x, F, s in brute_insertions(E)}
    m = n - 1
    ends = {rooted(n, edges(E), 0) for E in B} | {rooted(n, edges(E), m) for E in B}
    allrooted = set()
    for T in nx.nonisomorphic_trees(n):
        el = list(T.edges())
        for v in range(n): allrooted.add(rooted(n, el, v))
    print("n=%d buildable placements %d, buildable tree classes %d of %d, rooted trees %d, at an end of some buildable placement %d"
          % (n, len(B), len({canon(n, edges(E)) for E in B}), sum(1 for _ in nx.nonisomorphic_trees(n)), len(allrooted), len(ends)))
