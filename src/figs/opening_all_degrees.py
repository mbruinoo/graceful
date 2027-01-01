"""figures/opening_all_degrees.png: a real tree with 20 nodes, its opening (the 13 longest
lengths) coloured, beside its linear diagram. Re-checks the labelling it draws."""
import os, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
N = 19
L = lambda a, b: (a, N-b)
groups = [('start: a path of 5 nodes (edges of length 19, 18, 17)', '#0072B2', [L(0, 0), L(0, 1), L(2, 0)]),
          ('busy node 1 feeds the right end (16, 14, 13, 12)', '#E69F00', [L(1, 2), L(1, 4), L(1, 5), L(1, 6)]),
          ('pays the length 15 that the fresh node 16 left out', '#009E73', [L(3, 1)]),
          ('fresh node 16 fills the change of feeder (11, 10, 9)', '#CC3377', [L(5, 3), L(6, 3), L(7, 3)]),
          ('busy node 4 feeds (8, 7)', '#8C564B', [L(4, 7), L(4, 8)]),
          ('not part of the opening (6, ..., 1)', '#AAAAAA', [(9, 15), (3, 8), (15, 19), (6, 9), (9, 11), (10, 11)])]
E = [e for _, _, g in groups for e in g]
G = nx.Graph(E)
assert nx.is_tree(G) and sorted(G) == list(range(N+1))
assert sorted(abs(a-b) for a, b in E) == list(range(1, N+1))
assert sorted(abs(a-b) for _, _, g in groups[:-1] for a, b in g) == list(range(7, 20))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(17, 7.4), gridspec_kw=dict(width_ratios=[1, 1.45]))
pos = nx.kamada_kawai_layout(G)
for _, c, g in groups:
    nx.draw_networkx_edges(G, pos, g, ax=ax, edge_color=c, width=3)
fill = {1: '#E69F00', 4: '#C49C94', 16: '#F4B6CF'}
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=430, edgecolors='black', node_color=[fill.get(v, 'white') for v in G])
nx.draw_networkx_labels(G, pos, ax=ax, font_size=11)
ax.set_title('the tree', fontsize=14); ax.axis('off')
for _, c, g in groups:
    for a, b in g:
        a, b = min(a, b), max(a, b)
        bx.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.95, theta1=0, theta2=180, color=c, lw=2.3))
for v in range(N+1):
    bx.plot(v, 0, 'o', ms=17, mfc=fill.get(v, 'white'), mec='black')
    bx.text(v, 0, str(v), ha='center', va='center', fontsize=10)
bx.set_xlim(-.8, N+.8); bx.set_ylim(-.8, 9.6); bx.set_aspect('equal'); bx.axis('off')
bx.set_title('the same tree on the line', fontsize=14)
fig.legend([Line2D([], [], color=c, lw=3) for _, c, _ in groups], [t for t, _, _ in groups],
           loc='lower center', ncol=2, fontsize=11.5, frameon=False)
fig.subplots_adjust(left=.01, right=.99, top=.94, bottom=.17, wspace=.02)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/opening_all_degrees.png'), dpi=110)
