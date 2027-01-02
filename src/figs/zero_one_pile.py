#!/usr/bin/env python3
"""figures/zero_one_pile.png: one tree of Theorem 2 of notes/zero_one_pile.md and its linear diagram, same colours. The labelling is re-checked here."""
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
N, G, z, y = 22, 21, 4, 3                      # numbers seen from p = 0; v = -1
f = {'p': 0, 'v': -1, 'q': N-2, 'c': G, 'z': z, 'y': y, 'm': z+y, 'w': G-z, 'l': G-2*z-y}
E = [('p', 'q'), ('q', 'v'), ('v', 'c'), ('c', 'z'), ('p', 'y'), ('y', 'm'), ('m', 'w'), ('w', 'l')]
pile = [x for x in range(-1, N) if x not in f.values()]
L = [abs(f[a]-f[b]) for a, b in E]+[abs(x) for x in pile]
assert sorted(L) == list(range(1, N+1)) and sorted(list(f.values())+pile) == list(range(-1, N)), 'not graceful'
g = {a: b+1 for a, b in f.items()}; pl = [x+1 for x in pile]      # 0 on v
B, O, Gc, K = '#1f5fa8', '#d9731a', '#2b8a3e', '#b5b5b5'
col = {'p': B, 'q': B, 'v': B, 'c': O, 'z': O, 'y': Gc, 'm': Gc, 'w': Gc, 'l': Gc}
ec = {('p', 'q'): B, ('q', 'v'): B, ('v', 'c'): O, ('c', 'z'): O}
pos = {'l': (0, 0), 'w': (1.6, 0), 'm': (3.2, 0), 'y': (4.8, 0), 'p': (6.4, 0), 'q': (8, 0), 'v': (9.6, 0), 'c': (11.2, 0), 'z': (12.8, 0)}
fig, (a, b) = plt.subplots(2, 1, figsize=(12.5, 9), gridspec_kw={'height_ratios': [1, 2.1]})
for u, w in E: a.plot(*zip(pos[u], pos[w]), color=ec.get((u, w), Gc), lw=3, zorder=1)
for i, x in enumerate(pl):
    X = 6.4+(i-(len(pl)-1)/2)*.62; a.plot([6.4, X], [0, -1.15], color=K, lw=1, zorder=0); a.text(X, -1.35, str(x), ha='center', va='center', fontsize=10, color='#666')
names = {'p': 'p', 'v': 'v', 'q': '', 'c': 'top node, odd number left over', 'z': 'its leaf', 'y': '', 'm': '', 'w': '', 'l': ''}
for u, (X, Y) in pos.items():
    a.scatter([X], [Y], s=620, color=col[u], zorder=3); a.text(X, Y, str(g[u]), ha='center', va='center', color='white', fontsize=13, fontweight='bold', zorder=4)
for u, t, c in (('p', 'p, with the pile', B), ('v', 'v carries 0', B)): a.text(pos[u][0], .42, t, ha='center', fontsize=12, color=c)
a.text(2.4, .42, 'a path of 4 nodes at p: takes up the odd one', ha='center', fontsize=12, color=Gc); a.text(12.1, .42, 'top node and its leaf', ha='center', fontsize=12, color=O)
a.set_xlim(-.7, 13.6); a.set_ylim(-1.7, .9); a.axis('off'); a.set_title('0 on v at distance two from the pile: the tree, with a graceful labelling (22 edges)', fontsize=14)
H = .62
def arc(u, w, c, lw, lab=True, zo=1):
    s, t = sorted((u, w)); b.add_patch(Arc(((s+t)/2, 0), t-s, (t-s)*H*2*.8, theta1=0, theta2=180, color=c, lw=lw, zorder=zo))
    if lab: b.text((s+t)/2, (t-s)*H*.8, str(t-s), ha='center', va='center', fontsize=12, color=c, fontweight='bold', bbox=dict(fc='white', ec='none', pad=.8), zorder=5)
for x in pl: arc(1, x, '#dddddd', .9, False, 0)
for u, w in E: arc(g[u], g[w], ec.get((u, w), Gc), 2.6)
inv = {b_: a_ for a_, b_ in g.items()}
for x in range(N+1):
    c = col[inv[x]] if x in inv else K; b.scatter([x], [0], s=330, color=c, zorder=6); b.text(x, 0, str(x), ha='center', va='center', color='white', fontsize=10, fontweight='bold', zorder=7)
for u in 'pv': b.text(g[u], -.85, u, ha='center', fontsize=13, color=B)
b.text(11, -1.9, 'The linear diagram; the number on an arc is its length. Green and orange together: nodes at distance 3, 4, 7, 10, 17 from p,\nand edges of length 3, 4, 7, 10, 17. Grey: the pile takes every number that is left.', ha='center', va='top', fontsize=11.5)
b.set_xlim(-.8, N+.8); b.set_ylim(-3.6, 11.8); b.axis('off'); fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/zero_one_pile.png'), dpi=110)
