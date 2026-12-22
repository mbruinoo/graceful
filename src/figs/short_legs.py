#!/usr/bin/env python3
"""Draws figures/gloss_short_legs.png: a node carrying many short legs, as a tree and as a linear diagram.
The labelling is the nested-pairs one of src/tips (3 legs of 2 nodes on q); asserted graceful.
Usage: python3 src/figs/short_legs.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyBboxPatch
INK, ROOT, Q, BLUE, GREEN, GREY, BOX = "#1f2933", "#c2410c", "#b45309", "#1d4ed8", "#0f766e", "#9aa5b1", "#eef2ff"
old = [(0, 8), (0, 9), (0, 10), (1, 8)]              # v = 0 with leaves 9, 10; path v - 8 - q; q = 1
fromq = [(1, 3), (1, 5), (1, 7)]; inside = [(3, 6), (4, 5), (2, 7)]   # legs q-3-6, q-5-4, q-7-2
arcs = old + fromq + inside
assert sorted(b - a for a, b in arcs) == list(range(1, 11))
assert sorted(b - a for a, b in fromq) == [2, 4, 6] and sorted(b - a for a, b in inside) == [1, 3, 5]
fig, ax = plt.subplots(1, 2, figsize=(15.5, 5.2), gridspec_kw={"width_ratios": [1, 1.5]})
a = ax[0]
pos = {0: (0, 0), 9: (-1.1, -1), 10: (-0.3, -1), 8: (1.1, -1), 1: (1.1, -2), 3: (0.1, -3), 6: (0.1, -4), 5: (1.1, -3), 4: (1.1, -4), 7: (2.1, -3), 2: (2.1, -4)}
a.add_patch(FancyBboxPatch((-0.35, -4.45), 2.9, 1.95, boxstyle="round,pad=0.05,rounding_size=0.25", fc=BOX, ec="none", zorder=0))
for (u, w) in arcs:
    col = BLUE if (u, w) in fromq else GREEN if (u, w) in inside else INK
    a.plot([pos[u][0], pos[w][0]], [pos[u][1], pos[w][1]], color=col, lw=2.4 if col != INK else 1.6, zorder=1)
    a.text((pos[u][0] + pos[w][0]) / 2 + 0.13, (pos[u][1] + pos[w][1]) / 2, str(abs(u - w)), fontsize=9.5, color=col)
for x, (px, py) in pos.items():
    a.scatter([px], [py], s=430, color=ROOT if x == 0 else Q if x == 1 else "white", edgecolor=INK, lw=1.5, zorder=2)
    a.text(px, py, str(x), ha="center", va="center", fontsize=11, color="white" if x in (0, 1) else INK, zorder=3)
a.text(-0.25, 0.3, "root", color=ROOT, fontsize=10.5, ha="right")
a.text(1.4, -1.95, "q: the crowded node", color=Q, fontsize=10.5, va="center")
a.text(1.1, -4.75, "three short legs: each a bare path of 2 nodes hanging on q", ha="center", fontsize=10.5, color=INK)
a.set_title("The tree: one node carrying many short legs", fontsize=12.5, color=INK)
a.set_xlim(-1.8, 3.9); a.set_ylim(-5.1, 0.7); a.set_aspect("equal"); a.axis("off")
b = ax[1]
b.plot([-0.5, 10.5], [0, 0], color=GREY, lw=1)
for lo, hi in arcs:
    d = hi - lo; col = BLUE if (lo, hi) in fromq else GREEN if (lo, hi) in inside else GREY
    b.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.8, theta1=0, theta2=180, color=col, lw=2.4 if col != GREY else 1.4))
    b.text((lo + hi) / 2, d * 0.4 + 0.06, str(d), ha="center", va="bottom", fontsize=10, color=col if col != GREY else INK)
for s in range(11):
    b.scatter([s], [0], s=380, color=ROOT if s == 0 else Q if s == 1 else "white", edgecolor=INK, lw=1.5, zorder=3)
    b.text(s, 0, str(s), ha="center", va="center", fontsize=10.5, color="white" if s in (0, 1) else INK, zorder=4)
b.text(5, -0.8, "The same tree as a linear diagram. The six leg nodes sit on 2 to 7 as nested pairs:\n"
       "blue edges from q have the even lengths 2, 4, 6; green edges inside a leg the odd lengths 1, 3, 5.\n"
       "With more legs the nest just gets deeper: the same pattern works for any number of them.", ha="center", va="top", fontsize=10.5, color=INK)
b.set_title("How they fit: nested pairs", fontsize=12.5, color=INK)
b.set_xlim(-0.8, 10.8); b.set_ylim(-2.6, 4.6); b.set_aspect("equal"); b.axis("off")
fig.tight_layout(); fig.savefig("figures/gloss_short_legs.png", dpi=140, bbox_inches="tight", facecolor="white")
