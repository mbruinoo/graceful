#!/usr/bin/env python3
"""fig_exceptions.png: the first failing trees at n = |A|-1, |A|, |A|+1 for A = Z2 x Z2 x Z2 (two stars)."""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
def star(a, cx, leaves, lo, hi):
    import math
    for i in range(leaves):
        t = math.radians(lo + (hi - lo) * (i / (leaves - 1) if leaves > 1 else .5))
        x, y = cx + math.cos(t), math.sin(t)
        a.plot([cx, x], [0, y], 'k', lw=1.2, zorder=1); a.plot(x, y, 'o', ms=10, mfc='white', mec='k', zorder=2)
for a, (d1, d2, mid, title) in zip(ax, [(4, 2, True, '7 nodes (= |A| - 1)'), (4, 4, False, '8 nodes (= |A|)'), (4, 4, True, '9 nodes (= |A| + 1)')]):
    x2 = 3.0 if mid else 1.8
    a.plot([0, x2], [0, 0], 'k', lw=1.2, zorder=1)
    star(a, 0, d1 - 1, 110, 250); star(a, x2, d2 - 1, -70, 70)
    for x in (0, x2): a.plot(x, 0, 'o', ms=14, mfc='#c33', mec='k', zorder=3)
    if mid: a.plot(x2 / 2, 0, 'o', ms=12, mfc='#59c', mec='k', zorder=3)
    a.set_title(f'{title}\ncentres with {d1} and {d2} edges', fontsize=11)
    a.set_xlim(-1.3, 4.3); a.set_ylim(-1.3, 1.3); a.set_aspect('equal'); a.axis('off')
fig.suptitle('Not cordial for Z2 x Z2 x Z2: two stars, joined directly or through one node, both centres with an even number of edges')
fig.tight_layout(); fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig_exceptions.png'), dpi=160)
