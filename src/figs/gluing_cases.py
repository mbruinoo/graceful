"""figures/gluing_cases.png.  python3 src/figs/gluing_cases.py   (the labelling is found and checked here; the counts are the output of src/glue/cases/cover.cpp)"""
import sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(R, "src/glue/cases"))
from near import labs
O, B, K = "#d9730d", "#2166ac", "#222222"
par = [-1, 0, 1, 1, 0, 4, 4, 5]; m = 7; f = labs(par, -1, m)[0]; s = 3      # T: root with two branches, 7 edges, root on -1
xy = {0: (0, 0), 1: (1, .8), 2: (2, 1.3), 3: (2, .4), 4: (1, -.8), 5: (2, -.4), 6: (2, -1.3), 7: (3, -.4), 8: (-1, 0), 9: (-2, 0), 10: (-3, 0)}
g = [0] + [x + 1 for x in f[1:]] + [m + 3, 1, m + 2]; P = par + [0, 8, 9]   # leg of 3 nodes: 10, 1, 9
assert sorted(g) == list(range(11)) and sorted(abs(g[i] - g[P[i]]) for i in range(1, 11)) == list(range(1, 11))
def dia(ax, f, P, t, lo, hi):
    for i in range(1, len(P)):
        a, b = sorted((f[i], f[P[i]])); ax.add_patch(Arc(((a + b) / 2, 0), b - a, (b - a) * .7, theta1=0, theta2=180, color=B if i >= 8 else O, lw=2))
    for i, x in enumerate(f): ax.scatter(x, 0, s=270, color=K if i == 0 else B if i >= 8 else O, zorder=3); ax.text(x, 0, str(x).replace("-", "−"), color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(lo - .6, hi + .6); ax.set_ylim(-.5, 4); ax.axis("off"); ax.set_title(t, fontsize=12)
def tree(ax, f, P, t):
    for i in range(1, len(P)): ax.plot(*zip(xy[i], xy[P[i]]), color=B if i >= 8 else O, lw=2.6, zorder=1)
    for i, x in enumerate(f): ax.scatter(*xy[i], s=330, color=K if i == 0 else B if i >= 8 else O, zorder=2); ax.text(*xy[i], str(x).replace("-", "−"), color="w", ha="center", va="center", weight="bold", fontsize=12)
    ax.set_xlim(-3.5, 3.5); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=12)
fig = plt.figure(figsize=(13, 11.5)); gs = fig.add_gridspec(3, 2, height_ratios=[1, 1.2, 1.2], hspace=.28, wspace=.15)
tree(fig.add_subplot(gs[0, 0]), f, par, "T with its root (black) on −1: lengths 1 to 7")
tree(fig.add_subplot(gs[0, 1]), g, P, "T with a leg of 3 nodes: root on 0, lengths 1 to 10")
dia(fig.add_subplot(gs[1, 0]), f, par, "T alone: the number 0 is left free", -1, 10); dia(fig.add_subplot(gs[1, 1]), g, P, "all of T moves up by 1; the leg takes the lengths 8, 9, 10", -1, 10)
n = list(range(4, 12)); tot = [4, 9, 19, 47, 112, 283, 715, 1837]; a = [2, 6, 15, 43, 101, 277, 686, 1831]; none = [1, 1, 2, 2, 6, 4, 17, 4]
ax = fig.add_subplot(gs[2, :]); w = .36
ax.bar([x - w / 2 for x in n], [100 * p / q for p, q in zip(a, tot)], w, color=O, label="pushing: T has a labelling with the root on −1"); ax.bar([x + w / 2 for x in n], [100 * (q - p) / q for p, q in zip(none, tot)], w, color="#1b9e77", label="pushing or exchange")
for x, p, q in zip(n, none, tot): ax.text(x + w / 2, 101, f"all but {p}\nof {q}", ha="center", fontsize=9.5)
ax.set_ylim(0, 150); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlabel("nodes of T", fontsize=11); ax.set_ylabel("trees T, %", fontsize=11); ax.legend(frameon=False, fontsize=10.5, loc="upper left", ncol=2); ax.set_title("A leg of 2 nodes on every T that has a labelling with 0 on its root: how often the two rules give one", fontsize=12, pad=8)
for z in ("top", "right"): ax.spines[z].set_visible(False)
fig.savefig(os.path.join(R, "figures/gluing_cases.png"), dpi=110, bbox_inches="tight"); print(f, g)
