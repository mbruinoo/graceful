#!/usr/bin/env python3
"""Draws figures/r_example.png: statement R (ledger, W3 worker) on one 6-node tree, for both of its inner nodes.
R: hub v with 3 or more neighbours on slot 0; p any other node that is not a leaf; then some graceful line is
ready for a new leaf at p (a slot can be opened so that the new leaf's arc and all others have lengths 1..n once each).
Usage: python3 src/figs/r_example.py     (examples found by brute force from the definition)"""
import itertools, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
E = [(0,1),(0,2),(0,3),(1,4),(2,5)]; n = 6; hub = 0
pos = {0:(0,0), 1:(-1.1,-1), 4:(-1.1,-2), 2:(0,-1), 5:(0,-2), 3:(1.1,-1)}
INK, HUB, P, NEW, GREY = "#1f2933", "#c2410c", "#1d4ed8", "#0f766e", "#9aa5b1"
def find(p):
    """a graceful line f of the tree, hub on 0, and a slot s for a new leaf on p: open slot s (labels >= s move up)"""
    for perm in itertools.permutations(range(1, n)):
        f = dict(zip([x for x in range(n) if x != hub], perm)); f[hub] = 0
        if sorted(abs(f[a]-f[b]) for a,b in E) != list(range(1, n)): continue
        for s in range(1, n+1):
            g = {x: f[x] + (f[x] >= s) for x in f}
            ls = sorted([abs(g[a]-g[b]) for a,b in E] + [abs(g[p]-s)])
            if ls == list(range(1, n+1)): return f, s, g
    return None
def line(a, lab, edges, top, title, pnode, newslot=None, newedge=None, opener=None):
    a.plot([-0.4, top+0.4], [0, 0], color=GREY, lw=1)
    for u, w in edges:
        lo, hi = sorted((lab[u], lab[w])); d = hi - lo
        a.add_patch(Arc(((lo+hi)/2, 0), d, d*0.9, theta1=0, theta2=180, color=INK, lw=1.6))
        a.text((lo+hi)/2, d*0.45+0.06, str(d), ha="center", va="bottom", fontsize=10, color=INK)
    if newedge:
        lo, hi = sorted(newedge); d = hi - lo
        a.add_patch(Arc(((lo+hi)/2, 0), d, d*0.9, theta1=0, theta2=180, color=NEW, lw=2.2))
        a.text((lo+hi)/2, d*0.45+0.06, str(d), ha="center", va="bottom", fontsize=10, color=NEW, fontweight="bold")
    for x, s in lab.items():
        col = HUB if x == hub else P if x == pnode else "white"
        a.scatter([s], [0], s=380, color=col, edgecolor=INK, lw=1.5, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=11, color="white" if x in (hub, pnode) else INK, zorder=4)
    if newslot is not None:
        a.scatter([newslot], [0], s=380, color=NEW, edgecolor=INK, lw=1.5, zorder=3)
        a.text(newslot, 0, str(newslot), ha="center", va="center", fontsize=11, color="white", zorder=4)
    if opener is not None:
        a.annotate("open a slot here", xy=(opener-0.5, -0.05), xytext=(opener-0.5, -1.15), ha="center", fontsize=9.5,
                   color=NEW, arrowprops=dict(arrowstyle="->", color=NEW, lw=1.4))
    a.set_title(title, fontsize=11, color=INK)
    a.set_xlim(-0.7, 6.7); a.set_ylim(-1.5, 3.5); a.set_aspect("equal"); a.axis("off")
fig, ax = plt.subplots(2, 3, figsize=(14, 8.2), gridspec_kw={"width_ratios": [0.8, 1.3, 1.3]})
for row, p in enumerate([1, 2]):
    f, s, g = find(p); print("p =", p, "line", f, "slot", s)
    a = ax[row][0]
    for u, w in E: a.plot([pos[u][0], pos[w][0]], [pos[u][1], pos[w][1]], color=INK, lw=1.6, zorder=1)
    for x, (px, py) in pos.items():
        col = HUB if x == hub else P if x == p else "white"
        a.scatter([px], [py], s=560, color=col, edgecolor=INK, lw=1.5, zorder=2)
        a.text(px, py, str(f[x]), ha="center", va="center", fontsize=12, color="white" if x in (hub, p) else INK, zorder=3)
    px, py = pos[p]
    a.plot([px, px-0.75], [py, py-0.75], color=NEW, lw=1.8, ls="--", zorder=1)
    a.scatter([px-0.75], [py-0.75], s=380, color="white", edgecolor=NEW, lw=1.8, ls="--", zorder=2)
    a.text(px-0.75, py-0.75, "?", ha="center", va="center", fontsize=12, color=NEW, zorder=3)
    a.text(-2.5, 0.55, "orange: the root, on 0\nblue: the chosen inner node\ngreen: the leaf we want to add", fontsize=9, color=INK, va="bottom")
    a.set_title(f"Choice {row+1}: add a leaf at the blue node", fontsize=11, color=INK)
    a.set_xlim(-2.6, 1.8); a.set_ylim(-2.7, 1.5); a.axis("off")
    line(ax[row][1], f, E, n-1, "A numbering that is ready: arcs 1, 2, 3, 4, 5", p, opener=s)
    line(ax[row][2], g, E, n, "Slot opened, leaf added: arcs 1, 2, 3, 4, 5, 6", p, newslot=s, newedge=(g[p], s))
fig.suptitle("Statement R: for any inner node, some graceful numbering (root on 0) is ready to take a new leaf there",
             fontsize=13, color=INK, y=0.995)
fig.tight_layout()
fig.savefig("figures/r_example.png", dpi=150, bbox_inches="tight", facecolor="white")
