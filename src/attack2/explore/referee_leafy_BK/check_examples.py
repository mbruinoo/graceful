"""Referee BK: recompute the worked examples in leafy/REPORT.md by hand-rules + brute force."""
from bk_lib import *

from functools import lru_cache
@lru_cache(maxsize=None)
def buildable(E):
    """exists some order of removable-leaf deletions down to one bracket (no diamond lemma used)"""
    if len(E) - 1 == 1:
        return True
    return any(buildable(to_placement(delete_vertex(E, v))) for v in removable_leaves(E))
class _B:
    def __getitem__(self, n): return self
    def __contains__(self, E): return buildable(E)
B = _B()

print("== IC worked example: edges 1-2, 1-3, 0-3")
E = to_placement([(1, 2), (1, 3), (0, 3)])
for g, x, F, s in brute_insertions(E):
    print("gap", g, "length", s, "receiver old", x, "->", edges(F))
print("catalogue prediction:", catalogue(E), "alpha:", is_alpha(E))

print("== receivers table")
rows = [("RL", [(0, 1), (0, 2), (0, 3)], 2),
        ("NL", [(0, 1), (2, 4), (0, 3), (0, 4)], 3),
        ("NB", [(3, 4), (0, 2), (1, 4), (0, 4), (0, 5)], 4),
        ("I", [(1, 2), (3, 5), (1, 4), (0, 4), (0, 5)], 1)]
for name, el, v in rows:
    E = to_placement(el)
    n = len(E)
    m = n - 1
    nb = adj(E)
    R = removable_leaves(E)
    recv = sorted({x for g, x, F, s in brute_insertions(E)})
    print(name, el, "graceful", is_graceful_tree(el, n), "buildable", E in B[n],
          "removable", R, "receivers", recv, "v", v, "deg", len(nb[v]),
          "nbrs", nb[v], "adj to removable leaf", any(w in R for w in nb[v]),
          "adj to 0/m", any(w in (0, m) for w in nb[v]), "v receives", v in recv)

print("== graft example")
seed = [(4, 5), (1, 3), (2, 5), (2, 6), (2, 7), (1, 7), (0, 7), (0, 8)]
E = to_placement(seed)
n = len(E)
nb = adj(E)
R = removable_leaves(E)
W = sorted({nb[l][0] for l in R})
print("seed graceful", is_graceful_tree(seed, n), "buildable", E in B[n], "removable", R, "W", W,
      "caterpillar", is_caterpillar(n, seed))

def show(tag, E):
    n = len(E); nb = adj(E); R = removable_leaves(E)
    print(tag, edges(E), "removable", R, "W", sorted({nb[l][0] for l in R}),
          "buildable", E in B[n], "caterpillar", is_caterpillar(n, edges(E)))

# twin at 2 (gap 6): removable leaf of 2 is 6? 6's neighbour is 2 (bracket 2-6)
F = insert(E, 6, 2); print("twin at 2 gap 6 ->", F[1]); E = F[0]; show(" ", E)
F = insert(E, 3, 1); print("twin at 1 gap 3 ->", F[1]); E = F[0]; show(" ", E)
m = len(E) - 1; E = insert(E, m + 1, 0)[0]; show("top", E)
m = len(E) - 1; E = insert(E, 0, m)[0]; show("bottom", E)
m = len(E) - 1; E = insert(E, m + 1, 0)[0]; show("top", E)
