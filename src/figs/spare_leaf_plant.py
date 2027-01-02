"""figures/spare_leaf_plant.png.  python3 -B src/figs/spare_leaf_plant.py   (labellings are checked and the two tables are counted here)"""
import os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.dont_write_bytecode = True
O, B, K, G = "#d9730d", "#2166ac", "#222222", "#8a8a8a"
# T: root v (node 0), x (1) with leaves 2..5, leaves 6, 7 of the root; 8 = spare leaf.  Planted: 8 = spare leaf, 9 = new root
par = [-1, 0, 1, 1, 1, 1, 0, 0, 0]; f = [0, 8, 1, 7, 3, 5, 2, 4, 6]
par2 = [9, 0, 1, 1, 1, 1, 0, 0, 9, -1]; g = [8, 1, 7, 2, 6, 3, 5, 4, 9, 0]
for P, h in ((par, f), (par2, g)): assert sorted(h) == list(range(len(h))) and sorted(abs(h[i]-h[q]) for i, q in enumerate(P) if q >= 0) == list(range(1, len(h)))
xy = {0: (0, 0), 1: (1.2, 0), 2: (2.2, 1.2), 3: (2.5, .4), 4: (2.5, -.4), 5: (2.2, -1.2), 6: (.2, 1.2), 7: (.2, -1.2), 8: (-1.1, .9), 9: (-1.1, 0)}
col = {0: K, 1: O, 2: O, 3: O, 4: O, 5: O, 6: B, 7: B, 8: G, 9: K}
def tree(ax, P, h, t):
    for i, q in enumerate(P):
        if q >= 0: ax.plot(*zip(xy[i], xy[q]), color=G if i == 8 or q == 9 else col[i], lw=2.6, zorder=1)
    for i, x in enumerate(h): ax.scatter(*xy[i], s=360, color=col[i], zorder=2); ax.text(*xy[i], x, color="w", ha="center", va="center", weight="bold", fontsize=12)
    ax.set_xlim(-1.7, 3); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=12)
def dia(ax, P, h):
    for i, q in enumerate(P):
        if q >= 0: a, b = sorted((h[i], h[q])); ax.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.75, theta1=0, theta2=180, color=G if i == 8 or q == 9 else col[i], lw=2))
    for i, x in enumerate(h): ax.scatter(x, 0, s=270, color=col[i], zorder=3); ax.text(x, 0, x, color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(-.6, 9.6); ax.set_ylim(-.5, 3.7); ax.axis("off")
def count(P):
    n = len(P); num = [0]*n; N = [[0]*(n+1) for _ in range(n+1)]
    def rec(i, V, Q):
        if i == n: N[(set(range(1, n+1))-V).pop()][(set(range(1, n+1))-Q).pop()] += 1; return
        for v in range(1, n+1):
            d = abs(v-num[P[i]])
            if v not in V and d not in Q: num[i] = v; rec(i+1, V | {v}, Q | {d})
    rec(1, set(), set()); return N
def table(ax, P, t):
    N = count(P); n = len(P); L = sum(N[a][a] for a in range(1, n+1)); pl = N[n][n]+sum(N[n+1-b][b] for b in range(1, n+1))
    for a in range(1, n+1):
        for b in range(1, n+1):
            ax.add_patch(Rectangle((b-.5, a-.5), 1, 1, fc="#fff" if not N[a][b] else "#eee", ec="#bbb", lw=.8)); ax.text(b, a, N[a][b] or "·", ha="center", va="center", fontsize=11)
            if a == b: ax.add_patch(Rectangle((b-.45, a-.45), .9, .9, fc="none", ec=B, lw=2))
            if a+b == n+1 or a == b == n: ax.add_patch(Rectangle((b-.36, a-.36), .72, .72, fc="none", ec=O, lw=2))
    ax.set_xlim(.4, n+.6); ax.set_ylim(n+.6, .4); ax.set_aspect("equal"); ax.set_xticks(range(1, n+1)); ax.set_yticks(range(1, n+1)); ax.tick_params(length=0)
    ax.set_xlabel("length left out", fontsize=11); ax.set_ylabel("number left out", fontsize=11); [s.set_visible(False) for s in ax.spines.values()]
    ax.set_title(f"{t}\nT with a spare leaf: blue, sum {L}.   T planted: orange, sum {pl}", fontsize=11.5); print(t, L, pl)
    w = ax.inset_axes([1.03, .1, .42, .8]); return w
def small(w, P, pos):
    for i, q in enumerate(P):
        if q >= 0: w.plot(*zip(pos[i], pos[q]), color=K, lw=2, zorder=1)
    for i, p in enumerate(pos): w.scatter(*p, s=90, color=K if i == 0 else O, zorder=2)
    w.set_xlim(-.5, 2.5); w.set_ylim(-.5, 4); w.axis("off")
fig = plt.figure(figsize=(13.5, 13.5)); gs = fig.add_gridspec(3, 2, height_ratios=[1, 1, 1.5], hspace=.22, wspace=.35)
tree(fig.add_subplot(gs[0, 0]), par, f, "T with a spare leaf (grey), 0 on the root.\nThe leaves of 8 come in pairs with sum 8: 1+7, 3+5")
tree(fig.add_subplot(gs[0, 1]), par2, g, "T planted: 0 on the new root, spare leaf on top.\nMeasured down from 8, the orange star is on 7 with pairs 1+6, 2+5")
dia(fig.add_subplot(gs[1, 0]), par, f); dia(fig.add_subplot(gs[1, 1]), par2, g)
P1 = [-1, 0, 1, 2, 2, 1]; P2 = [-1, 0, 1, 2, 3, 3]
small(table(fig.add_subplot(gs[2, 0]), P1, "every orange node has an odd number of neighbours"), P1, [(1, 0), (1, 1), (.4, 2), (0, 3), (.8, 3), (1.6, 2)])
small(table(fig.add_subplot(gs[2, 1]), P2, "one node has two neighbours"), P2, [(1, 0), (1, 1), (1, 2), (1, 3), (.5, 3.8), (1.5, 3.8)])
fig.savefig(os.path.join(R, "figures/spare_leaf_plant.png"), dpi=100, bbox_inches="tight")
