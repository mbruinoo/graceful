"""figures/path_fewest.png: the path, the second-lowest tree and the star on 12 nodes with one graceful
labelling each as a linear diagram; how far above the path the next tree is; and the leg-splitting statement.
Numbers from src/shiftorder (kill.py, near.py, spiders.py).  python3 src/figs/path_fewest.py"""
from math import factorial
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc

INK, BLUE, ORANGE, GREY = "#222222", "#1f5fa8", "#d9791a", "#999999"

def spider(legs):
    E, P, k = [], {0: (0.0, 0.0)}, 1
    dirs = {2: [(-1, 0), (1, 0)], 3: [(-1, 0), (1, 0), (0, 1)]}.get(len(legs))
    for i, L in enumerate(legs):
        p = 0
        for s in range(1, L + 1):
            E.append((p, k)); P[k] = (dirs[i][0] * s, dirs[i][1] * s); p = k; k += 1
    return E, P

def labelling(n, E):
    nb = {v: [a + b - v for a, b in E if v in (a, b)] for v in range(n)}
    order = [0]; par = {}
    for v in order:
        for u in nb[v]:
            if u != par.get(v):
                par[u] = v; order.append(u)
    lab = {}
    def rec(i, used, lens):
        if i == n:
            return True
        v = order[i]
        for x in range(n):
            l = abs(x - lab[par[v]]) if i else 0
            if x in used or (i and l in lens):
                continue
            lab[v] = x
            if rec(i + 1, used | {x}, lens | {l}):
                return True
        return False
    assert rec(0, set(), set())
    assert sorted(abs(lab[a] - lab[b]) for a, b in E) == list(range(1, n))
    return lab

def arcs(ax, n, E, lab):
    ax.plot([-.4, n - .6], [0, 0], color=GREY, lw=1)
    for a, b in E:
        x, y = sorted((lab[a], lab[b]))
        ax.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .8, theta1=0, theta2=180, color=INK, lw=1.4))
    for i in range(n):
        ax.scatter(i, 0, s=60, color=BLUE, zorder=3); ax.text(i, -.75, str(i), ha="center", va="center", fontsize=8)
    ax.set_xlim(-.6, n - .4); ax.set_ylim(-1.4, n * .42); ax.axis("off")

def tree(ax, E, P, lab, star=False):
    for a, b in E:
        ax.plot(*zip(P[a], P[b]), color=INK, lw=2, zorder=1)
    for v, (x, y) in P.items():
        ax.scatter(x, y, s=230, color="white", edgecolors=BLUE, linewidths=1.8, zorder=2)
        ax.text(x, y, str(lab[v]), ha="center", va="center", fontsize=8.5, zorder=3)
    ax.set_aspect("equal"); ax.axis("off")

fig = plt.figure(figsize=(15, 11), dpi=120)
gs = fig.add_gridspec(3, 3, height_ratios=[1.15, 1, 1.5], hspace=.25, wspace=.12)
n = 12
E1 = [(i, i + 1) for i in range(11)]
P1 = {i: ((i if i < 6 else 11 - i) * 1.2, 0 if i < 6 else -1.4) for i in range(12)}
E2, P2 = spider((9, 1, 1))
P2 = {0: (0, 0)}
for k in range(1, 10):
    P2[k] = (k * 1.1, 0) if k <= 5 else ((10 - k) * 1.1, -1.4)
P2[10], P2[11] = (-.9, .7), (-.9, -.7)
import math
E3 = [(0, i) for i in range(1, 12)]
P3 = {0: (0, 0)}
for i in range(1, 12):
    P3[i] = (2.6 * math.cos(2 * math.pi * i / 11), 2.6 * math.sin(2 * math.pi * i / 11))
cases = [("path: 1,328 graceful labellings (the fewest)", E1, P1), ("next: end leaf moved one in: 2,040", E2, P2),
         ("star: %s (the most symmetric)" % format(2 * factorial(11), ","), E3, P3)]
for j, (title, E, P) in enumerate(cases):
    lab = labelling(n, E)
    a = fig.add_subplot(gs[0, j]); tree(a, E, P, lab); a.set_title(title, fontsize=12.5, fontweight="bold", pad=10); a.margins(.14, .22)
    arcs(fig.add_subplot(gs[1, j]), n, E, lab)
a = fig.add_subplot(gs[2, :2])
ex = {7: 36 / 32, 8: 64 / 40, 9: 152 / 120, 10: 384 / 296, 11: 960 / 648, 12: 2040 / 1328, 13: 5424 / 3200, 14: 13764 / 9912, 15: 37440 / 25592}
a.axhline(1, color=INK, lw=2); a.text(7, .93, "the path", fontsize=11)
a.plot(list(ex), list(ex.values()), "o-", color=BLUE, ms=8, label="second-lowest of all trees (7 to 15 nodes)")
a.plot([16, 17, 18], [1.801, 2.003, 1.607], "D", color=ORANGE, ms=8, label="lowest near-path tree tried (16 to 18 nodes; not all trees)")
for k, v in ex.items():
    a.text(k, v + .06, "%.2f" % v, ha="center", fontsize=9)
a.set_ylim(.8, 2.35); a.set_xticks(range(7, 19)); a.set_xlabel("number of nodes")
a.set_ylabel("count divided by the path's count"); a.legend(frameon=False, fontsize=10, loc="upper left")
a.set_title("No tree below the path: all trees of 7 to 17 nodes (Observation)", fontsize=12.5)
for s in ("top", "right"):
    a.spines[s].set_visible(False)
sub = gs[2, 2].subgridspec(2, 1)
for j, (legs, N, t) in enumerate([((4, 2), 32, "path of 7 nodes: 32"), ((1, 2, 3), 36, "cut one leg in two at the black node: 36")]):
    a = fig.add_subplot(sub[j])
    E, P = spider(legs)
    if j == 1:
        E, P = spider((3, 2, 1))
        P = {0: (0, 0), 1: (-1, 0), 2: (-2, 0), 3: (-3, 0), 4: (1, 0), 5: (2, 0), 6: (0, 1)}
    else:
        E, P = [(i, i + 1) for i in range(6)], {i: (i - 3, 0) for i in range(7)}
    centre = 3 if j == 0 else 0
    for u, v in E:
        moved = (j == 0 and max(u, v) == 6) or (j == 1 and max(u, v) == 6)
        a.plot(*zip(P[u], P[v]), color=ORANGE if moved else INK, lw=2.5, zorder=1)
    for v, (x, y) in P.items():
        a.scatter(x, y, s=170, color=INK if v == centre else (ORANGE if v == 6 else "white"), edgecolors=INK, zorder=2)
    a.set_title(t, fontsize=11.5); a.set_xlim(-3.5, 3.5); a.set_ylim(-.5, 1.4); a.set_aspect("equal"); a.axis("off")
fig.text(.80, .065, "Spiders to 16 nodes: cutting a leg in two\nnever lowered the count (Observation).", ha="center", fontsize=11)
fig.suptitle("12 nodes on top: each tree with one of its graceful labellings, and that labelling's linear diagram", fontsize=13.5, y=.95)
fig.savefig("figures/path_fewest.png", bbox_inches="tight")
