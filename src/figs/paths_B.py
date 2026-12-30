"""Picture for notes/proofs/paths_B_30dec.md: six nodes put into one edge, modulo 3."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

k = 3
fig, axs = plt.subplots(2, 1, figsize=(9, 4.2))

def node(ax, x, y, val, upper, new=False):
    ax.plot(x, y, "o", ms=26, mfc="#ffd84d" if new else "white", mec="#1d4ed8" if upper else "#222", mew=2.5)
    ax.text(x, y, str(val), ha="center", va="center", fontsize=13)

def draw(ax, xs, vals, title, newset):
    # a path with one extra leaf at each end, so that u and v are ordinary nodes of a bigger tree
    for i in range(len(xs)-1):
        a, b = vals[i], vals[i+1]
        up, low = (a, b) if i % 2 == 0 else (b, a)
        ax.plot(xs[i:i+2], [0, 0], color="#888", lw=2, zorder=0)
        ax.text((xs[i]+xs[i+1])/2, 0.32, str((up-low) % k), ha="center", color="#b91c1c", fontsize=12)
    for i, (x, v) in enumerate(zip(xs, vals)):
        node(ax, x, 0, v, i % 2 == 0, i in newset)
    ax.set_title(title, fontsize=12)
    ax.set_xlim(-0.6, 9.6); ax.set_ylim(-0.7, 0.7); ax.axis("off")

walk = [0, 0, 1, 2, 2, 1]
u, v = 1, 0
p = 2                                   # walk[p] = u
new = [walk[(p+t) % 6] for t in range(1, 7)]
draw(axs[0], [0, 1], [u, v], "before: an edge uv of a tree (rest of the tree not drawn), k = 3", set())
draw(axs[1], list(range(8)), [u]+new+[v],
     "after: six new nodes (yellow); new lengths are each of 0, 1, 2 twice, plus the old one", set(range(1, 7)))
for ax, xs in ((axs[0], (0, 1)), (axs[1], (0, 7))):
    for x, name in zip(xs, "uv"):
        ax.text(x, -0.5, name, ha="center", fontsize=13)
plt.tight_layout()
plt.savefig(pathlib.Path(__file__).resolve().parents[2] / "figures" / "paths_B.png", dpi=150)
