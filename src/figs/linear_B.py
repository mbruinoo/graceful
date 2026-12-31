"""figures/linear_B.png: a covered shape and two uncovered ones (k = 10^8). Schematic, not to scale."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
fig, ax = plt.subplots(3, 1, figsize=(9, 8.4))
def draw(a, nodes, leaves, colour, title, dots=True):
    xs = np.arange(nodes)*2.0
    a.plot(xs, [0]*nodes, color="k", lw=1.2, zorder=1)
    for x in xs:
        for dx in (np.linspace(-.75, .75, leaves) if leaves > 1 else [0]):
            a.plot([x, x+dx], [0, -1], color=colour, lw=.9)
            a.plot(x+dx, -1, "o", ms=4, color=colour)
    a.plot(xs, [0]*nodes, "o", ms=8, color="k", zorder=3)
    if dots: a.text(xs[-1]+1.1, 0, "…", fontsize=18, va="center")
    a.set_title(title, fontsize=10.5, loc="left"); a.axis("off"); a.set_xlim(-1.2, 17); a.set_ylim(-1.3, .4)
draw(ax[0], 8, 7, "tab:green", "Covered: 36,841,362 inner nodes, each with 5,428,681 leaves (any tree on the inner nodes)")
draw(ax[1], 8, 1, "tab:orange", "Not covered: 100,000,000 inner nodes with one leaf each (no bunch reaches 500 ln k: Q = 0)")
draw(ax[2], 2, 13, "tab:red", "Not covered: 10 inner nodes, however large their bunches (each counts at most k / ln k)")
fig.suptitle("Cordial over k = 100,000,000 elements (schematic: bunches drawn with a few leaves)", fontsize=11)
fig.tight_layout(); fig.savefig("figures/linear_B.png", dpi=150)
