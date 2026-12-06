# treecheck.py -- independent check of an A = 3 core against the tree definition.
# Written from README Lemma 22.1 (statement only) and the growth-placement definition; shares no
# code with bmodel.py or stems3/coord_core.py.
#
# realise(core, M): labels of S(J,3,M).  Top coordinate u -> label m-u, bottom b -> label b, centre 0.
# check(core, M): (1) shape S(J,3,M) with centre labelled 0, (2) labels 0..m once, (3) lengths 1..m
# once, (4) growth order: edges taken longest first, each has exactly one end already used.

def realise(C, M):
    J = C["J"]; q = C["q"]; m = J * (3 + M)
    stems = []
    for (u1, b2, uh), leaves, d in C["core"]:
        hub = m - uh
        path = [m - u1, b2, hub]
        lv = [(m - v) if top else v for top, v in leaves]
        lv += [m - (uh + d + J * t) for t in range(M - q)]   # hub on top: dealt leaves on top
        stems.append((path, lv))
    return m, stems


def check(C, M):
    m, stems = realise(C, M)
    J = C["J"]
    edges = []
    verts = [0]
    for path, lv in stems:
        if len(lv) != M: return "hub degree"
        prev = 0
        for v in path:
            edges.append((prev, v)); verts.append(v); prev = v
        for v in lv:
            edges.append((path[-1], v)); verts.append(v)
    if len(stems) != J: return "stem count"
    if sorted(verts) != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return "lengths"
    # shape: the edges listed are a tree of the right shape by construction once labels are distinct;
    # check the degree sequence independently from the edge list anyway
    deg = {}
    for a, b in edges:
        deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    if deg[0] != J: return "centre degree"
    for path, lv in stems:
        if deg[path[0]] != 2 or deg[path[1]] != 2 or deg[path[2]] != M + 1: return "path degree"
        if any(deg[v] != 1 for v in lv): return "leaf degree"
    # growth order
    es = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    used = set(es[0])
    for a, b in es[1:]:
        if (a in used) == (b in used): return "growth"
        used.add(a); used.add(b)
    return True


if __name__ == "__main__":
    import json, sys
    for f in sys.argv[1:]:
        for line in open(f):
            C = json.loads(line)
            res = [check(C, M) for M in range(C["q"], C["q"] + 6)]
            print(C["J"], all(r is True for r in res), res[:2])
