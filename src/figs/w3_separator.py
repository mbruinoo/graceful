#!/usr/bin/env python3
"""Draws figures/w3_separator.png: why the leaf on slot 2 comes off alone in figures/w3_example.png.
Arcs that pass over the leaf's slot shrink by one when the gap closes; arcs that do not pass over it keep their length.
Usage: python3 src/figs/w3_separator.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
arcs = [(0,3),(0,5),(0,6),(1,5),(3,4),(2,4)]   # the line of figures/w3_example.png
y = 2
INK, OVER, CLEAR, LEAF, HUB, GREY = "#1f2933", "#1d4ed8", "#b45309", "#0f766e", "#c2410c", "#9aa5b1"
fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.6))
def draw(a, arcs, top, title, leafslot, labels):
    a.plot([-0.4, top+0.4], [0, 0], color=GREY, lw=1)
    for (lo, hi), col, txt in arcs:
        d = hi - lo
        a.add_patch(Arc(((lo+hi)/2, 0), d, d*0.9, theta1=0, theta2=180, color=col, lw=2,
                        ls="--" if col == LEAF else "-"))
        a.text((lo+hi)/2, d*0.45+0.08, txt, ha="center", va="bottom", fontsize=11, color=col)
    for s in range(top+1):
        col = HUB if s == 0 else LEAF if s == leafslot else "white"
        a.scatter([s], [0], s=420, color=col, edgecolor=INK, lw=1.6, zorder=3)
        a.text(s, 0, labels[s], ha="center", va="center", fontsize=12,
               color="white" if s in (0, leafslot) else INK, zorder=4)
    a.set_title(title, fontsize=12, color=INK)
    a.set_xlim(-0.7, 6.7); a.set_ylim(-1.5, 3.5); a.set_aspect("equal"); a.axis("off")
before, after = [], []
for lo, hi in arcs:
    d = hi - lo
    if y in (lo, hi):
        before.append(((lo, hi), LEAF, f"{d}")); continue
    over = lo < y < hi
    before.append(((lo, hi), OVER if over else CLEAR, f"{d}"))
    nlo, nhi = lo - (lo > y), hi - (hi > y)
    after.append(((nlo, nhi), OVER if over else CLEAR, f"{d} → {nhi-nlo}" if over else f"{d}"))
draw(ax[0], before, 6, "Before: the leaf sits on slot 2, on the arc of length 2", y, [str(s) for s in range(7)])
draw(ax[1], after, 5, "After: slot 2 is gone, everything to its right moves one step left", None, [str(s) for s in range(6)])
ax[0].axvline(y, ymin=0.05, ymax=0.95, color=LEAF, lw=1, ls=":")
ax[0].text(3, -1.0, "blue: longer than 2, and passes over slot 2\norange: shorter than 2, and stays clear of slot 2",
           ha="center", fontsize=10.5, color=INK)
ax[1].text(2.5, -1.0, "blue arcs each lose one: 3, 4, 5, 6 become 2, 3, 4, 5\norange arc keeps its length: 1 stays 1",
           ha="center", fontsize=10.5, color=INK)
fig.suptitle("Why this leaf comes off alone: every longer arc is an umbrella over its slot, every shorter arc stays clear",
             fontsize=12.5, color=INK, y=1.0)
fig.tight_layout()
fig.savefig("figures/w3_separator.png", dpi=160, bbox_inches="tight", facecolor="white")
