"""figures/contacts.png: a tree of 3 hubs with legs of 2 nodes and its linear diagram. At the hub on 0 the number of
a neighbour is the length of its edge; at the hub on 2 or 4 the length is the number minus 2 or 4.
Finds a graceful labelling with the hubs on 0, 2, 4 by search and checks it."""
import os, sys, random, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
legs = [3, 2, 2]; G = nx.Graph([(0, 1), (0, 2)]); nxt = 3; order = []
for h, k in enumerate(legs):
    for _ in range(k): G.add_edge(h, nxt); G.add_edge(nxt, nxt+1); order.append((h, nxt)); nxt += 2
N = nxt-1; lab = {0: 0, 1: 2, 2: 4}; rng = random.Random(1)
def go(i, seq, used, lens):
    if i == len(seq): return True
    p, v = seq[i]; c = [x for x in range(N+1) if x not in used and abs(x-lab[p]) not in lens]; rng.shuffle(c)
    for x in c:
        lab[v] = x
        if go(i+1, seq, used | {x}, lens | {abs(x-lab[p])}): return True
    lab.pop(v, None); return False
seq = [e for h, v in order for e in ((h, v), (v, v+1))]
assert go(0, seq, {0, 2, 4}, {2, 4})
T = nx.relabel_nodes(G, lab)
assert nx.is_tree(T) and sorted(T) == list(range(N+1)) and sorted(abs(a-b) for a, b in T.edges) == list(range(1, N+1))
C = {0: '#0072B2', 2: '#E69F00', 4: '#009E73'}; con = {h: sorted(x for x in T[h] if x not in C) for h in C}
for h in C: assert all(abs(x-h) == x-h for x in con[h])
fig, (ax, bx) = plt.subplots(1, 2, figsize=(16, 7), gridspec_kw=dict(width_ratios=[1, 1.35]))
pos = nx.kamada_kawai_layout(T)
def colour(a, b):
    for h in C:
        if (a == h and b in con[h]) or (b == h and a in con[h]): return C[h]
    return '#AAAAAA'
for a, b in T.edges:
    k = colour(a, b); nx.draw_networkx_edges(T, pos, [(a, b)], ax=ax, edge_color=k, width=3)
    a, b = min(a, b), max(a, b)
    bx.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.95, theta1=0, theta2=180, color=k, lw=1.3 if k == '#AAAAAA' else 2.6))
fill = lambda v: C[v] if v in C else 'white'; ink = lambda v: 'white' if v in C else 'black'
nx.draw_networkx_nodes(T, pos, ax=ax, node_size=430, edgecolors='black', node_color=[fill(v) for v in T])
for v in T:
    ax.text(*pos[v], str(v), ha='center', va='center', fontsize=11, color=ink(v))
    bx.plot(v, 0, 'o', ms=18, mfc=fill(v), mec='black'); bx.text(v, 0, str(v), ha='center', va='center', fontsize=10, color=ink(v))
ax.axis('off'); ax.set_title('the tree: three hubs with legs of 2 nodes', fontsize=14)
bx.set_xlim(-.8, N+.8); bx.set_ylim(-.8, N*.5+.3); bx.set_aspect('equal'); bx.axis('off'); bx.set_title('the same tree on the line', fontsize=14)
txt = lambda h: 'hub %d: ' % h+', '.join('number %d, length %d' % (x, x-h) for x in con[h])
fig.legend([Line2D([], [], color=C[h], lw=3) for h in C], [txt(h) for h in C], loc='lower center', fontsize=12, frameon=False)
fig.subplots_adjust(left=.01, right=.99, top=.94, bottom=.16, wspace=.02)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/contacts.png'), dpi=110)
print(sorted(T.edges), [txt(h) for h in C])
