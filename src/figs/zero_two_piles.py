#!/usr/bin/env python3
"""Picture of notes/zero_two_piles.md, row F3: f - v - z, z next to both piles p and q. Left: the tree; right: its linear diagram;
below: numbers and lengths seen from q, the leaves of p reflect x to 10-x. Everything is re-checked from the edges."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
V, F, Z, P, Q = range(5); core = {Q: 0, V: -1, F: 9, P: 10, Z: 11}; E = [(V, F), (V, Z), (Z, P), (Z, Q)]; N = 12; T = 10
lp, lq = [1, 2, 8, 5], [3, 7, 4, 6]; f = dict(core); n = 5; edges = list(E); own = {}
for h, L in ((P, lp), (Q, lq)):
    for x in L: f[n] = x; edges.append((h, n)); own[n] = h; n += 1
g = {x: a+1 for x, a in f.items()}
assert g[V] == 0 and sorted(g.values()) == list(range(N+1)) and sorted(abs(g[a]-g[b]) for a, b in edges) == list(range(1, N+1))
BL, OR, GY = '#2a6fbb', '#d9731a', '#8a8a8a'
col = lambda a, b: BL if b < 5 else OR if own[b] == P else GY
fill = lambda x: '#dbe8f6' if x < 5 else '#fbe3cf' if own[x] == P else '#eeeeee'
pos = {F: (-3, 0), V: (-1.6, 0), Z: (-.2, 0), P: (1.3, .95), Q: (1.3, -.95)}
for h, s in ((P, 1), (Q, -1)):
    for i, x in enumerate([x for x in own if own[x] == h]): pos[x] = (2.9, s*(.95+.48*(1.5-i)))
fig = plt.figure(figsize=(14, 9.4)); X = fig.add_axes((.01, .47, .42, .47)); Y = fig.add_axes((.44, .47, .55, .47)); W = fig.add_axes((.03, .03, .94, .36))
for a, b in edges: X.plot(*zip(pos[a], pos[b]), color=col(a, b), lw=2.4, zorder=1)
names = {V: 'v', F: 'f', Z: 'z', P: 'p', Q: 'q'}
for x in range(n):
    X.scatter(*pos[x], s=420, color=fill(x), edgecolor='black', zorder=2); X.text(*pos[x], str(g[x]), ha='center', va='center', fontsize=11, zorder=3)
    if x in names: X.text(pos[x][0], pos[x][1]+.24, names[x], ha='center', fontsize=14, style='italic')
X.set_xlim(-3.5, 3.4); X.set_ylim(-2, 2); X.axis('off'); X.set_title('two piles of 4 leaves, v with one leaf f', fontsize=12.5)
for a, b in edges:
    s, t = sorted((g[a], g[b])); Y.add_patch(Arc(((s+t)/2, 0), t-s, (t-s)*.8, theta1=0, theta2=180, color=col(a, b), lw=2.1))
for x in range(n):
    Y.scatter(g[x], 0, s=330, color=fill(x), edgecolor='black', zorder=2); Y.text(g[x], 0, str(g[x]), ha='center', va='center', fontsize=10.5, zorder=3)
    if x in names: Y.text(g[x], -.8, names[x], ha='center', fontsize=14, style='italic')
Y.set_xlim(-.6, N+.6); Y.set_ylim(-1.2, N*.4+.5); Y.axis('off'); Y.set_title('its linear diagram', fontsize=12.5)
ns = {a for a in core.values()}; ls = {abs(core[a]-core[b]) for a, b in E}
for x in range(1, T+1):
    for y, S in ((1, ns), (0, ls)):
        u = x in S; W.scatter(x, y, s=430, color='#dbe8f6' if u else 'white', edgecolor=BL if u else 'black', zorder=2); W.text(x, y, str(x), ha='center', va='center', fontsize=11, color=BL if u else 'black', zorder=3)
for x in lq: W.plot((x, x), (1, 0), color=GY, lw=2.4, zorder=1)
for x in lp: W.plot((x, T-x), (1, 0), color=OR, lw=2.4, zorder=1)
W.text(.35, 1, 'numbers\n(seen from q)', ha='right', va='center', fontsize=12); W.text(.35, 0, 'lengths', ha='right', va='center', fontsize=12)
W.set_xlim(-1.2, T+.6); W.set_ylim(-.35, 1.4); W.axis('off')
W.set_title('Seen from q, p has 10. A leaf of q (grey) has length = number, a leaf of p (orange) has length 10 − number.\n9 is used as a number and 1 as a length, so number 1 goes to p. The rest goes in pairs 2, 8 · 3, 7 · 4, 6; the middle, 5, to either pile', fontsize=12)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_two_piles.png'), dpi=100)
