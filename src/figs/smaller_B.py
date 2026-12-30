#!/usr/bin/env python3
"""figures/smaller_B.png: one leaf per parent is the supply; the other leaves are
numbered in blocks of k.  A small Z_3 example (sums), recounted before drawing."""
import itertools, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

k = 3
core = [0, 1, 2, 0]                      # numbers on the inner nodes (a path)
bunch = [4, 2, 5, 2]                     # leaves at each
supply = [(v, 0) for v in range(4)]      # one leaf per parent
rest = [(v, j) for v in range(4) for j in range(1, bunch[v])]

def blocks(left):
    """cut the other leaves into blocks of 3 whose parents' numbers add to 0,
    each numbered with every element once and every edge sum once"""
    if not left:
        return []
    first = left[0]
    for pair in itertools.combinations(left[1:], 2):
        b = (first,) + pair
        if sum(core[v] for v, _ in b) % k:
            continue
        for y in itertools.permutations(range(k)):
            if len({(y[t] + core[b[t][0]]) % k for t in range(k)}) == k:
                tail = blocks([u for u in left if u not in b])
                if tail is not None:
                    return [(b, y)] + tail
    return None

B = blocks(rest)
assert B is not None and len(B) == 3
num = {}
for b, y in B:
    for u, a in zip(b, y):
        num[u] = a

def spread(c):
    return max(c.count(a) for a in range(k)) - min(c.count(a) for a in range(k))

for s in itertools.product(range(k), repeat=len(supply)):
    num.update(zip(supply, s))
    nodes = core + list(num.values())
    edges = [(core[v] + core[v + 1]) % k for v in range(3)] + [(num[u] + core[u[0]]) % k for u in num]
    if spread(nodes) <= 1 and spread(edges) <= 1:
        break
else:
    raise SystemExit("no numbering")

fig, ax = plt.subplots(figsize=(10, 4.2), dpi=200)
xs = [0, 3.2, 6.4, 9.6]
def node(x, y, label, fc):
    ax.add_patch(Circle((x, y), 0.27, fc=fc, ec="black", lw=1.2, zorder=3))
    ax.text(x, y, str(label), ha="center", va="center", fontsize=11, zorder=4)
colour = {}
for t, (b, _) in enumerate(B):
    for u in b:
        colour[u] = ["#a9cdee", "#b9e0b0", "#d9c4ee"][t]
for v in range(3):
    ax.plot([xs[v], xs[v + 1]], [2, 2], color="black", lw=2, zorder=1)
for v in range(4):
    for j in range(bunch[v]):
        x = xs[v] + (j - (bunch[v] - 1) / 2) * 0.62
        ax.plot([xs[v], x], [2, 0], color="#888888", lw=1, zorder=1)
        node(x, 0, num[(v, j)], "#f4a742" if j == 0 else colour[(v, j)])
    node(xs[v], 2, core[v], "white")
ax.text(-1.6, 2.55, "inner nodes (numbered first)", fontsize=10)
ax.text(-1.6, -0.75, "orange: one leaf per parent, the supply (takes whatever numbers are still short)", fontsize=10)
ax.text(-1.6, -1.2, "blue, green, violet: blocks of 3 leaves; each block uses 0,1,2 once on its nodes and once on its edge sums", fontsize=10)
ax.set_xlim(-1.8, 11.2); ax.set_ylim(-1.45, 2.85); ax.set_aspect("equal"); ax.axis("off")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "smaller_B.png")
fig.savefig(out, bbox_inches="tight")
print("wrote", out, "node counts", [nodes.count(a) for a in range(k)], "edge counts", [edges.count(a) for a in range(k)])
