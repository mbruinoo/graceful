"""Independent checker: tests the definition of a growth placement directly.
A placement of a tree on m edges is a labelling of its vertices by 0..m (each once) whose
edge lengths |a-b| are 1..m (each once) and which is a growth placement: rooted at the
vertex labelled 0, the lengths strictly decrease along every path away from the root
(README Theorem 7). We additionally check the tree shape and that the centre is at 0.

Banana tree B(M_1..M_J): centre c, mids x_i ~ c, hub h_i ~ x_i, M_i leaves on h_i.
A placement is given as a list of stems (mid, hub, [leaves]).
"""
from collections import defaultdict

def check_tree_edges(nv_labels, edges, root_label=0):
    """edges: list of (a,b) labels. Returns None if OK, else an error string."""
    m = len(edges)
    labs = sorted(nv_labels)
    if labs != list(range(m + 1)):
        return "labels not 0..m once"
    L = sorted(abs(a - b) for a, b in edges)
    if L != list(range(1, m + 1)):
        return "lengths not 1..m once"
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    # tree + growth via BFS from root: each edge length < parent edge length
    seen = {root_label: None}; stack = [(root_label, 10**18)]
    while stack:
        v, pl = stack.pop()
        for w in adj[v]:
            if w in seen and seen[v] == w:
                continue
            if w in seen:
                return "cycle"
            seen[w] = v
            l = abs(v - w)
            if not l < pl:
                return "growth fails at edge (%d,%d)" % (v, w)
            stack.append((w, l))
    if len(seen) != m + 1:
        return "not connected"
    return None

def check_banana(Ms, stems, centre=0):
    """Ms: hub sizes; stems: list of (mid, hub, leaves). Stems may be in any order;
    the multiset of leaf counts must equal Ms."""
    if sorted(len(s[2]) for s in stems) != sorted(Ms):
        return "hub sizes wrong"
    labels = [centre]; edges = []
    for mid, hub, leaves in stems:
        labels += [mid, hub] + list(leaves)
        edges.append((centre, mid)); edges.append((mid, hub))
        edges += [(hub, l) for l in leaves]
    if centre != 0:
        return "centre not at 0"
    return check_tree_edges(labels, edges, 0)

def check_banana_BM(J, B, M, stems):
    """Spherically symmetric (J,B,M): stems = list of (mid, [(hub,[leaves]),...])."""
    labels = [0]; edges = []
    if len(stems) != J: return "J wrong"
    for mid, hubs in stems:
        if len(hubs) != B: return "B wrong"
        labels.append(mid); edges.append((0, mid))
        for hub, leaves in hubs:
            if len(leaves) != M: return "M wrong"
            labels += [hub] + list(leaves); edges.append((mid, hub))
            edges += [(hub, l) for l in leaves]
    return check_tree_edges(labels, edges, 0)
