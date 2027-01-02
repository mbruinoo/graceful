#!/usr/bin/env python3
"""Picture of notes/zero_giant_piles.md, row 'next': two piles with one common neighbour v, a branch at one of them, v on 0.
Left: the tree; right: its linear diagram; below: the two lists (numbers and lengths) and how the leaves join them. Re-checked from the edges."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
# coordinates of the page: p on 0, q on 1, v on N; drawn after the reflection x -> N-x, so v is on 0
N = 13; V, P, Q, EE, F, G = range(6); core = {V: 13, P: 0, Q: 1, EE: 10, F: 9, G: 4}; E = [(V, P), (V, Q), (Q, EE), (EE, F), (EE, G)]
ns = set(core.values()); ls = {abs(core[a]-core[b]) for a, b in E}; lp, lq = [], []; c = 0
for l in range(N, 0, -1):                      # from the top down: l is paid from 1 by the number l+1 if that one is waiting, else from 0 by l itself
    nfree, lfree = l not in ns, l not in ls
    if c: assert lfree; lq.append(l+1); c = nfree
    elif lfree: assert nfree; lp.append(l)
    else: c = nfree
assert not c and len(lp) == 4 and len(lq) == 4
f = dict(core); n = 6; edges = list(E); own = {}
for h, L in ((P, lp), (Q, lq)):
    for x in L: f[n] = x; edges.append((h, n)); own[n] = h; n += 1
g = {x: N-a for x, a in f.items()}
assert g[V] == 0 and sorted(g.values()) == list(range(N+1)) and sorted(abs(g[a]-g[b]) for a, b in edges) == list(range(1, N+1))
BL, OR, GY = '#2a6fbb', '#d9731a', '#8a8a8a'
col = lambda a, b: BL if b < 6 else OR if own[b] == Q else GY
fill = lambda x: '#dbe8f6' if x < 6 else '#fbe3cf' if own[x] == Q else '#eeeeee'
pos = {V: (0, 0), P: (-1.6, 0), Q: (1.6, 0), EE: (3.1, 0), F: (4.3, .7), G: (4.3, -.7)}
for h, L, x0 in ((P, [x for x in own if own[x] == P], -2.5), (Q, [x for x in own if own[x] == Q], .55)):
    for i, x in enumerate(L): pos[x] = (x0+(0 if h == P else .7*i), (1.05-.7*i) if h == P else -1.35)
names = {V: 'v', P: 'p', Q: 'q', EE: 'e', F: "f", G: "f'"}
fig = plt.figure(figsize=(14, 9.4)); X = fig.add_axes((.01, .47, .42, .47)); Z = fig.add_axes((.44, .47, .55, .47)); Y = fig.add_axes((.03, .03, .94, .36))
for a, b in edges: X.plot(*zip(pos[a], pos[b]), color=col(a, b), lw=2.4, zorder=1)
for x in range(n):
    X.scatter(*pos[x], s=420, color=fill(x), edgecolor='black', zorder=2); X.text(*pos[x], str(g[x]), ha='center', va='center', fontsize=11, zorder=3)
    if x in names: X.text(pos[x][0], pos[x][1]+.3, names[x], ha='center', fontsize=14, style='italic')
X.set_xlim(-3, 4.8); X.set_ylim(-1.8, 1.6); X.axis('off'); X.set_title('two piles of 4, v between them on 0, one branch e at q', fontsize=12.5)
for a, b in edges:
    s, t = sorted((g[a], g[b])); Z.add_patch(Arc(((s+t)/2, 0), t-s, (t-s)*.8, theta1=0, theta2=180, color=col(a, b), lw=2.1))
for x in range(n):
    Z.scatter(g[x], 0, s=330, color=fill(x), edgecolor='black', zorder=2); Z.text(g[x], 0, str(g[x]), ha='center', va='center', fontsize=10.5, zorder=3)
    if x in names: Z.text(g[x], -.85, names[x], ha='center', fontsize=14, style='italic')
Z.set_xlim(-.6, N+.6); Z.set_ylim(-1.3, N*.4+.5); Z.axis('off'); Z.set_title('its linear diagram', fontsize=12.5)
for x in range(1, N+1):
    for y, S, hi in ((1, ns, 'number'), (0, ls, 'length')):
        used = x in S; Y.scatter(x, y, s=430, color='#dbe8f6' if used else 'white', edgecolor=BL if used else 'black', zorder=2); Y.text(x, y, str(x), ha='center', va='center', fontsize=11, color=BL if used else 'black', zorder=3)
for x in lp: Y.plot((x, x), (1, 0), color=GY, lw=2.4, zorder=1)
for x in lq: Y.plot((x, x-1), (1, 0), color=OR, lw=2.4, zorder=1)
Y.text(.35, 1, 'numbers\n(seen from p)', ha='right', va='center', fontsize=12); Y.text(.35, 0, 'lengths', ha='right', va='center', fontsize=12)
Y.set_xlim(-1.4, N+.5); Y.set_ylim(-.35, 1.4); Y.axis('off')
Y.set_title('blue: used by v, p, q, e, f, f\'. A leaf of p (grey) has length = number, a leaf of q (orange) is one shorter. The orange stretches end where a blue number meets them', fontsize=12)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_giant_piles.png'), dpi=100)
