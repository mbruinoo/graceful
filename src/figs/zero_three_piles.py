#!/usr/bin/env python3
"""Picture for notes/zero_three_piles.md: a tree with three piles of four leaves, numbered by the list. The labelling is tested before it is drawn."""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
P = 13; num = {'q': 0, 'x': P+3, 'p': P, 'e': 2, 'u': 1}; edges = [('q', 'x'), ('x', 'p'), ('x', 'e'), ('e', 'u')]
piles = {'q': [10, 11, 12, 15], 'p': [5, 7, 4, 9], 'u': [3, 6, 8, 14]}; col = {'q': '#1f77b4', 'p': '#d95f02', 'u': '#2a9d4a', None: '#333333'}
E = [(num[a], num[b], None) for a, b in edges]+[(num[h], x, h) for h in piles for x in piles[h]]; N = len(E)
assert sorted(set(num.values()) | {x for h in piles for x in piles[h]}) == list(range(N+1)) and sorted(abs(a-b) for a, b, _ in E) == list(range(1, N+1))
fig = plt.figure(figsize=(13, 9.2)); g = fig.add_gridspec(2, 2, height_ratios=[1.25, 1], width_ratios=[1, 1.35], hspace=.12, wspace=.05)
ax = fig.add_subplot(g[0, 0]); pos = {'q': (0, 0), 'x': (1.6, 0), 'p': (3.2, 0), 'e': (1.6, -1.5), 'u': (1.6, -3)}
for a, b in edges: ax.plot(*zip(pos[a], pos[b]), color='#333333', lw=2, zorder=1)
for h, ang in (('q', (120, 240)), ('p', (-60, 60)), ('u', (200, 340))):
    for x, t in zip(piles[h], np.radians(np.linspace(*ang, 4))):
        z = (pos[h][0]+1.05*np.cos(t), pos[h][1]+1.05*np.sin(t)); ax.plot(*zip(pos[h], z), color=col[h], lw=1.6, zorder=1); ax.text(*z, x, ha='center', va='center', fontsize=11, bbox=dict(boxstyle='circle,pad=.25', fc='white', ec=col[h]), zorder=3)
for a in pos: ax.text(*pos[a], num[a], ha='center', va='center', fontsize=12, color='white', bbox=dict(boxstyle='circle,pad=.3', fc=col.get(a, '#333333'), ec='none'), zorder=3)
for a, dx, dy in (('q', .05, .55), ('x', 0, .5), ('p', -.05, .55), ('e', .5, 0), ('u', .5, .15)): ax.text(pos[a][0]+dx, pos[a][1]+dy, a, fontsize=13, style='italic', ha='center', va='center')
ax.set_aspect('equal'); ax.axis('off'); ax.set_title('the tree: piles at q, p, u; 0 on q', fontsize=12)
ax = fig.add_subplot(g[0, 1])
for a, b, h in E:
    t = np.linspace(0, np.pi, 60); ax.plot((a+b)/2+abs(a-b)/2*np.cos(t), abs(a-b)/2*.95*np.sin(t), color=col[h], lw=2.4 if h is None else 1.3)
for x in range(N+1): ax.text(x, -.55, x, ha='center', va='center', fontsize=11, weight='bold' if x in num.values() else 'normal'); ax.plot(x, 0, 'o', color='#333333', ms=7 if x in num.values() else 4)
ax.set_aspect('equal'); ax.axis('off'); ax.set_title('its linear diagram; black: the four edges of the rest', fontsize=12)
ax = fig.add_subplot(g[1, :])
L = {abs(a-b): h for a, b, h in E}
for x in range(1, N+1):
    for y, used in ((1, x in num.values()), (0, L[x] is None)): ax.text(x, y, x, ha='center', va='center', fontsize=12, color='white' if used else 'black', bbox=dict(boxstyle='square,pad=.3', fc='#333333' if used else 'white', ec='#999999'), zorder=3)
for h in piles:
    for x in piles[h]: ax.plot([x, abs(x-num[h])], [.87, .13], color=col[h], lw=2)
ax.text(.2, 1, 'number', ha='right', va='center', fontsize=12); ax.text(.2, 0, 'length', ha='right', va='center', fontsize=12)
ax.text(8.5, -.42, 'black: used by the rest.  u (green) joins x to x−1.  p = 13 (orange) joins x to 13−x.  q (blue) joins x to x.', ha='center', fontsize=12)
ax.text(8.5, -.66, 'Green 14→13: the length 13 = P can be made in no other way. The edge x–e has length 14, so the number 14 is spare.', ha='center', fontsize=12)
ax.text(8.5, -.90, 'Chain 6→5, 8→7 at u, its ends 5→8, 7→6 at p: two more leaves for u, paid by two leaves of p.', ha='center', fontsize=12)
ax.set_xlim(-1.3, 17); ax.set_ylim(-1.05, 1.3); ax.axis('off')
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/zero_three_piles.png'), dpi=110, bbox_inches='tight')
