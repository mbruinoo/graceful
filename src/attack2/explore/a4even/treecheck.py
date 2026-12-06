# treecheck.py -- independent checks for A = 4 cores with q leaves on the hub's side (bottom).
# A core is a list of stems (u1, b2, u3, b4, [leaf coords at bottom], delta).
# hyp(J, core): the hypotheses T, B, S, K, P, O of Lemma 22.1 (README §22), written from the README text.
# tree(J, core, M): the labelled tree of Lemma 22.1 checked against the definition directly:
#   labels 0..m each once, edge lengths 1..m each once, the shape is S(J,4,M)
#   (label 0 has J neighbours, each starts a path of 4 edges ending at a hub with exactly M further
#   neighbours, all leaves), and lengths strictly decrease along every path leaving label 0.

def hyp(J, core):
    q = len(core[0][4])
    top = [x for st in core for x in (st[0], st[2])]
    bot = [x for st in core for x in (st[1], st[3])] + [f for st in core for f in st[4]]
    T, B = len(top), len(bot)
    if sorted(top) != list(range(T)): return "T"
    if sorted(bot) != list(range(1, B + 1)): return "B"
    small = [abs(st[3] - f) for st in core for f in st[4]]; s = len(small)
    if sorted(small) != list(range(1, s + 1)): return "S"
    co = []
    for u1, b2, u3, b4, lv, d in core: co += [u1, u1 + b2, b2 + u3, u3 + b4]
    K = len(co)
    if K != J * (4 + q) - s or sorted(co) != list(range(K)): return "K"
    if sorted(st[5] for st in core) != list(range(s + 1, s + J + 1)): return "P(delta)"
    if sorted(st[3] + st[5] for st in core) != list(range(B + 1, B + J + 1)): return "P(slot)"
    for u1, b2, u3, b4, lv, d in core:
        if not (u3 > u1 and b4 > b2): return "O"
    return "ok"

def labelled_tree(J, core, M):
    q = len(core[0][4]); m = J * (4 + M)
    adj = {}
    def edge(a, b): adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    for u1, b2, u3, b4, lv, d in core:
        path = [0, m - u1, b2, m - u3, b4]
        for a, b in zip(path, path[1:]): edge(a, b)
        for f in lv: edge(b4, f)
        for t in range(M - q): edge(b4, b4 + d + J * t)
    return m, adj

def tree(J, core, M):
    m, adj = labelled_tree(J, core, M)
    if sorted(adj) != list(range(m + 1)): return "labels"
    E = [(a, b) for a in adj for b in adj[a] if a < b]
    if len(E) != m: return "edges"
    if sorted(b - a for a, b in E) != list(range(1, m + 1)): return "lengths"
    # walk from 0: shape and decrease
    if len(adj[0]) != J: return "shape0"
    seen = {0}
    for w1 in adj[0]:
        prev, cur, last = 0, w1, w1
        seen.add(cur)
        for step in range(3):
            nb = [x for x in adj[cur] if x != prev]
            if len(nb) != 1: return "shape-path"
            nxt = nb[0]
            if not abs(nxt - cur) < last: return "decrease"
            last = abs(nxt - cur); prev, cur = cur, nxt; seen.add(cur)
        leaves = [x for x in adj[cur] if x != prev]
        if len(leaves) != M: return "shape-hub"
        for f in leaves:
            seen.add(f)
            if len(adj[f]) != 1: return "shape-leaf"
            if not abs(f - cur) < last: return "decrease-leaf"
    if len(seen) != m + 1: return "connected"
    return "ok"
