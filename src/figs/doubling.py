"""Picture for notes/new_trees_from_placement_26dec.md, section 9: a path of 4 nodes, a tree of 8 nodes over it, and its linear diagram."""
import os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
small = [(0, 3), (3, 1), (1, 2)]; pairs = [(0, 7), (6, 1), (2, 5), (4, 3)]; new = [(0, 6), (6, 2), (2, 4)]   # pairs over 0, 3, 1, 2
e = pairs+new; assert sorted(abs(a-b) for a, b in small) == [1, 2, 3] and sorted(abs(a-b) for a, b in e) == list(range(1, 8)) and all(min(x) < 4 <= max(x) for x in e)
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6), gridspec_kw=dict(width_ratios=(1, 1, 1.5)))
def node(a, x, y, t, c): a.plot(x, y, "o", ms=21, mfc="white", mec=c, mew=2, zorder=3); a.text(x, y, str(t), ha="center", va="center", fontsize=12, zorder=4)
LO, HI = "#1f5fa8", "#c0392b"
for i, v in enumerate((0, 3, 1, 2)): node(ax[0], i, .5, v, LO if v < 2 else HI)
ax[0].plot([0, 3], [.5, .5], "k", lw=1.5, zorder=1); ax[0].set_title("a path of 4 nodes, α-labelled")
for i, (a, b) in enumerate(pairs):
    ax[1].plot([i, i], [0, 1], color="#888", lw=6, zorder=1); node(ax[1], i, 1, a, LO if a < 4 else HI); node(ax[1], i, 0, b, LO if b < 4 else HI)
ax[1].plot([0, 3], [1, 1], "k", lw=1.5, zorder=1); ax[1].set_title("each node becomes a pair (thick edge);\nthe numbers of a pair add up to 7")
for a, b in e:
    a, b = sorted((a, b)); th = (a, b) in [tuple(sorted(p)) for p in pairs]
    ax[2].add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.62, theta1=0, theta2=180, color="#888" if th else "k", lw=4 if th else 1.5))
for v in range(8): node(ax[2], v, 0, v, LO if v < 4 else HI)
ax[2].set_xlim(-.5, 7.5); ax[2].set_ylim(-.5, 2.5); ax[2].set_title("the linear diagram: lengths 1 to 7, once each;\nevery arc is above the gap between 3 and 4")
for a in ax[:2]: a.set_xlim(-.5, 3.5); a.set_ylim(-.5, 1.6)
for a in ax: a.axis("off")
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "doubling.png"), dpi=130)
