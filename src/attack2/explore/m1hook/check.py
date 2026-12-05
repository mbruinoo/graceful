# Independent checker for a centre-0 growth placement of the spider with J legs of length 3.
# Input: J and a labelling given as a dict vertex->label on the abstract tree, built here from a list of
# legs (mid, hub, leaf) of LABELS; we rebuild the abstract tree (centre c, legs (c, a_i, b_i, z_i)) and
# assign labels, then test the definition from scratch:
#   (T) abstract tree is the spider: one centre of degree J, J paths of 3 edges;
#   (P) labels are a bijection onto 0..m, m = 3J, centre gets 0;
#   (L) edge lengths |lab(u)-lab(v)| are a bijection onto 1..m;
#   (G) growth: order the edges by decreasing length; the first edge has both ends new, each later edge
#       has exactly one end already met (Horton edge search; this is the growth-placement definition);
#   (D) lengths strictly decrease along every path away from the centre.
def check(J, legs):
    m = 3*J
    if len(legs) != J: return "T: wrong number of legs"
    V = ["c"] + [(i, r) for i in range(J) for r in (1, 2, 3)]
    adj = {v: set() for v in V}; edges = []
    for i in range(J):
        path = ["c", (i, 1), (i, 2), (i, 3)]
        for u, v in zip(path, path[1:]): adj[u].add(v); adj[v].add(u); edges.append((u, v))
    if len(adj["c"]) != J or any(len(adj[(i, 3)]) != 1 or len(adj[(i, 1)]) != 2 or len(adj[(i, 2)]) != 2 for i in range(J)):
        return "T: shape"
    lab = {"c": 0}
    for i, leg in enumerate(legs):
        if len(leg) != 3: return "T: leg size"
        for r in (1, 2, 3): lab[(i, r)] = leg[r-1]
    if sorted(lab.values()) != list(range(m+1)): return "P: labels"
    ln = {e: abs(lab[e[0]] - lab[e[1]]) for e in edges}
    if sorted(ln.values()) != list(range(1, m+1)): return "L: lengths"
    order = sorted(edges, key=lambda e: -ln[e]); seen = set(order[0])
    for u, v in order[1:]:
        if (u in seen) + (v in seen) != 1: return "G: growth fails at length %d" % ln[(u, v)]
        seen |= {u, v}
    for i in range(J):
        a, b, z = ln[("c", (i, 1))], ln[((i, 1), (i, 2))], ln[((i, 2), (i, 3))]
        if not a > b > z: return "D: decrease"
    return "ok"
