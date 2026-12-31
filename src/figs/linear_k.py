"""figures/linear_k.png: the two shapes of LINEAR.md, small, each with a Z_4-cordial labelling re-checked here."""
import random, os
from collections import Counter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
k = 4
def labelling(edges, n):
    g = random.Random(3)
    while True:
        x = [g.randrange(k) for _ in range(n)]
        c, e = Counter(x), Counter((x[u] + x[v]) % k for u, v in edges)
        if all(max(d[a] for a in range(k)) - min(d[a] for a in range(k)) <= 1 for d in (c, e)): return x, c, e
def draw(ax, inner, t, title):
    pos, edges, n = {}, [], len(inner)
    for r, (px, py) in enumerate(inner):
        pos[r] = (px, py)
        if r: edges.append((r - 1, r))
    for r, (px, py) in enumerate(inner):
        for j in range(t):
            pos[n] = (px + (j - (t - 1) / 2) * (1.9 / max(t, 2)), -1); edges.append((r, n)); n += 1
    x, c, e = labelling(edges, n)
    for u, v in edges:
        ax.plot(*zip(pos[u], pos[v]), color="#999", lw=1, zorder=1)
    for v in range(n):
        ax.scatter(*pos[v], s=260, color="#f2c14e" if v < len(inner) else "#8fc1e3", zorder=2)
        ax.text(*pos[v], str(x[v]), ha="center", va="center", fontsize=10, zorder=3)
    ax.set_title(title, fontsize=11); ax.axis("off"); ax.set_ylim(-1.5, .5); ax.set_xlim(-1.3, 7.9)
    print(title, "nodes", dict(sorted(c.items())), "edge sums", dict(sorted(e.items())))
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 3))
draw(a, [(0, 0), (2.2, 0), (4.4, 0), (6.6, 0)], 6, "bunches (yellow: inner nodes) — covered when k is large")
draw(b, [(i, 0) for i in range(7)], 1, "one leaf each — not covered")
fig.suptitle("Small pictures of the two shapes; numbers in Z₄, nodes and edge sums evenly used", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(__file__), "../../figures/linear_k.png"), dpi=170)
