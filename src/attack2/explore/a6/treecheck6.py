# treecheck6.py -- independent check of a stored A = 6 core against the tree definition.
# Builds S(J,6,M) explicitly as a rooted tree with labels (Lemma 22.1 lift), then checks:
# labels exactly 0..m, edge lengths exactly 1..m, shape S(J,6,M) (centre degree J, stems of 6 vertices,
# M leaves at each hub, nothing else), centre has label 0, lengths strictly decrease away from the centre.
import json, sys

def lift(C, M):
    J, A, q = C["J"], C["A"], C["q"]; assert A == 6
    m = J * (A + M); R = M - q
    lab = lambda side_top, x: m - x if side_top else x
    parent = {0: None}; plen = {}; kids = {0: []}; depth = {0: 0}
    nodes = [0]
    def add(p, v):
        nid = len(nodes); nodes.append(v); parent[nid] = p; kids[nid] = []; kids[p].append(nid)
        depth[nid] = depth[p] + 1; plen[nid] = abs(nodes[p] - v); return nid
    for path, leaves, d in C["core"]:
        cur = 0
        for k, x in enumerate(path, 1):
            cur = add(cur, lab(k % 2 == 1, x))
        h = path[-1]
        for same, x in leaves:
            add(cur, lab(not same, x))           # hub is at the bottom (A even): same side = bottom
        for t in range(R):
            add(cur, h + d + J * t)
    return m, nodes, parent, kids, depth, plen

def check(C, M):
    J = C["J"]
    m, nodes, parent, kids, depth, plen = lift(C, M)
    if nodes[0] != 0: return "centre"
    if sorted(nodes) != list(range(m + 1)): return "labels"
    if sorted(plen.values()) != list(range(1, m + 1)): return "lengths"
    if len(kids[0]) != J: return "centre degree"
    for v in range(1, len(nodes)):
        d = depth[v]; want = 1 if d < 6 else (M if d == 6 else 0)
        if len(kids[v]) != want: return f"shape at depth {d}"
        p = parent[v]
        if p != 0 and not plen[v] < plen[p]: return "not decreasing"
    if len(nodes) != J * (6 + M) + 1: return "size"
    return None

if __name__ == "__main__":
    f = sys.argv[1]; Ms = range(int(sys.argv[2]), int(sys.argv[3]) + 1)
    n = bad = 0
    for line in open(f):
        C = json.loads(line)
        for M in Ms:
            if M < C["q"]: continue
            n += 1; e = check(C, M)
            if e: bad += 1; print("FAIL", C["J"], C["q"], M, e)
    print(f, "checked", n, "failures", bad)
