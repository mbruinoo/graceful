# Leaf moves and the unjoined pairs.
# A LEAF MOVE takes a leaf v off its neighbour u and hangs it on another vertex w (short: w adjacent to u).
# For n <= N: (1) the exchange-neighbour pairs of shapes not realised by any jump; (2) leaf-move neighbour pairs:
# realised by a jump? by a jump that itself moves a leaf bracket?  (3) per placement: share of placements of T
# that can jump to T', over ordered leaf-move pairs (T, T').
import sys, itertools, networkx as nx
from collections import defaultdict
from core import tree
from sametree import canon
def desc(p, E):
    G = nx.Graph(E(p)); return f"degrees {sorted((d for _, d in G.degree()), reverse=True)} diameter {nx.diameter(G)} edges {sorted(tuple(sorted(e)) for e in G.edges())}"
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; pl = {}
    def E(pos): return tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        if tree(E(pos), n): pl[pos] = canon(E(pos), n)
    rep = {}; fibre = defaultdict(list)
    for p, s in pl.items(): rep.setdefault(s, p); fibre[s].append(p)
    allx = set(); leafx = set(); shortx = set()
    for s, p in rep.items():
        G = nx.Graph(E(p))
        for e in list(G.edges()):
            G.remove_edge(*e); A = nx.node_connected_component(G, e[0]); B = set(G) - A
            for x in A:
                for y in B:
                    t = canon(tuple(G.edges()) + ((x, y),), n)
                    if t == s: continue
                    allx.add(frozenset((s, t)))
                    if len(A) == 1 or len(B) == 1:
                        leafx.add(frozenset((s, t)))
                        u = e[1] if len(A) == 1 else e[0]; w = y if len(A) == 1 else x
                        if (u, w) in G.edges() or (w, u) in G.edges(): shortx.add(frozenset((s, t)))
            G.add_edge(*e)
    real = set(); realleaf = set(); can = defaultdict(set); canleaf = defaultdict(set)
    for p, s in pl.items():
        deg = defaultdict(int)
        for a, b in E(p): deg[a] += 1; deg[b] += 1
        for d in range(m):
            a = p[d]; isleaf = deg[a] == 1 or deg[a + d + 1] == 1
            for q in range(n - d - 1):
                if q == a: continue
                r = p[:d] + (q,) + p[d + 1:]
                if r in pl and pl[r] != s:
                    k = frozenset((s, pl[r])); real.add(k); can[(s, pl[r])].add(p)
                    if isleaf:
                        # same vertex stays a leaf: the leaf end keeps its label
                        lf = a if deg[a] == 1 else a + d + 1
                        if lf in (q, q + d + 1): realleaf.add(k); canleaf[(s, pl[r])].add(p)
    miss = allx - real
    print(f"n={n}: shapes {len(rep)}; exchange pairs {len(allx)}, unjoined {len(miss)}; leaf-move pairs {len(leafx)}, joined by a jump {len(leafx & real)}, joined by a jump of that leaf's bracket {len(leafx & realleaf)}; short leaf-move pairs {len(shortx)}, joined {len(shortx & real)}, by leaf bracket {len(shortx & realleaf)}")
    print(f"      unjoined pairs that are leaf moves: {len(miss & leafx)}; that are short leaf moves: {len(miss & shortx)}")
    sh = []; shl = []
    for k in leafx:
        s, t = tuple(k)
        for a, b in ((s, t), (t, s)):
            sh.append(len(can[(a, b)]) / len(fibre[a])); shl.append(len(canleaf[(a, b)]) / len(fibre[a]))
    print(f"      per placement, over ordered leaf-move pairs: share of placements of T with a jump to T': mean {sum(sh)/len(sh):.2f}, least {min(sh):.2f}, pairs where every placement can {sum(1 for x in sh if x == 1)}/{len(sh)}; with a leaf-bracket jump: mean {sum(shl)/len(shl):.2f}")
    if n >= 8 or True:
        for k in sorted(miss, key=lambda k: sorted(k)):
            s, t = tuple(k); print(f"      UNJOINED{' (leaf move)' if k in leafx else ''}:\n         {desc(rep[s], E)}  [{len(fibre[s])} placements]\n         {desc(rep[t], E)}  [{len(fibre[t])} placements]")
    sys.stdout.flush()
