"""figures/longest_lengths.png: the three longest lengths on a path and on a tree with one branch node, and the lead over the path for every j.
python3 src/figs/longest_lengths.py <lead binary>   (src/shiftorder/longest/lead.cpp)"""
import sys, os, subprocess
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, os.path.join(ROOT, "src", "shiftorder"))
from trees import *
C = {8: "#2166ac", 7: "#d9730d", 6: "#1b9e77"}; G = "#a0a0a0"; n = 9
# (edges between positions in the drawing, positions, numbers)
pathE = [(i, i + 1) for i in range(8)]; pathP = {i: (i, 0) for i in range(9)}
pathN = [5, 1, 7, 0, 8, 4, 2, 6, 3]                                                                                   # 1-7 (6), 7-0 (7), 0-8 (8)
treeE = [(i, i + 1) for i in range(7)] + [(1, 8)]; treeP = {**{i: (i, 0) for i in range(8)}, 8: (1, 1)}; treeN = [7, 0, 6, 2, 5, 1, 4, 3, 8]
for E, N in ((pathE, pathN), (treeE, treeN)):
    assert sorted(N) == list(range(9)) and {6, 7, 8} <= {abs(N[a] - N[b]) for a, b in E}
fig = plt.figure(figsize=(13, 10.4)); gs = fig.add_gridspec(3, 2, height_ratios=[.75, 1.25, 1.9], hspace=.3, wspace=.12)
for c, (E, P, N, t) in enumerate(((pathE, pathP, pathN, "Path: the three longest edges form a path of 4 nodes"), (treeE, treeP, treeN, "One branch node: now a star of three edges fits too"))):
    ax = fig.add_subplot(gs[0, c])
    for a, b in E:
        l = abs(N[a] - N[b]); ax.plot(*zip(P[a], P[b]), color=C.get(l, G), lw=3.4 if l in C else 2, zorder=1)
    for a in P: ax.scatter(*P[a], s=340, color="#333333", zorder=2); ax.text(*P[a], N[a], color="w", ha="center", va="center", weight="bold", fontsize=12, zorder=3)
    ax.set_xlim(-.6, 8.6); ax.set_ylim(-.5, 1.4); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=12.5)
    ax = fig.add_subplot(gs[1, c])
    for a, b in E:
        u, v = sorted((N[a], N[b])); l = v - u; ax.add_patch(Arc(((u + v) / 2, 0), l, l * .7, theta1=0, theta2=180, color=C.get(l, G), lw=3 if l in C else 1.6))
    for s in range(n): ax.scatter(s, 0, s=300, color="#333333", zorder=3); ax.text(s, 0, s, color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(-.6, 8.6); ax.set_ylim(-.5, 3.1); ax.axis("off"); ax.set_title("its linear diagram: lengths 8 (blue), 7 (orange), 6 (green)", fontsize=11.5)
ax = fig.add_subplot(gs[2, :])
for n, col in zip((8, 9, 10, 11), ("#bdd7e7", "#6baed6", "#3182bd", "#08306b")):
    T = [s for s in all_trees(n)[n]]; P = path(n)
    o = subprocess.run([sys.argv[1], "0"], input="".join(line(s) + "\n" for s in T), capture_output=True, text=True, check=True).stdout.splitlines()
    L = {s: list(map(int, l.split())) for s, l in zip(T, o)}; y = [min(L[s][j] for s in T if s != P) / L[P][j] for j in range(n - 1)]; assert min(y) >= 1
    ax.plot(range(1, n), y, "o-", color=col, lw=2, label="%d nodes" % n); print(n, [round(v, 3) for v in y])
ax.axhline(1, color="#333333", lw=1.2, ls="--"); ax.text(9.6, 1.02, "the path", fontsize=11)
ax.set_xlabel("j: all of the j longest lengths occur", fontsize=11.5); ax.set_ylabel("numberings, times the path's", fontsize=11.5); ax.legend(frameon=False, fontsize=11, loc="upper left", bbox_to_anchor=(0.02, .97))
ax.set_title("The lowest tree other than the path, for every j (the last point of each line is j = n−1, graceful labellings)", fontsize=12.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.savefig(os.path.join(ROOT, "figures", "longest_lengths.png"), dpi=110, bbox_inches="tight")
