"""figures/closest_rival.png.  python3 src/figs/closest_rival.py <dir with l9 (list3 9) and d17 (list3 17, lines with legs 0 0 or 1 1)>"""
import sys, os
from collections import Counter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, os.path.join(R, "src/shiftorder/rival"))
from cherry_keys import attach
d = sys.argv[1]; B, O, G, K = "#2166ac", "#d9730d", "#222222", "#1b9e77"
def read(f, n):
    for l in open(f"{d}/{f}"):
        v = list(map(int, l.split()))
        if v[1] <= 1: yield v[1] == 1, [(x, x + n - 1 - i) for i, x in enumerate(v[3:])]
def walk(X, isD):  # (end piece: three numbers, middle second), rest from w on
    g = {}
    for a, b in X: g.setdefault(a, []).append(b); g.setdefault(b, []).append(a)
    w = next(iter(attach(X, isD)))
    if isD: c = [v for v in g if len(g[v]) == 3][0]; l = [x for x in g[c] if x != w]; e = (l[0], c, l[1]); p = c
    else:
        e = [v for v in g if len(g[v]) == 1][0]; c = g[e][0]; h = [x for x in g[c] if x != e][0]; w = [x for x in g[h] if x != c][0]; e = (e, c, h); p = h
    r = [w]
    while True:
        q = [x for x in g[r[-1]] if x != p]
        if not q: return e, r
        p = r[-1]; r.append(q[0])
n = 9; ex = {0: [], 1: []}
for isD, X in read("l9", n): ex[isD].append((X, *walk(X, isD)))
pick = [(a, b) for a in ex[0] for b in ex[1] if a[2] == b[2] and set(a[1]) == set(b[1])]; (p, q) = pick[0]
fig = plt.figure(figsize=(13, 11)); gs = fig.add_gridspec(3, 2, height_ratios=[.8, 1.1, 1.8], hspace=.28, wspace=.2)
for k, (X, e, r) in enumerate((p, q)):
    assert sorted(b - a for a, b in X) == list(range(1, n))
    P = {v: (3 + i, 0) for i, v in enumerate(r)}
    if k: P[e[1]] = (2, 0); P[e[0]] = (1.2, .8); P[e[2]] = (1.2, -.8)
    else: P[e[2]] = (2, 0); P[e[1]] = (1, 0); P[e[0]] = (0, 0)
    col = lambda a, b: O if a in e and b in e else G if a in e or b in e else B
    ax = fig.add_subplot(gs[0, k])
    for a, b in X: ax.plot(*zip(P[a], P[b]), color=col(a, b), lw=2.6, ls="-", zorder=1)
    for v in range(n): ax.scatter(*P[v], s=340, color=K if v == r[0] else O if v in e else B, zorder=2); ax.text(*P[v], v, color="w", ha="center", va="center", weight="bold", fontsize=12)
    ax.text(3, .5, "w", color=K, fontsize=14, ha="center", weight="bold"); ax.set_xlim(-.5, 8.6); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(("Path: the rest hangs at an END of the orange piece", "End leaf moved one in: the rest hangs at its MIDDLE")[k], fontsize=12.5)
    ax = fig.add_subplot(gs[1, k])
    for a, b in X: l = b - a; ax.add_patch(Arc(((a + b) / 2, 0), l, l * .75, theta1=0, theta2=180, color=col(a, b), lw=2))
    for v in range(n): ax.scatter(v, 0, s=280, color=K if v == r[0] else O if v in e else B, zorder=3); ax.text(v, 0, v, color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(-.5, 8.6); ax.set_ylim(-.5, 3.3); ax.axis("off")
    print(k, e, r)
a, b = Counter(), Counter(); N = 17
for isD, X in read("d17", N):
    for w in attach(X, isD): (b if isD else a)[w] += 2 if isD else 1
x = list(range((N + 1) // 2)); assert all(a[i] <= b[i] for i in x)
ax = fig.add_subplot(gs[2, 0]); ax.bar([i - .2 for i in x], [a[i] / 1000 for i in x], .4, color=B, label="path"); ax.bar([i + .2 for i in x], [b[i] / 1000 for i in x], .4, color=O, label="end leaf moved one in")
ax.set_xlabel("number w on the green node (16 − w gives the same)", fontsize=11); ax.set_ylabel("graceful labellings, thousands", fontsize=11); ax.set_title("17 nodes: the rival leads for every w", fontsize=12); ax.legend(frameon=False, fontsize=10.5)
# python3 slides.py, and the run recorded in notes/closest_rival.md
n_ = list(range(7, 15)); one = [3.00, 4.90, 4.97, 5.81, 6.80, 8.77, 9.65, 10.26]; two = [4.25, 9.00, 8.50, 9.41, 12.36, 18.17, 20.84, 21.33]; three = [4.25, 11.4, 10.47, 11.59, 16.26, 25.36, 31.07]
ax = fig.add_subplot(gs[2, 1])
for y, c, t in ((three, "#7b3294", "within three slides (to 13 nodes)"), (two, O, "within two slides"), (one, K, "within one slide")): ax.plot(n_[:len(y)], y, "o-", color=c, label=t, lw=1.8)
ax.plot(n_, [(m - 2) * (m - 3) / 6 for m in n_], "--", color=G, label="needed for the average\nthree-legged tree to match the path"); ax.legend(frameon=False, fontsize=10.5)
ax.set_ylim(0, 44); ax.set_xlabel("nodes", fontsize=11); ax.set_ylabel("three-legged labellings reached, per path labelling", fontsize=11); ax.set_title("Sliding one arc at a time from the path", fontsize=12)
for ax in fig.axes[-2:]:
    for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.savefig(os.path.join(R, "figures/closest_rival.png"), dpi=110, bbox_inches="tight")
