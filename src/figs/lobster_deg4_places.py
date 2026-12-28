"""src/lobster/DEG4.md section 6: forced numbers of the last spine node.  All alpha-labellings of two small trees are listed by brute force; the numbers the node takes are compared with the rule.
usage: python3 src/figs/lobster_deg4_places.py   Output: figures/lobster_deg4_places.png"""
import itertools, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, Y, GY, R, G = "#2a6fb0", "#e0a11b", "#9a9a9a", "#d1495b", "#2e8b57"
def labellings(E, n, side):                       # side[v] = 0: the colour of v0, on 0..k-1; the other colour above it
    A = [v for v in range(n) if side[v] == 0]; Z = [v for v in range(n) if side[v]]; k = len(A)
    for p in itertools.permutations(range(k)):
        for q in itertools.permutations(range(k, n)):
            f = dict(zip(A, p)); f.update(zip(Z, q))
            if len({f[a] - f[b] if side[a] else f[b] - f[a] for a, b in E}) == n - 1: yield f
def tree_ax(ax, E, xy, side, v0, t):
    for a, b in E: ax.plot(*zip(xy[a], xy[b]), color=GY, lw=1.8, zorder=1)
    ax.plot([xy[v0][0], xy[v0][0] + .9], [xy[v0][1]] * 2, color=GY, lw=1.8, ls=":", zorder=1)
    for v, p in enumerate(xy): ax.plot(*p, "o", ms=13, color=Y if side[v] else B, zorder=2)
    ax.plot(*xy[v0], "o", ms=20, mfc="none", mec=R, mew=2); ax.set_title(t, fontsize=12); ax.set_aspect("equal"); ax.axis("off"); ax.set_ylim(-2.3, 1.6)
def line_ax(ax, E, n, side, f, v0, ok, t):
    k = side.count(0)
    for a, b in E:
        p, q = sorted((f[a], f[b])); ax.add_patch(Arc(((p + q) / 2, 0), q - p, q - p, theta1=0, theta2=180, color=GY, lw=1.8))
        ax.text((p + q) / 2, (q - p) / 2, q - p, ha="center", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=.8))
    for v in range(n): ax.plot(f[v], 0, "o", ms=20, color=Y if side[v] else B, zorder=3); ax.text(f[v], 0, f[v], color="white", ha="center", va="center", fontsize=10, weight="bold", zorder=4)
    ax.plot(f[v0], 0, "o", ms=27, mfc="none", mec=R, mew=2, zorder=5)
    for x in range(k): ax.text(x, -.75, "yes" if x in ok else "never", ha="center", fontsize=10, color=G if x in ok else R)
    ax.set_title(t, fontsize=12); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-.8, n - .2); ax.set_ylim(-1.1, n / 2 + .1)
fig, ax = plt.subplots(2, 2, figsize=(12, 7.6), gridspec_kw=dict(width_ratios=[1, 1.3]))
# word e a (cap 0, bare node 1, node 2 with a path of 2 nodes 3, 4): one branched node so far, so odd
E = [(0,1),(1,2),(2,3),(3,4)]; side = [0,1,0,1,0]; L = list(labellings(E, 5, side)); ok = {f[2] for f in L}; assert ok == {1}; print("e a:", len(L), "labellings, numbers", ok)
tree_ax(ax[0,0], E, [(0,0),(1,0),(2,0),(2,-1),(2,-2)], side, 2, "bare, then a path of 2 nodes: one branched node so far")
line_ax(ax[0,1], E, 5, side, L[0], 2, ok, "the ringed node takes only an odd number of 0, 1, 2")
# word 0 0 (cap 0, node 1 with leaves 2 3, node 4 with leaves 5 6): every node gets 1 or 4 edges, so a multiple of 3
E = [(0,1),(1,2),(1,3),(1,4),(4,5),(4,6)]; side = [0,1,0,0,0,1,1]; L = list(labellings(E, 7, side)); ok = {f[4] for f in L}; assert ok == {0, 3}; print("0 0:", len(L), "labellings, numbers", ok)
tree_ax(ax[1,0], E, [(0,0),(1,0),(1,1),(1,-1),(2,0),(2,1),(2,-1)], side, 4, "every node has 1 or 4 edges once the dotted edge is drawn")
line_ax(ax[1,1], E, 7, side, next(f for f in L if f[4] == 3), 4, ok, "the ringed node takes only a multiple of 3 of 0, 1, 2, 3")
fig.tight_layout(); fig.savefig("figures/lobster_deg4_places.png", dpi=120, facecolor="white")
