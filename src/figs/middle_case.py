"""figures/middle_case.png: the three kinds of large trees, one small real tree for each with a graceful labelling (found by search, re-checked here)."""
import os, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
def label(G):
    n = len(G); order = list(nx.bfs_tree(G, max(G, key=G.degree))); par = {v: p for p, v in nx.bfs_edges(G, order[0])}; f = {}; used = set(); L = set()
    def go(i):
        if i == n: return True
        v = order[i]
        for x in range(n):
            if x in used: continue
            d = abs(x-f[par[v]]) if i else None
            if d in L: continue
            f[v] = x; used.add(x); L.add(d)
            if go(i+1): return True
            used.discard(x); L.discard(d)
        return False
    assert go(0); return f
A = nx.Graph([(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(3,9),(9,10),(10,11)])                 # long stretches
B = nx.Graph([(0,1),(1,2),(2,3),(3,4),(1,5),(1,6),(2,7),(3,8),(3,9),(7,10),(4,11)])                 # both shares
C = nx.Graph([(0,i) for i in range(1,9)]+[(1,9),(1,10),(1,11)])                                     # nearly all leaves
T = [(A,'mostly long bare stretches','#56B4E9','Proved: 10^5610 edges for each stretch'),(B,'plenty of leaves, plenty of other nodes','#009E73','Proved: a recipe for "large"'),(C,'nearly all leaves','#E69F00','Proved: 10^400 nodes for each non-leaf')]
fig, ax = plt.subplots(2, 3, figsize=(17, 8), gridspec_kw=dict(height_ratios=[1.25, 1]))
for j, (G, t, c, s) in enumerate(T):
    f = label(G); n = len(G); assert nx.is_tree(G) and sorted(f.values()) == list(range(n)) and sorted(abs(f[a]-f[b]) for a, b in G.edges) == list(range(1, n))
    leaf = [v for v in G if G.degree(v) == 1]; col = [c if v in leaf else 'white' for v in G]
    p = nx.kamada_kawai_layout(G); nx.draw_networkx(G, p, ax=ax[0][j], labels=f, node_color=col, edgecolors='black', node_size=520, width=2, edge_color='#999999', font_size=12)
    ax[0][j].set_title(f'{t}\n{s}', fontsize=15); ax[0][j].axis('off'); ax[0][j].margins(.1)
    b = ax[1][j]; lv = {f[v] for v in leaf}
    for u, v in G.edges:
        x, y = sorted((f[u], f[v])); b.add_patch(Arc(((x+y)/2, 0), y-x, (y-x)*.8, theta1=0, theta2=180, color='#777777', lw=1.7))
    for x in range(n): b.plot(x, 0, 'o', ms=18, mfc=c if x in lv else 'white', mec='black'); b.text(x, 0, str(x), ha='center', va='center', fontsize=11)
    b.set_xlim(-.7, n-.3); b.set_ylim(-.7, 5); b.set_aspect('equal'); b.axis('off'); print(t, len(leaf), 'leaves of', n)
fig.text(.5, .02, 'Coloured nodes are leaves. 12 nodes each, labelled gracefully by search: only to show the three shapes, far below any size in the theorem.', ha='center', fontsize=13)
fig.subplots_adjust(left=.01, right=.99, top=.9, bottom=.06, wspace=.04, hspace=.05)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/middle_case.png'), dpi=90)
