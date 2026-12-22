#!/usr/bin/env python3
"""Draws figures/gloss_staircase.png: star, staircase, and one jump (one arc moved), on 7 nodes.
Usage: python3 src/figs/staircase.py   (each picture is asserted to be a graceful numbering of a tree)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, MOVE, OLD, GREY = "#1f2933", "#c2410c", "#9aa5b1", "#9aa5b1"
N = 6
def check(arcs):
    assert sorted(b - a for a, b in arcs) == list(range(1, N + 1)), "arc lengths"
    par = list(range(N + 1))
    def f(x):
        while par[x] != x: x = par[x]
        return x
    for a, b in arcs:
        assert f(a) != f(b), "cycle"; par[f(a)] = f(b)
def staircase(arcs):
    left = {b - a: a for a, b in arcs}
    return left[N] == 0 and all(left[k] - left[k + 1] in (0, 1) for k in range(1, N))
star = [(0, k) for k in range(1, 7)]
stair = [(0, 6), (0, 5), (1, 5), (1, 4), (2, 4), (2, 3)]
jump = [(0, 6), (0, 5), (1, 5), (1, 4), (0, 2), (2, 3)]
for a in (star, stair, jump): check(a)
assert staircase(star) and staircase(stair) and not staircase(jump)
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
def draw(a, arcs, title, hot=None, ghost=None, note=""):
    a.plot([-0.4, N + 0.4], [0, 0], color=GREY, lw=1)
    if ghost:
        lo, hi = ghost; d = hi - lo
        a.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.9, theta1=0, theta2=180, color=OLD, lw=1.6, ls="--"))
    for lo, hi in arcs:
        d = hi - lo; col = MOVE if (lo, hi) == hot else INK
        a.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.9, theta1=0, theta2=180, color=col, lw=2.4 if col == MOVE else 1.6))
        a.text((lo + hi) / 2, d * 0.45 + 0.06, str(d), ha="center", va="bottom", fontsize=10.5, color=col)
    for s in range(N + 1):
        a.scatter([s], [0], s=400, color="white", edgecolor=INK, lw=1.5, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=11, zorder=4)
    a.text(N / 2, -0.75, note, ha="center", va="top", fontsize=10.5, color=INK)
    a.set_title(title, fontsize=12, color=INK)
    a.set_xlim(-0.7, N + 0.7); a.set_ylim(-2.1, 3.4); a.set_aspect("equal"); a.axis("off")
draw(ax[0], star, "The star: every arc starts at 0",
     note="The simplest graceful numbering.\nIt is also the simplest staircase.")
draw(ax[1], stair, "A staircase",
     note="Going from each arc to the next shorter one,\nthe left end stays or steps one slot to the right.\nThe arcs nest like steps. The tree is a caterpillar.")
draw(ax[2], jump, "One jump: the arc of length 2 moved", hot=(0, 2), ghost=(2, 4),
     note="One arc lifted (dashed) and put down elsewhere,\nsame length, still a tree: still graceful.\nThis one is no longer a staircase.")
fig.suptitle("Staircase, and moving one arc at a time (Kotzig's question: do such jumps connect all graceful numberings?)",
             fontsize=12.5, color=INK, y=1.0)
fig.tight_layout()
fig.savefig("figures/gloss_staircase.png", dpi=150, bbox_inches="tight", facecolor="white")
