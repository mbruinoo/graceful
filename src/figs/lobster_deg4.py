"""src/lobster/DEG4.md: lobsters with at most 4 edges per node that have no alpha-labelling: the family with the parity property, and the last of the others.
usage: python3 src/figs/lobster_deg4.py   Output: figures/lobster_deg4_exceptions.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
B, Y, GY = "#2a6fb0", "#e0a11b", "#9a9a9a"
H = dict(zip("0123456789abcde", [(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
def draw(ax, w, x0, y0, mark):          # w: letters of the inner spine nodes; one end leaf is added at each side
    D, m, n = 1.5, len(w), 0; pts = [(-D, 0, 1)]; E = [((-D, 0), (0, 0))]
    for i, c in enumerate(w):
        x = i * D; pts.append((x, 0, i % 2)); E.append(((x, 0), (x + D, 0)))
        for j, k in enumerate(H[c]):
            s = -1 if j == 0 else 1; pts.append((x, s, 1 - i % 2)); E.append(((x, 0), (x, s)))
            for t in range(k):
                u = x + (t - (k - 1) / 2) * .5; pts.append((u, 1.9 * s, i % 2)); E.append(((x, s), (u, 1.9 * s)))
    pts.append((m * D, 0, m % 2))
    for p, q in E: ax.plot([x0 + p[0], x0 + q[0]], [y0 + p[1], y0 + q[1]], color=GY, lw=1.6, zorder=1)
    for x, y, s in pts: ax.plot(x0 + x, y0 + y, "o", ms=8, color=(Y if s else B) if mark else B, zorder=2)
    ax.text(x0 + (m - 1) * D / 2, y0 + 2.35, f"{len(pts)} nodes", ha="center", fontsize=11); return m * D + 3.4
fig, ax = plt.subplots(figsize=(14, 9.6)); ax.set_aspect("equal"); ax.axis("off")
ax.text(-1.5, 3.6, "One family with no end: every blue node has 2 or 4 edges, every yellow node 1 or 3, and the count comes out odd", fontsize=13, weight="bold")
x = 0
for w in ("eae", "0a0", "0c0", "eaeaeae"): x += draw(ax, w, x, 0, True)
ax.text(-1.5, -3.7, "The largest of the 201 others: 21, 21, 22, 23, 23, 24 and 25 nodes; none at 26 or 27", fontsize=13, weight="bold")
x, y = 0, -7.4
for i, w in enumerate(("090e0", "09deeed", "090eeed", "090eded", "090eee0", "090ede0", "090e0e0")):
    if i == 3: x, y = 0, -13.4
    x += draw(ax, w, x, y, False)
fig.savefig("figures/lobster_deg4_exceptions.png", dpi=110, bbox_inches="tight", facecolor="white")
