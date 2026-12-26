"""figures/new_trees_middle.png: a lobster of 23 nodes hung by its two spine ends between a tree of 7 nodes and a caterpillar of 17 (Theorem 3 of
notes/proofs/new_trees_B_26dec.md). Needs matplotlib and FIND=path of the compiled notes/proofs/check_new_trees/find.cpp."""
import os, random, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, os.path.join(R, "notes", "proofs", "check_new_trees"))
import check as c
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Arc
w = (1, 2, 1, 0, 2, 1, 1, 0, 2, 1, 1); o = (1, 0, 1, 1, 1, 0, 0, 1, 1, 1) ; assert c.condition_M(w) and c.good(o)
par, sp = c.spell(w); po, so = c.spell(o); n, no = c.size(w), c.size(o); G = c.spine_depth(w, sp[-1])
B = (7, [(0, 6), (0, 5), (6, 2), (3, 0), (2, 4), (2, 1)], [0, 1, 2, 3, 4, 5, 6]); assert c.graceful(*B), B                 # y has the number 3
q = G - 1 - 3; assert q >= 5; pl = c.ask([(par, {sp[0]: 0, sp[-1]: q})])[0]; x = so[4]; pp = c.ask([(po, {x: c.spine_side(po, x) - 1})])[0]
T = c.join(c.tree_of(po, pp), x, c.join(c.tree_of(par, pl), sp[-1], B, 3), sp[0])
N, E, f = T; col = ["#c0392b"] * no + ["#1f5fa8"] * n + ["k"] * 7; pos = {}
for i, s in enumerate(sp): pos[no + s] = (i * 1.25, 0)
for i, s in enumerate(so): pos[s] = (-1.6, (i - 4) * .8)
def hang(par_, spine, off, dx, dy):
    for i, p in enumerate(par_, 1):
        if i not in spine: pos[off + i] = (pos[off + p][0] + dx, pos[off + p][1] + dy)
hang(par, sp, no, 0, .9); hang(po, so, 0, -.9, 0)
X = 10 * 1.25 + 1.5
for v, p in {3: (0, 0), 0: (1, 0), 5: (1, 1), 6: (2, 0), 2: (3, 0), 4: (3, 1), 1: (4, 0)}.items(): pos[no + n + v] = (X + p[0], p[1])
fig, ax = plt.subplots(2, 1, figsize=(15, 13), gridspec_kw={"height_ratios": [5, 6]})
for a, b in E:
    j = col[a] != col[b]; ax[0].plot(*zip(pos[a], pos[b]), color="#d98c00" if j else col[a], lw=4 if j else 1.8, zorder=1)
    l, h = sorted((f[a], f[b])); ax[1].add_patch(Arc(((l + h) / 2, 0), h - l, .85 * (h - l), theta1=0, theta2=180, color="#d98c00" if j else col[a], lw=3 if j else 1.2))
    if j: ax[1].text((l + h) / 2, .425 * (h - l) + .3, f"length {h-l}", ha="center", color="#a86b00", fontsize=11, bbox=dict(fc="w", ec="none", pad=.5))
for v in range(N):
    ax[0].plot(*pos[v], "o", ms=18, color=col[v], zorder=2); ax[0].text(*pos[v], f[v], color="w", ha="center", va="center", fontsize=9, zorder=3)
    ax[1].plot(f[v], 0, "o", ms=13, color=col[v], zorder=3); ax[1].text(f[v], 0, f[v], color="w", ha="center", va="center", fontsize=7.5, zorder=4)
ax[0].set_aspect("equal"); ax[0].axis("off"); ax[0].margins(.04)
ax[0].set_title(f"A lobster of {n} nodes (blue) between a caterpillar of {no} (red) and a tree of 7 (black), joined by two edges (orange)", fontsize=13)
ax[1].set_xlim(-1, N); ax[1].set_ylim(-1, .44 * N); ax[1].set_aspect("equal"); ax[1].axis("off")
ax[1].set_title(f"Its linear diagram: every length 1 to {N-1} occurs once", fontsize=13)
plt.tight_layout(); plt.savefig(os.path.join(R, "figures", "new_trees_middle.png"), dpi=110); print(N, "nodes, graceful:", c.graceful(*T))
