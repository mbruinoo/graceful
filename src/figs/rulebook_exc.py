"""figures/rulebook_exceptions.png. First: cd src/rulebook && ANYSIDE=1 ./rulebook exc 13 > y.txt"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import re
trees = [l.split("|")[0].split()[2:] for l in open("src/rulebook/y.txt") if l.startswith("E 10 ")]
fig, ax = plt.subplots(1, len(trees), figsize=(9, 3.6))
for a, es in zip(ax, trees):
    edges = [tuple(map(int, e.split("-"))) for e in es]
    g = {}
    for u, v in edges:
        g.setdefault(u, []).append(v); g.setdefault(v, []).append(u)
    pos, x = {}, [0]
    def go(v, p, d):
        kids = [w for w in g[v] if w != p]
        for w in kids:
            go(w, v, d + 1)
        if kids:
            pos[v] = (sum(pos[w][0] for w in kids) / len(kids), -d)
        else:
            pos[v] = (x[0], -d); x[0] += 1
    go(0, None, 0)
    for u, v in edges:
        a.plot(*zip(pos[u], pos[v]), color="#555555", lw=1.8, zorder=1)
    for p in pos.values():
        a.scatter(*p, s=180, color="white", edgecolor="black", zorder=2)
    a.axis("off")
fig.suptitle("The first two trees (10 nodes) that need an exception: longest lengths first cannot finish them in any cut order", fontsize=10)
fig.tight_layout(); fig.savefig("figures/rulebook_exceptions.png", dpi=170)
