#!/usr/bin/env python3
"""figures/exceptions.png : the smallest request that no single leaf reaches and two leaves do. Top: a ready labelling
of T with the new leaf y in; bottom: the same with the two leaves taken off. Everything is re-checked here."""
import os, sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../rules'))
from stick import parse, labellings, ports, without, graceful
par, p = parse('((()())()[()])')
E = [(par[i], i) for i in range(1, len(par))]
Z = (2, 3)                                   # the two leaves under the first branch

def drop(E, lab, Z):
    for z in sorted(Z, reverse=True):
        E, lab = without(E, lab, z)
    return E, lab

found = None
for L in labellings(par):
    lab = dict(enumerate(L))
    s = ports(E, lab, p)
    if not s:
        continue
    for z in Z:                              # the only leaves allowed alone (the others leave the rule's scope)
        F, M = without(E, lab, z)
        assert not (graceful(F, M) and ports(F, M, p))
    F, M = drop(E, lab, Z)
    if found is None and graceful(F, M) and ports(F, M, p):
        found = lab, s[0], ports(F, M, p)[0]
lab, s, s2 = found
col = {0: '#222222', 2: '#ee7733', 3: '#ee7733', 'y': '#009988', p: '#aa3377'}
c = lambda u: col.get(u, '#4477aa')
pos = {0: (0, 0), 1: (-1.3, -1), 2: (-1.9, -2), 3: (-.7, -2), 4: (0, -1.2), p: (1.3, -1), 6: (1.9, -2), 'y': (.7, -2)}
name = {0: 'v', p: 'p', 'y': 'y', 2: 'z', 3: 'z'}
fig = plt.figure(figsize=(12, 5.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.5])
a = fig.add_subplot(gs[:, 0])
for u, w in E + [(p, 'y')]:
    a.plot(*zip(pos[u], pos[w]), color='#009988' if w == 'y' else '#ee7733' if w in Z else '#777777', lw=2,
           ls='--' if w == 'y' else '-', zorder=1)
for u in pos:
    a.scatter(*pos[u], s=480, color=c(u), zorder=2)
    a.text(*pos[u], name.get(u, ''), ha='center', va='center', color='white', fontsize=13)
a.set_title('new leaf y on p: no single leaf z can be\nput back last, the two together can')
a.axis('off'); a.set_aspect('equal'); a.set_xlim(-2.4, 2.4); a.set_ylim(-2.4, .4)
for k, (edges, labels, at, title) in enumerate((
        (E, lab, s, 'the tree with y (graceful)'),
        (*drop(E, lab, Z), s2, 'both z taken off and their numbers closed up; y put in again (graceful)'))):
    m = {u: l + (l >= at) for u, l in labels.items()}; m['y'] = at
    assert graceful(edges + [(p, 'y')], m)
    b = fig.add_subplot(gs[k, 1])
    for u, w in edges + [(p, 'y')]:
        x, y = sorted((m[u], m[w]))
        colr = '#009988' if w == 'y' else '#ee7733' if (k == 0 and w in Z) else '#777777'
        b.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .75, theta1=0, theta2=180, color=colr, lw=2))
    for u in m:
        cc = c(u) if k == 0 else {0: '#222222', 'y': '#009988', p: '#aa3377'}.get(u, '#4477aa')
        b.scatter(m[u], 0, s=330, color=cc, zorder=3)
        b.text(m[u], 0, m[u], ha='center', va='center', color='white', fontsize=10)
    b.set_title(title, fontsize=10)
    b.set_xlim(-.6, 7.6); b.set_ylim(-.8, 3); b.set_aspect('equal'); b.axis('off')
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/exceptions.png'), dpi=110)
