"""notes/proofs/cubic_three_steps_one_file_B.md: the five small trees without an alpha-labelling, and the excluded full fork.
usage: python3 src/figs/cubic3_three_steps_B.py   Output: figures/cubic3_three_steps_B.png"""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
KIDS = {"e": None, "a": [], "b": [0], "c": [0, 0]}
GY, K, OR = "#9a9a9a", "#222222", "#d9731a"

def tree(word):
    """positions, edges, number of spine nodes; the cap is node 0"""
    P, E, spine, x, prev = {0: (0, 0)}, [], [0], 0.0, 0
    for l in word:
        x += 1.2 if l == "c" else 1.0
        u = len(P); P[u] = (x, 0); E.append((prev, u)); prev = u; spine.append(u)
        if KIDS[l] is None: continue
        v = len(P); P[v] = (x, -1); E.append((u, v)); n = len(KIDS[l])
        for i, _ in enumerate(KIDS[l]):
            w = len(P); P[w] = (x + (i - (n - 1) / 2) * .7, -2); E.append((v, w))
    return P, E, spine

fig, axes = plt.subplots(2, 3, figsize=(12, 5.6))
for ax, word in zip(axes.flat, ["abee", "acee", "acae", "aceee", "acbee"]):
    P, E, spine = tree(word)
    for a, b in E:
        s = a in spine and b in spine
        ax.plot(*zip(P[a], P[b]), color=K if s else GY, lw=2.2 if s else 1.6, zorder=1)
    for i, (x, y) in P.items(): ax.plot(x, y, "o", ms=8, color=K if i in spine else GY, zorder=3)
    ax.set_title(f"{word}: {len(P)} nodes, no alpha-labelling", fontsize=11)
    ax.set_xlim(-.4, 6); ax.set_ylim(-2.4, .4); ax.axis("off")
ax = axes.flat[5]
P = {0: (2, 0), 1: (2, -.7), 2: (1.2, -1.4), 3: (2.8, -1.4), 4: (.8, -2.1), 5: (1.6, -2.1), 6: (2.4, -2.1), 7: (3.2, -2.1)}
ax.plot([.5, 3.5], [0, 0], color=K, lw=2.2)
for a, b in [(0, 1), (1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]: ax.plot(*zip(P[a], P[b]), color=OR, lw=1.6, zorder=1)
for i, (x, y) in P.items(): ax.plot(x, y, "o", ms=8, color=K if i == 0 else OR, zorder=3)
ax.set_title("excluded: the full fork on a spine node", fontsize=11)
ax.set_xlim(-.4, 6); ax.set_ylim(-2.4, .4); ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(ROOT, "figures", "cubic3_three_steps_B.png"), dpi=200)
