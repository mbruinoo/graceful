"""Picture for the long-arms candidate (notes/briefs/2026-12-29_long_arms.md): three steps from a spine, against arms of any length."""
import os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1, 1.25]})
K, G, O = "#222222", "#999999", "#d9731a"
def e(a, p, q, c, w=2): a.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=w, zorder=1)
def n(a, p, c, s=38): a.scatter(*p, color=c, s=s, zorder=2)
def branch(a, p, kind, d, c):
    """hang a leaf (1), a path of 2 nodes (2) or a node with two leaves (3) at p in direction d"""
    if not kind: return
    r = (p[0] + d[0], p[1] + d[1]); e(a, p, r, c, 1.5); n(a, r, c, 26)
    for s in {1: [], 2: [0], 3: [-.28, .28]}[kind]:
        z = (r[0] + d[0] + s * abs(d[1]) , r[1] + d[1] + s * abs(d[0])); e(a, r, z, c, 1.5); n(a, z, c, 26)
a = ax[0]
for i in range(9):
    n(a, (i, 0), K)
    if i < 8: e(a, (i, 0), (i + 1, 0), K, 3)
e(a, (3, 0), (3, -1), G); n(a, (3, -1), G)
for s in (-1, 1):
    e(a, (3, -1), (3 + s * .7, -2), G); n(a, (3 + s * .7, -2), G)
    for t in (-.3, .3): e(a, (3 + s * .7, -2), (3 + s * .7 + t, -3), G); n(a, (3 + s * .7 + t, -3), G)
for i, k in ((1, 2), (6, 3)): branch(a, (i, 0), k, (0, -1), G)
a.set_title("Closed: every node within 3 steps of the spine", fontsize=12)
a = ax[1]
for i in range(17):
    n(a, (i, 0), K)
    if i < 16: e(a, (i, 0), (i + 1, 0), K, 3)
for i, k in ((1, 1), (2, 3), (4, 2), (6, 1), (7, 2), (10, 3), (11, 1), (14, 2), (15, 1)): branch(a, (i, 0), k, (0, .8), G)
for x, m, ks in ((3, 7, {2: 1, 3: 3, 5: 2, 6: 1}), (8, 11, {1: 2, 3: 1, 5: 3, 8: 1, 9: 2}), (12, 5, {1: 1, 2: 2, 4: 1})):
    for j in range(1, m + 1):
        e(a, (x, -(j - 1) * .8), (x, -j * .8), O, 3); n(a, (x, -j * .8), O)
        branch(a, (x, -j * .8), ks.get(j, 0), (.75, 0), G)
a.set_title("Wanted next: arms (orange) of any length", fontsize=12)
for a in ax: a.set_aspect("equal"); a.axis("off")
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/long_arms.png"), dpi=150)
