#!/usr/bin/env python3
"""figures/zero_distance_finish.png: a small tree with v at distance 3 from the pile node p, and its linear diagram with v on 0.  The labelling is re-checked here."""
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
N, A = 16, 4
f = {'p': 0, 'q1': A, 'q2': N-2, 'v': -1, 'c': N-1, 's': 1, 'y': N-2-A, 'z': N-1-A}                 # the rule, with p on 0
E = [('p', 'q1', 'path'), ('q1', 'q2', 'path'), ('q2', 'v', 'path'), ('v', 'c', 'c'), ('c', 's', 'c'), ('v', 'y', 'y'), ('y', 'z', 'y')]
g = {k: x+1 for k, x in f.items()}; g['l1'], g['l2'] = N+1, N+2; E += [('v', 'l1', 'leaf'), ('v', 'l2', 'leaf')]; N += 2      # two leaves at v: two new top numbers
pile = [x for x in range(N+1) if x not in g.values()]
L = sorted([abs(g[a]-g[b]) for a, b, _ in E]+[abs(x-g['p']) for x in pile])
assert g['v'] == 0 and len(set(g.values())) == len(g) and L == list(range(1, N+1)), L
COL = {'path': '#1f5fa8', 'c': '#c2410c', 'y': '#1b7f4b', 'leaf': '#7c3aed', 'pile': '#b8bcc4'}
pos = {'p': (0, 0), 'q1': (1.3, 0), 'q2': (2.6, 0), 'v': (3.9, 0), 'c': (5.2, 1.0), 's': (6.5, 1.0), 'y': (5.2, -1.0), 'z': (6.5, -1.0), 'l1': (4.9, .33), 'l2': (4.9, -.33)}
nc = {'p': '#444', 'q1': COL['path'], 'q2': COL['path'], 'v': '#111', 'c': COL['c'], 's': COL['c'], 'y': COL['y'], 'z': COL['y'], 'l1': COL['leaf'], 'l2': COL['leaf']}
fig, (a, b) = plt.subplots(2, 1, figsize=(11, 11.2), gridspec_kw=dict(height_ratios=[1, 2.05])); 
for x, yv in zip(pile, range(len(pile))):
    t = (yv-(len(pile)-1)/2)*.34; q = (-1.5, t); a.plot([0, q[0]], [0, q[1]], color=COL['pile'], lw=1.4, zorder=1)
    a.scatter(*q, s=230, color='white', edgecolor=COL['pile'], zorder=2); a.text(*q, str(x), ha='center', va='center', fontsize=9, color='#555')
for u, w, k in E: a.plot(*zip(pos[u], pos[w]), color=COL[k], lw=2.6, zorder=1)
for k, (x, y) in pos.items():
    a.scatter(x, y, s=430, color=nc[k], zorder=3); a.text(x, y, str(g[k]), ha='center', va='center', color='white', fontsize=11, weight='bold', zorder=4)
    if k[0] != 'l': a.text(x, y+.27, {'q1': 'q₁', 'q2': 'q₂'}.get(k, k), ha='center', va='bottom', fontsize=12, style='italic')
a.text(-1.5, 1.72, f'pile: {len(pile)} leaves at p', ha='center', fontsize=11, color='#555')
a.set_xlim(-2.4, 7.1); a.set_ylim(-1.75, 2.0); a.axis('off'); a.set_title('The tree. v is three edges from p; s is a leaf two edges from v; y is a second branch at v', fontsize=13)
def arc(x, y, c, lw, z): b.add_patch(Arc(((x+y)/2, 0), abs(x-y), abs(x-y)*.95, theta1=0, theta2=180, color=c, lw=lw, zorder=z))
for x in pile: arc(g['p'], x, COL['pile'], 1.2, 1)
for u, w, k in E: arc(g[u], g[w], COL[k], 2.4, 2)
inv = {x: k for k, x in g.items()}
for x in range(N+1):
    k = inv.get(x); b.scatter(x, 0, s=330 if k else 210, color=nc[k] if k else 'white', edgecolor=nc[k] if k else COL['pile'], zorder=3)
    b.text(x, 0, str(x), ha='center', va='center', fontsize=9.5, color='white' if k else '#555', zorder=4, weight='bold' if k else 'normal')
    if k and k[0] != 'l': b.text(x, -.95, {'q1': 'q₁', 'q2': 'q₂'}.get(k, k), ha='center', fontsize=12, style='italic')
b.set_xlim(-.8, N+.8); b.set_ylim(-1.4, N*.5); b.set_aspect('equal'); b.axis('off'); b.set_title(f'Its linear diagram: v on 0, every length 1 to {N} once', fontsize=13)
plt.tight_layout(); out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_distance_finish.png'); plt.savefig(out, dpi=110); print('ok', N, L)
