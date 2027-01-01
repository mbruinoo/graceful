"""figures/one_number_fixed.png.  python3 src/figs/one_number_fixed.py <spfix binary>   (src/shiftorder/fixed/spfix.cpp)"""
import sys, os, subprocess, re
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); B, O, G, K = "#2166ac", "#d9730d", "#222222", "#1b9e77"
# nodes: 0 centre, 1-4 leg A, 5-6 another leg, 7-9 leg B (7 = y)
up = {1: 0, 2: 1, 3: 2, 4: 3, 5: 0, 6: 5, 8: 7, 9: 8}; n = 10
def find(upy, w):
    u = dict(up); u[7] = upy; f = {0: None}; order = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    def rec(i, L):
        if i == n: return True
        v = order[i]
        for x in ([w] if v == 7 else range(n)):
            if x in [f[q] for q in order[:i]] or (v != 7 and x == w): continue
            l = abs(x - f[u[v]]) if v else 0
            if l in L: continue
            f[v] = x
            if rec(i + 1, L | {l} if v else L): return True
        return False
    assert rec(0, frozenset()); E = [(v, u[v]) for v in u]; assert sorted(abs(f[a] - f[b]) for a, b in E) == list(range(1, n)); return f, E
fig = plt.figure(figsize=(13, 12)); gs = fig.add_gridspec(3, 2, height_ratios=[1.1, 1.1, 1.7], hspace=.27, wspace=.2)
P1 = {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0), 4: (4, 0), 5: (-.8, .75), 6: (-1.6, 1.5), 7: (-.8, -.75), 8: (-1.6, -1.5), 9: (-2.4, -2.25)}
P2 = dict(P1); P2.update({7: (5, 0), 8: (6, 0), 9: (7, 0)})
for k, (c, P, t) in enumerate(((0, P1, "More legs: leg B (orange) at the centre"), (4, P2, "After joining: B at the end of the longest leg A"))):
    f, E = find(c, 2); col = lambda v: K if v == 7 else O if v > 7 else B if v <= 4 and v else G
    ax = fig.add_subplot(gs[0, k])
    for a, b in E: ax.plot(*zip(P[a], P[b]), color=O if a >= 7 else B if a <= 4 else G, lw=2.6, zorder=1)
    for v in range(n): ax.scatter(*P[v], s=330, color=col(v), zorder=2); ax.text(*P[v], f[v], color="w", ha="center", va="center", weight="bold", fontsize=12)
    ax.text(P[7][0] + .35, P[7][1] + (-.45 if k == 0 else .45), "w", color=K, fontsize=14, weight="bold"); ax.text(2, .42, "A", color=B, fontsize=14, weight="bold")
    ax.set_xlim(-2.9, 7.5); ax.set_ylim(-2.7, 1.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=12.5)
    ax = fig.add_subplot(gs[1, k])
    for a, b in E: x, y = sorted((f[a], f[b])); ax.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .7, theta1=0, theta2=180, color=O if a >= 7 else B if a <= 4 else G, lw=2))
    for v in range(n): ax.scatter(f[v], 0, s=280, color=col(v), zorder=3); ax.text(f[v], 0, f[v], color="w", ha="center", va="center", weight="bold", fontsize=11, zorder=4)
    ax.set_xlim(-.5, 9.5); ax.set_ylim(-.5, 3.4); ax.axis("off")
o = subprocess.run([sys.argv[1], "15", "2"], capture_output=True, text=True, check=True).stdout
l = [x for x in o.splitlines() if x.startswith("Y 4 4 6 | 6 4 |")][0].split("|"); x, y = [list(map(int, q.split())) for q in l[2:4]]; assert all(a >= b for a, b in zip(x, y))
ax = fig.add_subplot(gs[2, 0]); ax.bar([i - .2 for i in range(8)], x[:8], .4, color=O, label="legs 6, 4, 4"); ax.bar([i + .2 for i in range(8)], y[:8], .4, color=B, label="legs 10, 4 (the path)")
ax.set_xlabel("number w on the first node of the moved leg (14 − w gives the same)", fontsize=11); ax.set_ylabel("graceful labellings", fontsize=11); ax.legend(frameon=False, fontsize=10.5); ax.set_title("15 nodes, one example: ahead for every w", fontsize=12)
ax = fig.add_subplot(gs[2, 1]); X = range(7, 16)
S = {m: subprocess.run([sys.argv[1], str(m)], capture_output=True, text=True, check=True).stdout for m in X}
for nm, c, t in (("c centre", "#7b3294", "centre"), ("e end of A", B, "old end of leg A"), ("y first of B", K, "first node of the moved leg")):
    v = []
    for m in X: q = re.search(r"  A longest \| " + re.escape(nm) + r" +merges (\d+), fail (\d+)", S[m]); v.append(100 * int(q[2]) / int(q[1]))
    ax.plot(X, v, "o-", color=c, lw=1.8, label=t)
ax.set_xlabel("nodes", fontsize=11); ax.set_ylabel("joinings with a failure at some number, %", fontsize=11); ax.legend(frameon=False, fontsize=10.5, title="number fixed on:", loc="center right", bbox_to_anchor=(1, .45)); ax.set_ylim(-3, 103); ax.set_title("All spiders, A a longest leg: which node to fix", fontsize=12)
for ax in fig.axes[-2:]:
    for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.savefig(os.path.join(R, "figures/one_number_fixed.png"), dpi=110, bbox_inches="tight")
