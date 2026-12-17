# brute_e.py MOVES < trees : labelled-tree model straight from the definitions, for moves including E (subdivision).
# A state is a set of edges on labels 0..m with lengths exactly 1..m (a graceful labelled tree).  It is kept iff the
# tree is a topological minor of T (obtained from T by deleting leaves and suppressing degree-2 vertices); the minor
# test uses networkx isomorphism against all minors of T of the same size.
# H: Hrnciar-Haviar transfer (labels fixed). Without E the kept states are subtrees of T.
# Moves: L (one label, leaf on any old vertex), D (two labels, two leaves on old vertices), E (one label X at gap g;
# choose an old edge u-v (shifted), replace it by u-X, X-v).  Seed: the single edge 0-1.
import sys, networkx as nx
from itertools import combinations_with_replacement
def minors(T, SUPP=True):
    out = {}; todo = [T]; seen = []
    def add(G):
        for H in out.get(G.number_of_nodes(), []):
            if nx.is_isomorphic(G, H): return False
        out.setdefault(G.number_of_nodes(), []).append(G); return True
    add(T)
    while todo:
        G = todo.pop()
        for v in list(G.nodes()):
            d = G.degree(v)
            if d == 1 and G.number_of_nodes() > 1:
                H = G.copy(); H.remove_node(v)
                if add(H): todo.append(H)
            if d == 2 and SUPP:
                a, b = list(G.neighbors(v)); H = G.copy(); H.remove_node(v); H.add_edge(a, b)
                if add(H): todo.append(H)
    return out
def run(E, MOVES):
    T = nx.Graph(E); n = T.number_of_nodes(); MN = minors(T, 'E' in MOVES)
    def ok(edges, m):
        G = nx.Graph(list(edges)); return any(nx.is_isomorphic(G, H) for H in MN.get(m + 1, []))
    def graceful(edges, m):
        return sorted(b - a for a, b in edges) == list(range(1, m + 1))
    start = frozenset({(0, 1)}); seen = {start}; stack = [start]; finals = 0
    while stack:
        st = stack.pop(); m = len(st)
        if m == n - 1: finals += 1
        cand = []
        for c in MOVES.replace("H", ""):
            k = 2 if c == 'D' else 1
            if m + k > n - 1: continue
            for gs in combinations_with_replacement(range(m + 2), k):
                sh = lambda z: z + sum(1 for g in gs if g <= z)
                X = [gs[i] + i for i in range(k)]
                old = [(sh(a), sh(b)) for a, b in st]
                verts = set(range(m + k + 1)) - set(X)
                if c in 'LD':
                    def rec(i, acc):
                        if i == k: cand.append(frozenset(old + acc)); return
                        for u in verts: rec(i + 1, acc + [(min(u, X[i]), max(u, X[i]))])
                    rec(0, [])
                else:
                    x = X[0]
                    for j, (a, b) in enumerate(old):
                        cand.append(frozenset(old[:j] + old[j + 1:] + [(min(a, x), max(a, x)), (min(b, x), max(b, x))]))
        if 'H' in MOVES:  # transfers, from the definition: every u, every one or two neighbours, every v
            adj = {}
            for a, b in st: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
            for u in adj:
                nb = sorted(adj[u])
                groups = [(x,) for x in nb] + [(x, y) for i, x in enumerate(nb) for y in nb[i+1:]]
                for grp in groups:
                    v = (2 * grp[0] - u) if len(grp) == 1 else (grp[0] + grp[1] - u)
                    if v < 0 or v > m or v == u: continue
                    rest = [e for e in st if not (u in e and (e[0] in grp or e[1] in grp))]
                    G = nx.Graph(rest); G.add_nodes_from(range(m + 1))
                    if any(nx.has_path(G, w, v) for w in grp): continue   # v inside a moved branch
                    cand.append(frozenset(rest + [(min(v, w), max(v, w)) for w in grp]))
        for c2 in cand:
            M = max(b for a, b in c2)
            if len(c2) != M or c2 in seen: continue
            if graceful(c2, M) and ok(c2, M): seen.add(c2); stack.append(c2)
    return len(seen), finals
MOVES = sys.argv[1]
for line in sys.stdin:
    p = line.split()
    if not p: continue
    t = list(map(int, p[1:])); E = [(t[i], t[i + 1]) for i in range(0, len(t), 2)]
    s, f = run(E, MOVES); print(p[0], "states=%d finals=%d" % (s, f)); sys.stdout.flush()
