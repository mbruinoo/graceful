#!/usr/bin/env python3
"""Draws the glossary pictures in figures/gloss_*.png used by GLOSSARY.md.
Usage: python3 src/figs/glossary.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyBboxPatch
INK, ROOT, BR, LEAF, GREY, A1, A2, A3 = "#1f2933", "#c2410c", "#1d4ed8", "#0f766e", "#9aa5b1", "#fde68a", "#bfdbfe", "#bbf7d0"
# one tree for the shape words: root r; arm A a bare leg of 3; arm B with a second branch node; arm C a small caterpillar
pos = {"r":(0,0), "a1":(-2.2,-1), "a2":(-2.2,-2), "a3":(-2.2,-3),
       "b1":(0,-1), "b2":(-0.6,-2), "b3":(0.6,-2),
       "c1":(2.4,-1), "c2":(2.4,-2), "c3":(1.7,-3), "c4":(3.1,-3), "c5":(3.3,-1.6)}
E = [("r","a1"),("a1","a2"),("a2","a3"),("r","b1"),("b1","b2"),("b1","b3"),("r","c1"),("c1","c2"),("c2","c3"),("c2","c4"),("c1","c5")]
deg = {x: sum(1 for e in E if x in e) for x in pos}
def tree(a, fill, ring=None, bold=()):
    for u, w in E:
        a.plot([pos[u][0], pos[w][0]], [pos[u][1], pos[w][1]], color=INK, lw=3.2 if (u, w) in bold else 1.6, zorder=1)
    for x, (px, py) in pos.items():
        a.scatter([px], [py], s=430, color=fill(x), edgecolor=(ring(x) if ring else INK), lw=2.6 if ring and ring(x) != INK else 1.5, zorder=2)
    a.set_xlim(-3.6, 4.6); a.set_ylim(-3.8, 1.1); a.set_aspect("equal"); a.axis("off")
def save(fig, name):
    fig.tight_layout(); fig.savefig(f"figures/gloss_{name}.png", dpi=150, bbox_inches="tight", facecolor="white"); plt.close(fig)

# 1. root, branch node, leaf, inner node
fig, a = plt.subplots(figsize=(8.2, 5.2))
tree(a, lambda x: ROOT if x == "r" else LEAF if deg[x] == 1 else "white", lambda x: BR if deg[x] >= 3 else INK)
a.text(0.35, 0.25, "root: the node we choose\nto number 0", color=ROOT, fontsize=10.5, va="bottom")
a.text(-3.5, 0.75, "blue ring = branch node (3 or more neighbours);\nhere the root, and three other nodes", color=BR, fontsize=10.5)
a.text(-3.5, -3.75, "green = leaf (1 neighbour)      white = inner node (not a leaf, not the root)", color=INK, fontsize=10.5)
a.set_title("Root, branch node, leaf, inner node", fontsize=13, color=INK)
save(fig, "root_branch_node")

# 2. arm, branch, leg
fig, a = plt.subplots(figsize=(8.2, 5.2))
for (x0, y0, w, h, col) in [(-2.75, -3.5, 1.1, 3.0, A1), (-1.05, -2.5, 2.1, 2.0, A2), (1.25, -3.5, 2.55, 3.0, A3)]:
    a.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.05,rounding_size=0.25", fc=col, ec="none", zorder=0))
tree(a, lambda x: ROOT if x == "r" else "white")
a.text(-2.2, -3.75, "limb 1: a leg\n(a bare path)", ha="center", va="top", fontsize=10.5, color=INK)
a.text(0, -2.75, "limb 2: an arm", ha="center", va="top", fontsize=10.5, color=INK)
a.text(2.5, -3.75, "limb 3: an arm", ha="center", va="top", fontsize=10.5, color=INK)
a.annotate("a branch: this node and\neverything hanging below it", xy=(2.55, -2.0), xytext=(3.2, -0.2), fontsize=10, color=INK,
           arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
a.text(-3.5, 0.75, "limb = a branch at the root.  leg = a bare one (a plain path).  arm = one that is not bare.", fontsize=10.5, color=INK)
a.set_ylim(-4.6, 1.1)
a.set_title("Limb, branch, leg", fontsize=13, color=INK)
save(fig, "limb_branch_leg")

# 3. spine, caterpillar
fig, a = plt.subplots(figsize=(8.6, 3.4))
sp = [(i*1.4, 0) for i in range(6)]
hang = {1: 1, 2: 2, 4: 1}
a.plot([p[0] for p in sp], [0]*6, color=INK, lw=3.4, zorder=1)
for i, (x, y) in enumerate(sp):
    k = hang.get(i, 0)
    for j in range(k):
        lx = x + (j - (k-1)/2)*0.7
        a.plot([x, lx], [0, -1], color=INK, lw=1.5, zorder=1)
        a.scatter([lx], [-1], s=330, color=LEAF, edgecolor=INK, lw=1.4, zorder=2)
    a.scatter([x], [0], s=430, color="white", edgecolor=INK, lw=1.6, zorder=2)
a.text(3.5, 0.45, "spine: the path taken as the backbone (thick)", ha="center", fontsize=10.5, color=INK)
a.text(3.5, -1.75, "caterpillar: every other node is a leaf hanging directly on the spine", ha="center", fontsize=10.5, color=INK)
a.set_xlim(-0.8, 7.8); a.set_ylim(-2.1, 0.9); a.set_aspect("equal"); a.axis("off")
a.set_title("Spine and caterpillar", fontsize=13, color=INK)
save(fig, "spine_caterpillar")

# 4. throat
fig, a = plt.subplots(figsize=(7.6, 4.0))
arcs = [(0,5),(1,5),(1,4),(2,4),(2,3)]
a.plot([-0.4, 5.4], [0, 0], color=GREY, lw=1)
for lo, hi in arcs:
    d = hi - lo
    a.add_patch(Arc(((lo+hi)/2, 0), d, d*0.9, theta1=0, theta2=180, color=INK, lw=1.6))
    a.text((lo+hi)/2, d*0.45+0.06, str(d), ha="center", va="bottom", fontsize=10, color=INK)
for s in range(6):
    a.scatter([s], [0], s=400, color="white", edgecolor=INK, lw=1.5, zorder=3); a.text(s, 0, str(s), ha="center", va="center", fontsize=11, zorder=4)
a.plot([2.5, 2.5], [-0.7, 2.6], color=LEAF, lw=1.6, ls=":")
a.text(2.5, -0.95, "the throat: a gap between two slots\nthat every arc passes over", ha="center", va="top", fontsize=10.5, color=LEAF)
a.set_xlim(-0.7, 5.7); a.set_ylim(-1.8, 2.9); a.set_aspect("equal"); a.axis("off")
a.set_title("Throat (here on a path of 6 nodes, numbered 0 5 1 4 2 3 along the path)", fontsize=12, color=INK)
save(fig, "throat")
