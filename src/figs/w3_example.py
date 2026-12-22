#!/usr/bin/env python3
"""Draws figures/w3_example.png: candidate W3 (README, ledger row 151) on one small tree.
Usage: python3 src/figs/w3_example.py
Finds by brute force a graceful line of the tree with the hub on slot 0 and a leaf, not on the root,
that comes off alone (delete it, close the gap, still graceful), then draws tree, line and smaller line."""
import itertools, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

# tree: hub v=0 with three neighbours a=1, b=2, c=3; a-4, 4-5 (a leg of 3), b-6 (a leg of 2); c is a leaf on the hub
E = [(0,1),(0,2),(0,3),(1,4),(4,5),(2,6)]
n = 7; hub = 0
deg = [sum(1 for e in E if x in e) for x in range(n)]
def graceful(f, edges, m):
    return sorted(abs(f[a]-f[b]) for a,b in edges) == list(range(1, m))
best = None
for perm in itertools.permutations(range(1, n)):
    f = [0]*n
    for node, lab in zip([x for x in range(n) if x != hub], perm): f[node] = lab
    if not graceful(f, E, n): continue
    for y in range(n):
        if deg[y] != 1 or (hub, y) in E or (y, hub) in E: continue
        g = {x: f[x] - (f[x] > f[y]) for x in range(n) if x != y}
        E2 = [e for e in E if y not in e]
        if sorted(abs(g[a]-g[b]) for a,b in E2) == list(range(1, n-1)):
            best = (f, y, g, E2); break
    if best: break
f, y, g, E2 = best
print("line:", f, "leaf that comes off:", y, "smaller line:", g)

INK, HUB, LEAF, GREY = "#1f2933", "#c2410c", "#0f766e", "#9aa5b1"
fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.4), gridspec_kw={"width_ratios": [1, 1.5, 1.35]})
pos = {0:(0,0), 1:(-1.1,-1), 4:(-1.1,-2), 5:(-1.1,-3), 2:(0,-1), 6:(0,-2), 3:(1.1,-1)}
a = ax[0]
for u, w in E:
    a.plot([pos[u][0], pos[w][0]], [pos[u][1], pos[w][1]], color=INK, lw=1.6, zorder=1)
for x, (px, py) in pos.items():
    col = HUB if x == hub else LEAF if x == y else "white"
    a.scatter([px], [py], s=620, color=col, edgecolor=INK, lw=1.6, zorder=2)
    a.text(px, py, str(f[x]), ha="center", va="center", fontsize=13,
           color="white" if x in (hub, y) else INK, zorder=3)
a.text(0.42, 0.12, "root: the node numbered 0\n(a branch node: 3 neighbours)", color=HUB, fontsize=10, va="bottom")
a.text(pos[y][0]+0.3, pos[y][1], "a leaf,\nnot on the root", color=LEAF, fontsize=10, va="center")
a.set_title("The tree, numbered 0 to 6", fontsize=12, color=INK)
a.set_xlim(-2, 2.6); a.set_ylim(-3.6, 1.0); a.axis("off")

def line(a, lab, edges, top, mark, title):
    a.plot([-0.4, top+0.4], [0, 0], color=GREY, lw=1)
    for u, w in edges:
        lo, hi = sorted((lab[u], lab[w])); d = hi - lo
        a.add_patch(Arc(((lo+hi)/2, 0), d, d*0.9, theta1=0, theta2=180, color=INK, lw=1.6))
        a.text((lo+hi)/2, d*0.45+0.08, str(d), ha="center", va="bottom", fontsize=11, color=INK)
    for x, s in lab.items():
        col = HUB if x == hub else LEAF if x == mark else "white"
        a.scatter([s], [0], s=420, color=col, edgecolor=INK, lw=1.6, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=12,
               color="white" if x in (hub, mark) else INK, zorder=4)
    a.set_title(title, fontsize=12, color=INK)
    a.set_xlim(-0.7, 6.7); a.set_ylim(-0.9, 3.4); a.set_aspect("equal"); a.axis("off")

line(ax[1], {x: f[x] for x in range(n)}, E, n-1, y,
     "Same tree on a line: one arc per edge,\narc lengths 1, 2, 3, 4, 5, 6, each once")
line(ax[2], g, E2, n-2, None,
     "Take the green leaf off, close the gap:\narc lengths 1, 2, 3, 4, 5, each once")
ax[1].text(3, -0.75, "graceful = every arc length appears exactly once", ha="center", fontsize=10, color=INK)
ax[2].text(2.5, -0.75, "still graceful: the leaf \"comes off alone\"", ha="center", fontsize=10, color=LEAF)
fig.suptitle("Candidate W3: with any node of 3 or more neighbours as root on 0, some numbering lets a leaf come off alone",
             fontsize=12.5, color=INK, y=1.0)
fig.tight_layout()
fig.savefig("figures/w3_example.png", dpi=160, bbox_inches="tight", facecolor="white")
