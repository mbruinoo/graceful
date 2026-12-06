# mycheck.py: a third, independent checker for A = 3 cores (written here from README Lemma 22.1's
# statement and the definition of a growth placement; shares no code with treecheck.py or
# coord_core.py).  Builds S(J,3,M) with the centre labelled 0:
#   stem i: centre - a1 - a2 - hub, hub has M leaves; a1 = m - u1 (top), a2 = b2 (bottom),
#   hub = m - h (top); core leaves: top v -> m - v, bottom v -> v; the M - 2 dealt leaves of the
#   stem with offset d are top leaves m - (h + d + J*t), t = 0..M-3.
# Checks: vertex labels are 0..m once; edge lengths 1..m once; the tree has the right shape;
# growth: sorting edges by decreasing length, each edge has exactly one end already placed.
import json, sys


def edges_of(C, M):
    J = C["J"]; m = J * (3 + M); E = []
    for (u1, b2, h), leaves, d in C["core"]:
        a1, a2, hub = m - u1, b2, m - h
        E += [(0, a1), (a1, a2), (a2, hub)]
        for top, v in leaves: E.append((hub, m - v if top else v))
        for t in range(M - 2): E.append((hub, m - (h + d + J * t)))
    return m, E


def check(C, M):
    J = C["J"]; m, E = edges_of(C, M)
    V = sorted({v for e in E for v in e})
    if V != list(range(m + 1)) or len(E) != m: return "labels"
    if sorted(abs(a - b) for a, b in E) != list(range(1, m + 1)): return "lengths"
    adj = {v: [] for v in V}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    if len(adj[0]) != J: return "centre"
    for a1 in adj[0]:                                  # shape: path of 3 then M leaves
        if len(adj[a1]) != 2: return "shape1"
        a2 = [x for x in adj[a1] if x != 0][0]
        if len(adj[a2]) != 2: return "shape2"
        hub = [x for x in adj[a2] if x != a1][0]
        if len(adj[hub]) != M + 1: return "shape3"
        if any(len(adj[x]) != 1 for x in adj[hub] if x != a2): return "shape4"
    placed = set()
    for a, b in sorted(E, key=lambda e: -abs(e[0] - e[1])):
        if placed and ((a in placed) == (b in placed)): return "growth"
        placed |= {a, b}
    return True


if __name__ == "__main__":
    Ms = range(2, int(sys.argv[2]) + 1) if len(sys.argv) > 2 else range(2, 9)
    for line in open(sys.argv[1]):
        C = json.loads(line)
        print(C["J"], all(check(C, M) is True for M in Ms))
