#!/usr/bin/env python3
"""figures/offsets_real.png: a real tree (three legs of 3 nodes) in a graceful
labelling, with the offset |x+y-9| of every edge.  The labelling and both sides
of the identity are re-checked before drawing."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

N = 9
def find():
    """first graceful labelling of the three-leg spider with the centre at 0"""
    def rec(path, used, lens, out):
        if len(out) == 3:
            yield out
            return
        if len(path) == 3:
            yield from rec([], used, lens, out + [[0] + path])
            return
        prev = path[-1] if path else 0
        for v in range(1, N + 1):
            l = abs(v - prev)
            if v not in used and l not in lens:
                yield from rec(path + [v], used | {v}, lens | {l}, out)
    return next(rec([], {0}, frozenset(), []))

legs = find()
edges = [(a, b) for leg in legs for a, b in zip(leg, leg[1:])]
deg = [sum(v in e for e in edges) for v in range(N + 1)]
assert sorted(v for leg in legs for v in leg[1:]) == list(range(1, N + 1))
assert sorted(abs(x - y) for x, y in edges) == list(range(1, N + 1))
assert sorted(deg) == [1, 1, 1, 2, 2, 2, 2, 2, 2, 3]
S = sum((x + y - N) ** 2 for x, y in edges)
lhs = sum((2 - deg[v]) * v * (N - v) for v in range(N + 1))
assert lhs == N * (N - 1) / 4 + S / 2
bound = 3 * N * N / 2 - N * (N - 1) / 2
assert S <= bound

col = ["#1f77b4", "#d95f02", "#1b9e77"]
fig, (a0, a1) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1, 2]})
pos = {0: (0, 0)}
for i, (leg, (dx, dy)) in enumerate(zip(legs, [(0, 1), (-0.87, -0.5), (0.87, -0.5)])):
    for j, v in enumerate(leg[1:], 1):
        pos[v] = (j * dx, j * dy)
    for u, v in zip(leg, leg[1:]):
        a0.plot(*zip(pos[u], pos[v]), color=col[i], lw=2.5, zorder=1)
for v, (x, y) in pos.items():
    a0.scatter(x, y, s=430, c="white", edgecolors="black", zorder=2)
    a0.text(x, y, str(v), ha="center", va="center", fontsize=12, zorder=3)
a0.set_aspect("equal"); a0.axis("off"); a0.margins(0.12)
a0.set_title("the tree")

a1.axvline(N / 2, color="grey", ls="--", lw=1)
for i, leg in enumerate(legs):
    for x, y in zip(leg, leg[1:]):
        m, w = (x + y) / 2, abs(x - y)
        a1.add_patch(Arc((m, 0), w, w, theta1=0, theta2=180, color=col[i], lw=2))
        a1.plot(m, w / 2, "o", color=col[i], ms=5)
        a1.text(m, w / 2 + 0.12, str(abs(x + y - N)), color=col[i], ha="center", va="bottom", fontsize=11)
for v in range(N + 1):
    a1.scatter(v, 0, s=330, c="white", edgecolors="black", zorder=3)
    a1.text(v, 0, str(v), ha="center", va="center", fontsize=11, zorder=4)
a1.set_xlim(-0.6, N + 0.6); a1.set_ylim(-0.6, 5.3); a1.set_aspect("equal"); a1.axis("off")
a1.set_title("linear diagram; the number on each arc is its offset |x+y−9|")
fig.text(0.5, 0.02, f"squared offsets add to {S}; at most {bound:g} for any graceful tree with 9 edges and 3 leaves"
         f"   (identity: {lhs} = 18 + {S}/2)", ha="center", fontsize=11)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "offsets_real.png")
fig.savefig(out, dpi=150, bbox_inches="tight")
print(legs, "S =", S, "lhs =", lhs, "bound =", bound)
