"""figures/path_outside_in.png: the midpoint rule on two real trees with 9 nodes, and what it does to the counts.
python3 src/figs/path_outside_in.py <profile binary> <onebranch binary> <leafbranch binary>   (src/shiftorder/outside_in)"""
import sys, os, subprocess
from itertools import permutations
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
B, O, G = "#2166ac", "#d9730d", "#222222"; n = 9; c = 4
pathE = [(i, i + 1) for i in range(8)]; pathP = {i: (i * 1.0, 0) for i in range(9)}
spE = [(0, 1), (1, 2), (0, 3), (3, 4), (4, 5), (0, 6), (6, 7), (7, 8)]
spP = {0: (4, 0), 1: (4, .9), 2: (4, 1.8), 3: (3, 0), 4: (2, 0), 5: (1, 0), 6: (5, 0), 7: (6, 0), 8: (7, 0)}
def best(E, want0):
    out = None
    for f in permutations(range(n)):
        if want0 is not None and f[want0] != 0: continue
        if len({abs(f[a] - f[b]) for a, b in E}) < 8: continue
        s = sum((f[a] + f[b] - 2 * c) ** 2 for a, b in E)
        if out is None or s > out[0]: out = (s, f)
    return out
fig = plt.figure(figsize=(13, 11.5)); gs = fig.add_gridspec(3, 2, height_ratios=[.85, 1.35, 1.9], hspace=.3, wspace=.18)
for k, (E, P, w0, col, t) in enumerate(((pathE, pathP, None, B, "Path, 9 nodes: of all its graceful labellings,\none with the most spread"), (spE, spP, 0, O, "Three legs, branch node on 0:\none with the most spread"))):
    s, f = best(E, w0); d = [sum(v in e for e in E) for v in range(n)]
    assert 2 * s == n * (n - 1) + sum((d[v] - 2) * (2 * f[v] - n + 1) ** 2 for v in range(n))
    ax = fig.add_subplot(gs[0, k])
    for a, b in E: ax.plot(*zip(P[a], P[b]), color=col, lw=2.4, zorder=1)
    for v in range(n): ax.scatter(*P[v], s=330, color=G, zorder=2); ax.text(*P[v], f[v], color="w", ha="center", va="center", weight="bold", fontsize=12, zorder=3)
    ax.set_xlim(-.6, 8.6); ax.set_ylim(-.5, 2.2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=12.5)
    ax = fig.add_subplot(gs[1, k]); ax.axvline(c, color="#999999", ls="--", lw=1.3)
    for a, b in E:
        u, v = sorted((f[a], f[b])); l = v - u; ax.add_patch(Arc(((u + v) / 2, 0), l, l * .75, theta1=0, theta2=180, color=col, lw=1.8)); ax.scatter((u + v) / 2, l * .375, s=48, color="#c51b7d", zorder=3)
    for x in range(n): ax.scatter(x, 0, s=280, color=G, zorder=3); ax.text(x, 0, x, color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(-.6, 8.6); ax.set_ylim(-.5, 3.3); ax.axis("off"); ax.set_title("arc midpoints (pink) and the centre of the line;\nsum of squared distances %g" % (s / 4), fontsize=11.5)
    print(k, s / 4, f)
ax = fig.add_subplot(gs[2, 0]); N = 22
for b, col, t in ((-1, B, "path"), (0, O, "three legs, branch node on 0")):
    R = [l.split() for l in subprocess.run([sys.argv[1], str(N), str(b)], capture_output=True, text=True, check=True).stdout.splitlines()[1:-1]]
    x = [int(r[0]) for r in R]; ax.plot(x, [float(r[1]) / 4 for r in R], "o", color=col, ms=5, label=t + ": exact average"); ax.plot(x, [float(r[2]) / 4 for r in R], "-", color=col, lw=1.6, label="forecast")
ax.set_xlabel("length of the edge", fontsize=11); ax.set_ylabel("squared distance of midpoint from centre", fontsize=11); ax.legend(frameon=False, fontsize=10); ax.set_title("22 nodes: average over all graceful labellings", fontsize=12)
ax = fig.add_subplot(gs[2, 1]); X = range(9, 23); a, e, m = [], [], []
for q in X:
    a.append(float(subprocess.run([sys.argv[2], str(q)], capture_output=True, text=True, check=True).stdout.split("N(path)")[1].split()[0]))
    o = subprocess.run([sys.argv[3], str(q)], capture_output=True, text=True, check=True).stdout.split("ratio"); e.append(float(o[1].split()[0])); m.append(float(o[2].split()[0]))
for y, col, t in ((a, O, "all three-legged trees, average"), (m, "#1b9e77", "path with a leaf further in, average"), (e, "#7b3294", "path with its end leaf moved one in")): ax.plot(X, y, "o-", color=col, lw=1.8, ms=4.5, label=t)
ax.axhline(1, color=B, lw=1.4, ls="--"); ax.text(9, .87, "path", color=B, fontsize=11, va="top"); ax.set_yscale("log"); ax.set_ylim(.75, 10); ax.set_yticks([1, 2, 4, 8]); ax.set_yticklabels(["1", "2", "4", "8"]); ax.minorticks_off()
ax.set_xlabel("nodes", fontsize=11); ax.set_ylabel("graceful labellings, times the path's", fontsize=11); ax.legend(frameon=False, fontsize=10, loc="upper left"); ax.set_title("More spread, more labellings", fontsize=12)
for ax in fig.axes[-2:]:
    for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.savefig(os.path.join(ROOT, "figures", "path_outside_in.png"), dpi=110, bbox_inches="tight")
