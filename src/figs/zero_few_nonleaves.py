#!/usr/bin/env python3
"""figures/zero_few_nonleaves.png: v at distance 2 from the pile; the opening on a tree with 15 nodes."""
import os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__)); N = 14
f = dict(v=0, p=1, q=12, c=13, d=14, l=5, k=10); E = [('p', 'q'), ('q', 'v'), ('v', 'c'), ('v', 'd'), ('d', 'l'), ('d', 'k')]
rest = [a for a in range(N+1) if a not in f.values()]
assert sorted([abs(f[a]-f[b]) for a, b in E]+[a-1 for a in rest]) == list(range(1, N+1))
B, O, G = '#1f6fb4', '#d9730d', '#8a8a8a'; col = lambda s, t: O if {s, t} & {'l', 'k'} else B
fig, ax = plt.subplots(1, 2, figsize=(14, 5.2), gridspec_kw={'width_ratios': [1, 1.7]})
def dot(a, x, y, t, c):
    a.plot(x, y, 'o', ms=20, mfc='white', mec=c, mew=2, zorder=3); a.text(x, y, t, ha='center', va='center', fontsize=10, zorder=4)
a = ax[0]; P = dict(p=(2, 0), q=(0.7, 0), v=(-.6, 0), c=(-1.9, 1.1), d=(-1.9, -.9), l=(-3.1, -.3), k=(-3.1, -1.5))
for s, t in E: a.plot(*zip(P[s], P[t]), color=col(s, t), lw=2)
for i, r in enumerate(rest):
    y = 2.2-4.4*i/(len(rest)-1); x = 3.8-.14*y*y; a.plot([2, x], [0, y], color=G, lw=1); dot(a, x, y, str(r), G)
for s, (x, y) in P.items(): dot(a, x, y, str(f[s]), O if s in 'lk' else B)
a.text(-.5, .4, 'v', fontsize=13, ha='center'); a.text(1.85, .4, 'p', fontsize=13, ha='center'); a.text(3.3, 2.75, 'pile', color=G, ha='center')
a.set_xlim(-3.6, 4.3); a.set_ylim(-2.8, 3.1); a.axis('off'); a.set_title('v at distance 2 from the pile', fontsize=11)
a = ax[1]
def arc(x, y, c, w): a.add_patch(Arc(((x+y)/2, 0), abs(x-y), abs(x-y), theta1=0, theta2=180, color=c, lw=w))
for r in rest: arc(1, r, G, .9)
for s, t in E: arc(f[s], f[t], col(s, t), 2.4)
for i in range(N+1):
    nm = {b: q for q, b in f.items()}.get(i); dot(a, i, 0, str(i), G if nm is None else O if nm in 'lk' else B)
    if nm in ('v', 'p'): a.text(i, -1, nm, ha='center', fontsize=13)
a.set_xlim(-.8, N+.8); a.set_ylim(-1.5, 7.4); a.set_aspect('equal'); a.axis('off')
a.set_title('blue: the opening, lengths 11, 12, 13, 14; orange: a pair with lengths 9 and 4; grey: the pile', fontsize=11)
plt.tight_layout(); plt.savefig(here+'/../../figures/zero_few_nonleaves.png', dpi=110)
