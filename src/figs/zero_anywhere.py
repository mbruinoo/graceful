#!/usr/bin/env python3
"""figures/zero_anywhere.png: two trees with 14 nodes; in one v cannot carry 0, in the other it can."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here+'/../glue/zero_large')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from pile import solve
assert solve([(0, 1), (1, 2), (2, 3)], 1, 0, 10) is None                 # two stars with 1 and 10 leaves
N = 13; f = dict(v=0, p=13, c=11, z=12, e=4, f=2); E = [('v', 'p'), ('v', 'c'), ('c', 'z'), ('p', 'e'), ('e', 'f')]
rest = [a for a in range(N+1) if a not in f.values()]
assert sorted([abs(f[a]-f[b]) for a, b in E]+[N-a for a in rest]) == list(range(1, N+1))
B, O, G, K = '#1f6fb4', '#d9730d', '#8a8a8a', '#111111'
fig, ax = plt.subplots(1, 3, figsize=(15, 5), gridspec_kw={'width_ratios': [1, 1.1, 2]})
def dot(a, x, y, t, c):
    a.plot(x, y, 'o', ms=19, mfc='white', mec=c, mew=2, zorder=3); a.text(x, y, t, ha='center', va='center', fontsize=10, zorder=4)
for a, good in ((ax[0], False), (ax[1], True)):
    P = dict(v=(0, 0), p=(2, 0), c=(-1.2, 0), z=(-2.3, 0)); ed = [('v', 'p'), ('v', 'c'), ('c', 'z')]
    if good: P.update(e=(2, -1.6), f=(1, -2.3)); ed += [('p', 'e'), ('e', 'f')]
    for s, t in ed:
        a.plot(*zip(P[s], P[t]), color=O if 'e' in (s, t) else B, lw=2)
    k = 8 if good else 10
    for i in range(k):
        y = 1.9-3.8*i/(k-1) if not good else 2-3*i/(k-1); x = 4-.16*y*y
        a.plot([2, x], [0, y], color=G, lw=1); a.plot(x, y, 'o', ms=6, color=G, zorder=3)
    for q, (x, y) in P.items(): dot(a, x, y, str(f[q]) if good else '', O if q in 'ef' else B)
    a.text(0, .42, 'v', ha='center', fontsize=13); a.text(1.85, .42, 'p', ha='center', fontsize=13)
    a.text(3.6, 2.35, f'pile of {k} leaves', ha='center', color=G, fontsize=10)
    a.set_title('two stars: v can not be 0' if not good else 'two leaves of p moved onto a path (orange): v can be 0', fontsize=11)
    a.set_xlim(-2.8, 4.6); a.set_ylim(-3, 2.8); a.axis('off')
a = ax[2]
def arc(x, y, c, w): a.add_patch(Arc(((x+y)/2, 0), abs(x-y), abs(x-y), theta1=0, theta2=180, color=c, lw=w))
for r in rest: arc(r, N, G, .9)
for s, t in E: arc(f[s], f[t], O if 'e' in (s, t) else B, 2.4)
for i in range(N+1):
    nm = {b: q for q, b in f.items()}.get(i); dot(a, i, 0, str(i), G if nm is None else O if nm in 'ef' else B)
    if nm in ('v', 'p'): a.text(i, -.95, nm, ha='center', fontsize=13)
a.set_xlim(-.8, N+.8); a.set_ylim(-1.5, 7); a.set_aspect('equal'); a.axis('off'); a.set_title('linear diagram of the middle tree (13 edges, lengths 1 to 13)', fontsize=11)
plt.tight_layout(); plt.savefig(here+'/../../figures/zero_anywhere.png', dpi=110)
