#!/usr/bin/env python3
"""figures/rules_stocktake.png : the smallest tree on which the leaf-by-leaf step for R sticks (6 nodes). Left the tree,
right its three ready labellings with the new leaf put in, as linear diagrams. Everything is re-checked here."""
import os, sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../rules'))
from stick import parse, labellings, ports, without, graceful
par, p = parse('((())()[()])')
E = [(par[i], i) for i in range(1, len(par))]
v, z = 0, 2
rows = []
for L in labellings(par):
    lab = dict(enumerate(L))
    s = ports(E, lab, p)
    if s:
        F, M = without(E, lab, z)
        assert not graceful(F, M)                   # z never comes off alone
        rows.append((lab, s[0]))
assert len(rows) == 3
col = {0: '#222222', 2: '#ee7733', 'y': '#009988', p: '#aa3377'}
c = lambda u: col.get(u, '#4477aa')
pos = {0: (0, 0), 1: (-1, -.9), 2: (-2, -1.8), 3: (0, -1.1), 4: (1, -.9), 5: (2, -1.8), 'y': (.65, -2.0)}
name = {0: 'v', 2: 'z', p: 'p', 'y': 'y'}
fig = plt.figure(figsize=(12, 7.2))
gs = fig.add_gridspec(3, 2, width_ratios=[1, 1.5])
a = fig.add_subplot(gs[:, 0])
for u, w in E + [(p, 'y')]:
    a.plot(*zip(pos[u], pos[w]), color='#009988' if w == 'y' else '#777777', lw=2, ls='--' if w == 'y' else '-', zorder=1)
for u in pos:
    a.scatter(*pos[u], s=480, color=c(u), zorder=2)
    a.text(*pos[u], name.get(u, ''), ha='center', va='center', color='white', fontsize=13)
a.set_title('root v, new leaf y to go on p.\nThe only leaf we may take off first is z.')
a.axis('off'); a.set_aspect('equal'); a.set_xlim(-2.4, 2.4); a.set_ylim(-2.4, .4)
for k, (lab, s) in enumerate(rows):
    m = {u: l + (l >= s) for u, l in lab.items()}; m['y'] = s
    assert graceful(E + [(p, 'y')], m)
    b = fig.add_subplot(gs[k, 1])
    for u, w in E + [(p, 'y')]:
        x, y = sorted((m[u], m[w]))
        colr = '#009988' if w == 'y' else '#ee7733' if w == z else '#777777'
        b.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .75, theta1=0, theta2=180, color=colr, lw=2))
    for u in m:
        b.scatter(m[u], 0, s=330, color=c(u), zorder=3)
        b.text(m[u], 0, m[u], ha='center', va='center', color='white', fontsize=10)
    # z comes off alone only if every longer edge passes over it and no shorter one does
    zl = abs(m[z] - m[par[z]])
    for u, w in E + [(p, 'y')]:
        d = abs(m[u] - m[w]); x, y = sorted((m[u], m[w]))
        if w != z and (d > zl) != (x < m[z] < y):
            why = f"z's edge has length {zl}; the edge of length {d} " + ('is not over z' if d > zl else 'is over z')
            break
    b.set_title(why, fontsize=10)
    b.set_xlim(-.6, 6.6); b.set_ylim(-.8, 2.6); b.set_aspect('equal'); b.axis('off')
fig.suptitle('R holds here (y fits in three ways), but in none of them can z be taken off alone', fontsize=13)
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/rules_stocktake.png'), dpi=110)
