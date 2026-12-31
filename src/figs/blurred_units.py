"""figures/blurred_units.png: a tree of 17 nodes, cut into 4 chunks of 4, paired into 2 balanced units,
numbered from both ends (CONSTANT.md sections 1-2)."""
import sys, random, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "blurred"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from chunks import tree
from units import units, layout

n, s = 17, 4
for seed in range(10000):
    rng = random.Random(seed); par = tree(n, 3, "random", rng)
    parts, U, left = units(par, s)
    if len(U) == 2 and len(left) == 1: break
f = layout(n, s, U, left)
chunk = {u: c for c, ch in enumerate(parts) for u in ch}; chunk.update({u: 4 for u in left})
slot = {u: a for a, U_ in enumerate(U) for u in U_[0] + U_[1]}
col = ["#2a78d6", "#eb6834", "#1baf7a", "#4a3aa7", "#999999"]
fig, ax = plt.subplots(figsize=(11, 6))
ax.plot([-0.5, n - 0.5], [0, 0], color="#999", lw=1)
for i in range(1, n):
    u, v = i, par[i]; a, b = sorted((f[u], f[v])); d = b - a
    same = chunk[u] == chunk[v]; c = col[chunk[u]] if same else "#555"
    ax.add_patch(Arc(((a+b)/2, 0), d, d, theta1=0, theta2=180, color=c, lw=2 if same else 1.4, ls="-" if same else "--"))
    ax.text((a+b)/2, d/2 + 0.05, str(d), ha="center", va="bottom", color=c, fontsize=10)
for u in range(n):
    ax.plot(f[u], 0, "o", ms=17, mfc=col[chunk[u]], mec="#222"); ax.text(f[u], 0, str(f[u]), ha="center", va="center", fontsize=9, color="white")
for a, (x0, x1) in enumerate([(0, 3), (4, 7)]):
    for lo, hi in [(x0, x1), (n - 1 - x1, n - 1 - x0)]:
        ax.plot([lo - .3, hi + .3], [-.8, -.8], color="#222", lw=1.5); ax.text((lo+hi)/2, -1.4, f"slot {a}", ha="center", fontsize=10)
ax.set_title("colour = chunk; solid edges stay in their chunk (slot 0: long, slot 1: shorter); dashed = connecting edges; grey node = left over, in the middle", fontsize=11)
ax.set_xlim(-0.8, n - 0.2); ax.set_ylim(-1.8, 8.2); ax.set_aspect("equal"); ax.axis("off")
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/blurred_units.png"), dpi=150, bbox_inches="tight")
