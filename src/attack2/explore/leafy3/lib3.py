# Helpers for leafy3: canonical forms, leafy-tree generator (skeleton + positive leaf counts),
# features (skeleton type, hard vertices, ...), and replay/verification of cvsearch witnesses.
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'leafy2'))
from lib import norm, adj, catalogue, insert, draw, removable, buildable  # noqa: E402
import networkx as nx

def nbrs(n, edges):
    nb = [[] for _ in range(n)]
    for a, b in edges: nb[a].append(b); nb[b].append(a)
    return nb

def _enc(v, p, nb):
    return '(' + ''.join(sorted(_enc(w, v, nb) for w in nb[v] if w != p)) + ')'

def canon(edges):
    n = len(edges) + 1; nb = nbrs(n, edges)
    if n <= 2: return '(())' if n == 2 else '()'
    deg = [len(x) for x in nb]; layer = [v for v in range(n) if deg[v] <= 1]; left = n; gone = [0] * n
    while left > 2:
        nx_ = []; left -= len(layer)
        for v in layer:
            gone[v] = 1
            for w in nb[v]:
                if not gone[w]:
                    deg[w] -= 1
                    if deg[w] == 1: nx_.append(w)
        layer = nx_
    if len(layer) == 1: return _enc(layer[0], -1, nb)
    a, b = _enc(layer[0], layer[1], nb), _enc(layer[1], layer[0], nb)
    return min(a + b, b + a)

def compositions_pos(total, k):
    if k == 0:
        if total == 0: yield ()
        return
    for f in range(1, total - (k - 1) + 1):
        for rest in compositions_pos(total - f, k - 1): yield (f,) + rest

def leafy_trees(n):
    """all leafy trees on n vertices (n >= 3), up to isomorphism, as (edges, skeleton edges, leafcounts)."""
    seen = {}
    for s in range(1, n // 2 + 1):
        L = n - s
        skels = [nx.Graph()] if s == 1 else list(nx.nonisomorphic_trees(s))
        if s == 1: skels[0].add_node(0)
        for S in skels:
            SE = [tuple(e) for e in S.edges()]
            for w in compositions_pos(L, s):
                if s == 1 and w[0] < 2: continue   # a single edge is not of this form
                E = list(SE); nxt = s
                for v in range(s):
                    for _ in range(w[v]): E.append((v, nxt)); nxt += 1
                c = canon(E)
                if c not in seen: seen[c] = (E, SE, w)
    return list(seen.values())

def skeleton(n, edges):
    nb = nbrs(n, edges); core = [v for v in range(n) if len(nb[v]) > 1]
    cs = set(core); SE = [(a, b) for a, b in edges if a in cs and b in cs]
    return core, SE, nb

def features(n, edges):
    core, SE, nb = skeleton(n, edges)
    cs = set(core)
    sdeg = {v: sum(1 for w in nb[v] if w in cs) for v in core}
    nleaf = {v: sum(1 for w in nb[v] if len(nb[w]) == 1) for v in core}
    hard = sum(1 for v in core if nleaf[v] == 1 and sdeg[v] >= 2)
    branch = sum(1 for v in core if sdeg[v] >= 3)
    if len(core) <= 1: sdiam = 0
    else:
        G = nx.Graph(); G.add_nodes_from(core); G.add_edges_from(SE); sdiam = nx.diameter(G)
    # skeleton type
    if branch == 0: typ = 'path'
    elif branch == 1:
        c = [v for v in core if sdeg[v] >= 3][0]
        if sdiam == 2: typ = 'star'
        else: typ = 'spider'
    else:
        # caterpillar skeleton: removing skeleton leaves leaves a path
        sl = [v for v in core if sdeg[v] == 1]
        inner = [v for v in core if sdeg[v] >= 2]
        G = nx.Graph(); G.add_nodes_from(inner); G.add_edges_from([(a, b) for a, b in SE if a in inner and b in inner])
        typ = 'caterpillar' if all(G.degree(v) <= 2 for v in inner) else 'other'
    return dict(type=typ, hard=hard, sdiam=sdiam, branch=branch, s=len(core))

def replay(wit):
    """parse a cvsearch witness and replay it with lib (independent of the C++). Returns final placement."""
    # format: <ends string>|run1 placement=... gap=G r=R word=WWW|run2 ...
    parts = wit.split('|run')
    E = None; runs = []
    for p in parts[1:]:
        head, word = p.split(' word=')
        pl = head.split('placement=')[1].split(' gap=')[0].split()
        g = int(head.split('gap=')[1].split()[0]); r = int(head.split(' r=')[1].split()[0])
        runs.append((norm([tuple(map(int, x.split('-'))) for x in pl]), g, r, word))
    return runs

def run_word(E, g, r, word, check=True):
    for ch in word:
        m = len(E)
        t = g - r if ch == 'a' else g + r - 1
        if check:
            assert (g, t, r) in catalogue(E), ('not an insertion', E, g, t, r)
        E = insert(E, g, t)
        if ch == 'b': g += 1
    return E, g

def edges_of(E):
    return [tuple(e) for e in E]
