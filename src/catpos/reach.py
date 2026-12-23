"""reach.py N : trees with at most 3 edges per node that are no caterpillar: how many are two caterpillars X, C joined by an edge bc, with
 (J) Theorem J: b full in X, c full in C, near(C) <= far(X) <= far(C): then b is full in the whole tree;  (any) b in X and c in C share a depth: then the tree has an alpha-labelling.
Positions from tables/closure19.txt (every (word, node) not listed there is full)."""
import sys, networkx as nx
from collections import Counter
miss = {}
for l in open("tables/closure19.txt"):
    if l[0] == "#": continue
    t = l.split(); miss[(t[1], t[2], int(t[3]))] = set(map(int, t[7:]))
def pos(T, b):
    """T caterpillar: (far, near, set of places of b) or None if T is no caterpillar"""
    n = len(T); col = nx.bipartite.color(T); far = sum(col[x] == col[b] for x in T); near = n - far
    if n <= 2: return far, near, {0}
    I = [x for x in T if T.degree(x) > 1]; S = T.subgraph(I)
    if any(S.degree(x) > 2 for x in I): return None
    if len(I) == 1: path = I
    else: e = [x for x in I if S.degree(x) == 1]; path = nx.shortest_path(S, *e)
    lv = lambda x: [y for y in T[x] if T.degree(y) == 1]
    A = [y for y in lv(path[0]) if y != b] or lv(path[0]); a = A[0]; Z = [y for y in lv(path[-1]) if y not in (b, a)] or [y for y in lv(path[-1]) if y != a]; p = [a] + path + [Z[0]]; on = set(p); w = ""; leaf = {}
    for i, x in enumerate(p):
        l = [y for y in T[x] if y not in on]; w += str(len(l))
        for y in l: leaf[y] = i
    k = (w, "spine", p.index(b)) if b in on else (w, "leaf", leaf[b]); return far, near, set(range(far)) - miss.get(k, set())
N = int(sys.argv[1])
def cat(T): S = T.subgraph([x for x in T if T.degree(x) > 1]); return all(S.degree(x) <= 2 for x in S)
for n in range(7, N + 1):
    c = Counter()
    for T in nx.nonisomorphic_trees(n):
        if max(d for _, d in T.degree()) > 3: continue
        c["trees"] += 1
        if cat(T): c["cat"] += 1; continue
        two = j = an = False
        for u, v in list(T.edges()):
            U = T.copy(); U.remove_edge(u, v); A = U.subgraph(nx.node_connected_component(U, u)); B = U.subgraph(nx.node_connected_component(U, v))
            if not (cat(A) and cat(B)): continue
            two = True; x = pos(A, u); y = pos(B, v); fx = len(x[2]) == x[0]; fy = len(y[2]) == y[0]; an |= bool(x[2] & y[2])
            if fx and fy and (y[1] <= x[0] <= y[0] or x[1] <= y[0] <= x[0]): j = True; break
        c["two"] += two; c["J"] += j; c["any"] += an or j
    print("n=%d trees %d, caterpillars %d, others %d: two caterpillars joined %d, with an alpha-labelling by joining %d, by Theorem J (one node full) %d" % (n, c["trees"], c["cat"], c["trees"] - c["cat"], c["two"], c["any"], c["J"])); sys.stdout.flush()
