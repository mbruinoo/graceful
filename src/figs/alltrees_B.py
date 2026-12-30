"""The double star C(8,8), A = Z3 x Z3: both middle nodes 0, the 16 leaves take what is left. Counts asserted before drawing."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import Counter
from math import cos, sin, pi
els = [(a, b) for a in range(3) for b in range(3)]
left, right = els[1:], els[1:]                       # each of the 8 non-zero elements twice in all
nodes = [(0, 0)] * 2 + left + right
assert Counter(nodes) == Counter({e: 2 for e in els})
assert Counter([(0, 0)] + left + right) == Counter({e: (1 if e == (0, 0) else 2) for e in els})
C = {e: plt.cm.tab10(i) for i, e in enumerate(els)}
name = lambda e: "%d%d" % e
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.plot([0, 4], [0, 0], color=C[(0, 0)], lw=3, zorder=1); ax.text(2, .2, '00', ha='center', fontsize=12)
for x, ls, mid in [(0, left, 180), (4, right, 0)]:
    for t, e in enumerate(ls):
        th = (mid - 100 + 200 * t / 7) * pi / 180
        X, Y = x + 2.2 * cos(th), 2.2 * sin(th)
        ax.plot([x, X], [0, Y], color=C[e], lw=2.5, zorder=1)
        ax.scatter([X], [Y], s=520, color=C[e], zorder=2)
        ax.text(X, Y, name(e), color='w', ha='center', va='center', fontsize=12, zorder=3)
    ax.scatter([x], [0], s=640, color=C[(0, 0)], zorder=2)
    ax.text(x, 0, '00', color='w', ha='center', va='center', fontsize=13, zorder=3)
ax.text(2, 2.75, "18 nodes, numbers in Z3 x Z3.  Both middle nodes 00, so an edge to a leaf has the leaf's number as its sum.", ha='center', fontsize=12)
ax.text(2, -2.75, "Nodes: each of the 9 elements twice.  Edge sums: each twice, except 00 once.", ha='center', fontsize=12)
ax.set_xlim(-2.8, 6.8); ax.set_ylim(-3.1, 3.1); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('figures/alltrees_B.png', dpi=120, bbox_inches='tight')
