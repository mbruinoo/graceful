# long_arms11.py: figures/long_arms11_near.png (LONG_ARMS_11.md): the set of root places for three junctions in a row.
import sys; sys.path.insert(0, '../lobster/longarms10')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pos import *
W = 10**6; mu = W//80
F = J(Leaf(500*W), Leaf(600*W), W)
N = J(F, Leaf(F.size+W), W//4)
Z = J(N, Leaf(N.size+400*W), W//16)
rows = ((F, 0.3125, 'F: two end stretches, 500 and 600 nodes\n(they differ: no hole)'),
        (N, 0.0625, 'N: that branch and an end stretch 1 node longer\n(nearly equal: one hole, near the middle)'),
        (Z, 0, 'F: that branch and an end stretch 400 nodes longer\n(they differ: the hole is filled)'))
fig, axes = plt.subplots(3, 1, figsize=(9, 4.4))
for ax, (T, above, title) in zip(axes, rows):
    a = pos(T, mu + int(above*W), mu, {}, False); total = T.size/W
    ax.barh(0, total, color='#eeeeee', height=.6)
    for l, r in a: ax.barh(0, (r-l)/W, left=l/W, color='#1b7f5b', height=.6)
    mid = [(l, r) for l, r in gaps(a, T.size) if l > 10*W and r < T.size - 10*W]
    if mid:
        x = (mid[0][0] + mid[-1][1])/2/W
        ax.annotate('the only hole: about %.0f nodes around here' % ((mid[-1][1]-mid[0][0])/W), (x, .3), (x, .85), ha='center', fontsize=8, color='#c0392b', arrowprops=dict(arrowstyle='->', color='#c0392b'))
    ax.set_title(title, fontsize=9, loc='left'); ax.set_yticks([]); ax.set_ylim(-.4, 1.1); ax.set_xlim(0, total)
    for s in ('top', 'left', 'right'): ax.spines[s].set_visible(False)
axes[2].set_xlabel('position of the root on the number line (W = 1 node here; each bar drawn to its own length)', fontsize=8)
plt.tight_layout(); plt.savefig('../../figures/long_arms11_near.png', dpi=170)
