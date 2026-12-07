# The "knight" question: is there a short macro for the unit step  T  ->  T + a leaf at a chosen vertex v ?
# Macro tried: (1) add a leaf wherever the removal rule allows (any placement of T, any removable-leaf insertion),
# (2) then single bracket jumps among tree placements of the larger size until the shape is T + leaf at v.
# For every tree T on N-1 vertices and every way S of adding a leaf: least number of jumps in step (2),
# from the best starting placement.  "inf" = not reachable by jumps at that size.
import sys, itertools
from collections import defaultdict, Counter, deque
from core import tree, leaves, defect, remove
from sametree import canon
import networkx as nx
N = int(sys.argv[1])
def placements(n):
    m = n - 1; out = {}
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if tree(E, n): out[pos] = E
    return out
for n in range(6, N + 1):
    big = placements(n); shape = {p: canon(E, n) for p, E in big.items()}; m = n - 1
    starts = defaultdict(set)                       # small shape -> big placements one leaf-insertion above it
    for p, E in big.items():
        for v in leaves(E, n):
            if defect(E, v) == 0: starts[canon(remove(E, v), n - 1)].add(p)
    def nbrs(p):
        for d in range(m):
            for q in range(n - d - 1):
                if q != p[d]:
                    r = p[:d] + (q,) + p[d + 1:]
                    if r in big: yield r
    hist = Counter(); worst = []
    small_reps = {}
    for p, E in big.items():
        for v in leaves(E, n):
            small_reps.setdefault(canon(remove(E, v), n - 1), set()).add(shape[p])   # targets S = T + leaf (any vertex)
    # (uses: every tree on n-1 vertices and every one-leaf extension appears, true for these n)
    for T, targets in small_reps.items():
        dist = {p: 0 for p in starts[T]}; dq = deque(dist)
        best = {}
        while dq:
            p = dq.popleft(); best.setdefault(shape[p], dist[p])
            for r in nbrs(p):
                if r not in dist: dist[r] = dist[p] + 1; dq.append(r)
        for S in targets:
            k = best.get(S, 'inf'); hist[k] += 1
            if k == 'inf' or k >= 3: worst.append((k, T, S))
    print(f"n={n}: unit steps (tree on {n-1} vertices, leaf extension) {sum(hist.values())}; jumps needed: {dict(sorted(hist.items(), key=lambda x: str(x[0])))}", flush=True)
