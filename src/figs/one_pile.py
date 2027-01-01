"""figures/one_pile.png: a tree built by the rule of notes/one_pile.md section 3, and its linear diagram."""
import os, random, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "onepile"))
from height3 import build, check

# v = node 0; four children, three of them with children of their own (all nodes within 2 of v)
parent = [-1, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 3, 3]
lab, h = build(parent, random.Random(5))
check(parent, lab, h)
m = len(parent) - 1
N = max(lab)
pile = [x for x in range(1, N + 1) if x not in set(lab)]
par = parent + [0] * len(pile)
lab = lab + pile
assert sorted(lab) == list(range(N + 1))
assert sorted(abs(lab[i] - lab[par[i]]) for i in range(1, N + 1)) == list(range(1, N + 1))

BLUE, ORANGE, INK = "#1f5fa8", "#e8871e", "#222222"
colour = lambda i: INK if i == 0 else (BLUE if i <= m else ORANGE)
fig, (a, b) = plt.subplots(2, 1, figsize=(15, 13), gridspec_kw={"height_ratios": [1, 1.25]})

# the tree
pos = {0: (0.0, 2.0)}
ch = {i: [j for j in range(1, m + 1) if parent[j] == i] for i in range(m + 1)}
width = [max(1, len(ch[c])) + 0.5 for c in ch[0]]
x = -sum(width) / 2
for c, w in zip(ch[0], width):
    pos[c] = (x + w / 2, 1.0)
    for k, d in enumerate(ch[c]):
        pos[d] = (x + w / 2 + (k - (len(ch[c]) - 1) / 2), 0.0)
    x += w
span = sum(width)
for k, i in enumerate(range(m + 1, N + 1)):
    pos[i] = (-span / 2 + span * k / max(1, len(pile) - 1), 3.35 + 0.22 * (k % 2))
for i in range(1, N + 1):
    p = par[i]
    a.plot([pos[i][0], pos[p][0]], [pos[i][1], pos[p][1]], color=colour(i), lw=1.6 if i <= m else 0.8, zorder=1)
for i in range(N + 1):
    a.scatter(*pos[i], s=330, color=colour(i), zorder=2)
    a.text(*pos[i], str(lab[i]), color="white", ha="center", va="center", fontsize=9, zorder=3)
a.text(pos[0][0] + 0.25, 1.95, "v", fontsize=15, style="italic")
a.set_title(f"A tree of {N + 1} nodes: {m + 1} nodes (v and blue) and {len(pile)} leaves added at v (orange). "
            "Numbers are the nodes' places.", fontsize=13)
a.axis("off")
a.set_ylim(-0.35, 3.85)

# the linear diagram
for i in range(1, N + 1):
    l, r = sorted((lab[i], lab[par[i]]))
    b.add_patch(Arc(((l + r) / 2, 0), r - l, r - l, theta1=0, theta2=180,
                    color=colour(i), lw=1.8 if i <= m else 0.7))
for i in range(N + 1):
    b.scatter(lab[i], 0, s=190, color=colour(i), zorder=3)
    b.text(lab[i], 0, str(lab[i]), color="white", ha="center", va="center", fontsize=7, zorder=4)
b.set_xlim(-1, N + 1)
b.set_ylim(-2.5, N / 2 + 1)
b.set_aspect("equal")
b.axis("off")
b.set_title(f"Linear diagram: every length 1..{N} once. A blue node's number is also the length of a blue edge;\n"
            "the numbers the blue nodes miss go to orange leaves at 0, each edge as long as its number.", fontsize=13)
plt.tight_layout()
plt.savefig(os.path.join(here, "..", "..", "figures", "one_pile.png"), dpi=110)
print("nodes", N + 1, "blue numbers", sorted(lab[1:m + 1]))
