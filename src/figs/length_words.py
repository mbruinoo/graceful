#!/usr/bin/env python3
"""Draws figures/gloss_length.png: an edge of length 3 with 2 nodes under it, and a path of length 3.
Usage: python3 src/figs/length_words.py   (the numbering is asserted graceful)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, HOT, BLUE, GREY, UNDER = "#1f2933", "#c2410c", "#1d4ed8", "#9aa5b1", "#fde68a"
N = 6
arcs = [(0, 6), (0, 5), (1, 5), (1, 4), (2, 4), (2, 3)]
assert sorted(b - a for a, b in arcs) == list(range(1, N + 1))
edge = (1, 4); under = [s for s in range(N + 1) if edge[0] < s < edge[1]]
assert edge in arcs and under == [2, 3]
path = [(0, 5), (1, 5), (1, 4)]; assert all(e in arcs for e in path)   # the path 0 - 5 - 1 - 4
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
def draw(a, colour, title, note):
    a.plot([-0.5, N + 0.5], [0, 0], color=GREY, lw=1)
    for lo, hi in arcs:
        d = hi - lo; col = colour.get((lo, hi), INK)
        a.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.9, theta1=0, theta2=180, color=col, lw=2.8 if col != INK else 1.3, alpha=1 if col != INK else .55))
        a.text((lo + hi) / 2, d * 0.45 + 0.06, str(d), ha="center", va="bottom", fontsize=10.5, color=col)
    for s in range(N + 1):
        a.scatter([s], [0], s=420, color=UNDER if (s in under and title.startswith("An edge")) else "white", edgecolor=INK, lw=1.5, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=11, zorder=4)
    a.text(N / 2, -0.7, note, ha="center", va="top", fontsize=10.5, color=INK)
    a.set_title(title, fontsize=12.5, color=INK)
    a.set_xlim(-0.8, N + 0.8); a.set_ylim(-2.0, 3.4); a.set_aspect("equal"); a.axis("off")
draw(ax[0], {edge: HOT}, "An edge of length 3",
     "The orange edge joins the nodes on 1 and 4:  4 − 1 = 3.\nIt has 2 nodes under it, on 2 and 3 (yellow).\nIts own two ends do not count as under it.")
draw(ax[1], {e: BLUE for e in path}, "A path of length 3",
     "The blue path is 0, 5, 1, 4: three edges in a row, four nodes.\nIts edges have lengths 5, 4 and 3.\n7 nodes sit on 0 to 6, so the longest edge has length 6.")
fig.suptitle("The nodes are on the number line. Each edge is drawn as an arc, and its length is the distance between its two nodes.", fontsize=12.5, color=INK, y=1.0)
fig.tight_layout(); fig.savefig("figures/gloss_length.png", dpi=150, bbox_inches="tight", facecolor="white")
