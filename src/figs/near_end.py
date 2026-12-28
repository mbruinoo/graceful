"""The pair the join cannot reach (notes/near_end_28dec.md). Output: figures/near_end_wide.png"""
import math, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(12, 4.6))
A, B = "#2b6cb0", "#dd8833"
def draw(a, cut, title):
    a.axis("off"); a.set_aspect("equal"); a.set_xlim(-2.6, 2.6); a.set_ylim(-2.6, 2.6); a.set_title(title, fontsize=11)
    for k in range(4):
        t = math.pi / 4 + k * math.pi / 2
        P = [(0, 0), (math.cos(t), math.sin(t)), (2.2 * math.cos(t), 2.2 * math.sin(t))]
        for i in (0, 1):
            inB = k == 0 and cut is not None and i + 1 >= cut + 1
            cutedge = k == 0 and cut == i
            a.plot(*zip(P[i], P[i + 1]), color="#c0392b" if cutedge else "#555", lw=2, ls="--" if cutedge else "-", zorder=1)
        for i in (1, 2):
            a.scatter(*P[i], s=170, color=B if (k == 0 and cut is not None and i > cut) else A, edgecolor="k", zorder=2)
    a.scatter(0, 0, s=260, color=A, edgecolor="k", zorder=3); a.text(0, -.45, "v", ha="center", fontsize=14)
draw(ax[0], None, "v at the middle of a spider\nwith 4 legs of 2 nodes")
draw(ax[1], 0, "cut off a whole leg: the blue piece\nhas 3 such legs")
draw(ax[2], 1, "cut off one leaf: the blue piece\nstill has 3 such legs")
fig.text(.5, .03, "A tree of diameter 4 that is not a caterpillar has no α-labelling (Rosa 1967), so no cut leaves an α piece that holds v (blue).", ha="center", fontsize=11)
plt.savefig("figures/near_end_wide.png", dpi=150, facecolor="white", bbox_inches="tight")
