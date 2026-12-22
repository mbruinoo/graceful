#!/usr/bin/env python3
"""Draws figures/gloss_staircases.png: four staircases on 7 nodes, each with the caterpillar it draws.
Usage: python3 src/figs/staircases.py   (each is asserted graceful, a tree, a staircase and a caterpillar)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, STEP, STAY, GREY, LEAFC = "#1f2933", "#c2410c", "#1d4ed8", "#9aa5b1", "#0f766e"
N = 6
# left ends for the arcs of length 6, 5, 4, 3, 2, 1
EX = [("The star", [0,0,0,0,0,0]), ("Leafy at both ends", [0,0,0,1,1,1]),
      ("Steps early, then stays", [0,1,2,2,2,2]), ("A bare path (the zigzag)", [0,0,1,1,2,2])]
def build(lefts):
    arcs = [(l, l + N - i) for i, l in enumerate(lefts)]
    assert sorted(b - a for a, b in arcs) == list(range(1, N + 1))
    assert lefts[0] == 0 and all(lefts[i+1] - lefts[i] in (0, 1) for i in range(N - 1))
    adj = {x: set() for x in range(N + 1)}
    for a, b in arcs: adj[a].add(b); adj[b].add(a)
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert len(seen) == N + 1
    def far(s):
        d = {s: [s]}; q = [s]
        for x in q:
            for y in adj[x]:
                if y not in d: d[y] = d[x] + [y]; q.append(y)
        return max(d.values(), key=len)
    path = far(far(0)[-1])
    assert all(len(adj[x]) == 1 for x in range(N + 1) if x not in path), "caterpillar"
    return arcs, adj, path
fig, ax = plt.subplots(2, 4, figsize=(17, 7.4), gridspec_kw={"height_ratios": [1.25, 1]})
for c, (name, lefts) in enumerate(EX):
    arcs, adj, path = build(lefts)
    a = ax[0][c]
    a.plot([-0.4, N + 0.4], [0, 0], color=GREY, lw=1)
    for i, (lo, hi) in enumerate(arcs):
        d = hi - lo
        col = INK if i == 0 else (STEP if lefts[i] != lefts[i-1] else STAY)
        a.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.9, theta1=0, theta2=180, color=col, lw=1.8))
        a.text((lo + hi) / 2, d * 0.45 + 0.05, str(d), ha="center", va="bottom", fontsize=10, color=col)
    for s in range(N + 1):
        a.scatter([s], [0], s=340, color="white", edgecolor=INK, lw=1.4, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=10.5, zorder=4)
    pat = "  ".join("step" if lefts[i] != lefts[i-1] else "stay" for i in range(1, N))
    a.text(N / 2, -0.7, "left ends: " + " ".join(map(str, lefts)) + "\n" + pat, ha="center", va="top", fontsize=9.5, color=INK)
    a.set_title(name, fontsize=12.5, color=INK)
    a.set_xlim(-0.7, N + 0.7); a.set_ylim(-1.7, 3.3); a.set_aspect("equal"); a.axis("off")
    b = ax[1][c]
    if len(path) == N + 1: spine = path            # a bare path: all of it is spine
    elif len(path) > 2: spine = path[1:-1]
    else: spine = path[:1]
    gap = max(1.1, 0.34 * max(len(adj[x]) for x in spine) + 0.5)
    pos = {x: (i * gap, 0) for i, x in enumerate(spine)}
    for x in spine:
        kids = sorted(y for y in adj[x] if y not in spine)
        for j, y in enumerate(kids):
            pos[y] = (pos[x][0] + (j - (len(kids) - 1) / 2) * 0.62, -1.15)
    xs = [p[0] for p in pos.values()]; mid = (min(xs) + max(xs)) / 2
    for lo, hi in arcs:
        b.plot([pos[lo][0], pos[hi][0]], [pos[lo][1], pos[hi][1]], color=INK, lw=3 if lo in spine and hi in spine else 1.5, zorder=1)
    for x, (px, py) in pos.items():
        b.scatter([px], [py], s=340, color="white" if x in spine else LEAFC, edgecolor=INK, lw=1.4, zorder=2)
        b.text(px, py, str(x), ha="center", va="center", fontsize=10.5, color=INK if x in spine else "white", zorder=3)
    b.text(mid, -1.9, f"spine of {len(spine)} node{'s' if len(spine) != 1 else ''} (thick), {N + 1 - len(spine)} leaves (green)", ha="center", fontsize=9.5, color=INK)
    b.set_xlim(mid - 4.4, mid + 4.4); b.set_ylim(-2.2, 0.6); b.set_aspect("equal"); b.axis("off")
fig.suptitle("Four staircases on 7 nodes (top) and the caterpillar each one draws (bottom).   blue arc = left end stays: one more leaf.   orange arc = left end steps right.",
             fontsize=12, color=INK, y=1.0)
fig.tight_layout()
fig.savefig("figures/gloss_staircases.png", dpi=140, bbox_inches="tight", facecolor="white")
