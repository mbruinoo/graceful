"""figures/game_loser18.png: the 18-node tree the depth-2 note loses from every start."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4.2))
def line(a, b): ax.plot(*zip(a, b), color="#888", lw=1.6, zorder=1)
def node(p, c): ax.scatter(*p, s=110, color=c, zorder=2)
hubs = [((-1, 0), -1, "#1f6fb2"), ((1, 0), 1, "#c2571a")]
line(hubs[0][0], hubs[1][0])
for (p, s, c) in hubs:
    node(p, c)
    for y in (1.5, 0.5, -0.5, -1.5):
        a, b = (p[0] + 1.2 * s, y), (p[0] + 2.4 * s, y)
        line(p, a); line(a, b); node(a, c); node(b, c)
ax.set_title("18 nodes: two joined nodes, each with four legs of 2 nodes\n"
             "the depth-2 note cannot be sure to finish it, from any start", fontsize=11)
ax.axis("off"); ax.set_aspect("equal")
fig.savefig("figures/game_loser18.png", dpi=160, bbox_inches="tight")
