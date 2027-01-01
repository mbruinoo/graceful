"""figures/supplies.png: one window and one exchange (two nodes swap numbers) in a real tree with
20 nodes, beside its linear diagram. Re-checks the labelling and the lengths it prints."""
import os, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
E = [(0, 19), (0, 18), (2, 19), (1, 17), (1, 15), (1, 14), (1, 13), (3, 18), (5, 16), (6, 16), (7, 16),
     (4, 12), (4, 11), (9, 15), (3, 8), (15, 19), (6, 9), (9, 11), (10, 11)]
G = nx.Graph(E); N = 19
assert nx.is_tree(G) and sorted(G) == list(range(N+1))
assert sorted(abs(a-b) for a, b in E) == list(range(1, N+1))
win, ex = [(3, 8)], [e for e in E if 9 in e or 7 in e]
sw = {9: 7, 7: 9}; f = lambda v: sw.get(v, v)
assert G.degree(9) == 3 and G.degree(7) == 1 and not G.has_edge(7, 9)
old = [abs(a-b) for a, b in ex]; new = [abs(f(a)-f(b)) for a, b in ex]
B, O = '#0072B2', '#E69F00'
col = {**{v: '#9CCBE8' for v in (3, 8)}, **{v: '#F6CE78' for v in (7, 9)}}
fig, (ax, bx) = plt.subplots(1, 2, figsize=(16, 7), gridspec_kw=dict(width_ratios=[1, 1.35]))
pos = nx.kamada_kawai_layout(G)
ec = {tuple(sorted(e)): '#AAAAAA' for e in E}
for e in win: ec[tuple(sorted(e))] = B
for e in ex: ec[tuple(sorted(e))] = O
for e, c in ec.items(): nx.draw_networkx_edges(G, pos, [e], ax=ax, edge_color=c, width=3)
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=430, edgecolors='black', node_color=[col.get(v, 'white') for v in G])
nx.draw_networkx_labels(G, pos, ax=ax, font_size=11); ax.axis('off'); ax.set_title('the tree', fontsize=14)
def arc(a, b, c, ls='-', lw=2.3):
    a, b = min(a, b), max(a, b)
    bx.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.95, theta1=0, theta2=180, color=c, lw=lw, ls=ls))
for (a, b), c in ec.items(): arc(a, b, c, lw=2.6 if c != '#AAAAAA' else 1.3)
for a, b in ex: arc(f(a), f(b), O, ls=':')
for v in range(N+1):
    bx.plot(v, 0, 'o', ms=17, mfc=col.get(v, 'white'), mec='black'); bx.text(v, 0, str(v), ha='center', va='center', fontsize=10)
bx.set_xlim(-.8, N+.8); bx.set_ylim(-.8, 9.5); bx.set_aspect('equal'); bx.axis('off'); bx.set_title('the same tree on the line', fontsize=14)
L = lambda c, s='-': Line2D([], [], color=c, lw=3, ls=s)
fig.legend([L(B), L(O), L(O, ':')],
           ['window: leaf 8 with its parent 3, left open to the end',
            'exchange nodes 9 (three edges) and 7 (a leaf): lengths ' + ', '.join(map(str, old)),
            'after 9 and 7 swap numbers: lengths ' + ', '.join(map(str, new))], loc='lower center', fontsize=12, frameon=False)
fig.subplots_adjust(left=.01, right=.99, top=.94, bottom=.16, wspace=.02)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/supplies.png'), dpi=110)
print(ex, old, new)
