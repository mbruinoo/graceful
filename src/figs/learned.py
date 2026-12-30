"""figures/learned_player.png: accuracy against model size, play against tree size, and one tree the setter grows.
Numbers from src/learned/WRITEUP.md; the tree is one of setter14.pt's."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, (a, b, c) = plt.subplots(1, 3, figsize=(14, 4.2))
w = [209, 989, 2225, 6145, 19073, 65281, 239105, 912385, 4873729]
for name, ys, col in (("same sizes (10-16)", [83.6, 86.4, 86.8, 88.1, 90.8, 92.4, 92.9, 94.1, 94.6], "#888888"),
                      ("unseen, 17 nodes", [84.3, 87.1, 87.4, 88.5, 89.7, 90.4, 90.7, 91.3, 91.6], "#1f6fb2"),
                      ("unseen, 18 nodes", [84.7, 87.2, 87.5, 88.6, 89.9, 90.6, 90.9, 91.3, 91.7], "#c2571a")):
    a.plot(w, ys, "o-", color=col, label=name)
a.set_xscale("log"); a.set_xlabel("weights in the model"); a.set_ylabel("positions judged rightly (%)")
a.set_title("A bigger model helps, and slowly"); a.legend(frameon=False)
n = [10, 14, 18, 25, 30, 40]
b.plot(n, [90, 40, 8, 10, 2, 0], "o-", color="#1f6fb2", label="learned player")
b.plot(n, [10, 2, 0, 0, 0, 0], "o-", color="#888888", label="random legal moves")
b.set_xlabel("nodes (40 random trees each)"); b.set_ylabel("finished without taking a move back (%)")
b.set_title("Play still fails on large trees"); b.legend(frameon=False)
deg = [4, 4, 3, 2, 2, 2, 1, 1, 2, 1, 1, 1, 1, 1]
edges = [(0, 1), (0, 2), (0, 5), (0, 11), (1, 3), (1, 8), (1, 13), (2, 4), (2, 10), (3, 6), (4, 9), (5, 7), (8, 12)]
kids = {v: [y for x, y in edges if x == v] for v in range(14)}
pos, x = {}, [0]
def place(v, d):
    if not kids[v]:
        pos[v] = (x[0], -d); x[0] += 1
    else:
        for k in kids[v]:
            place(k, d + 1)
        pos[v] = (sum(pos[k][0] for k in kids[v]) / len(kids[v]), -d)
place(0, 0)
for i, j in edges:
    c.plot(*zip(pos[i], pos[j]), color="#888", zorder=1)
for v in pos:
    c.scatter(*pos[v], s=90, color="#c2571a" if deg[v] > 2 else "#1f6fb2", zorder=2)
c.set_title("A tree the setter grows (14 nodes): bushy,\nshort, many branch nodes (orange)"); c.axis("off")
fig.tight_layout()
fig.savefig("figures/learned_player.png", dpi=150)
