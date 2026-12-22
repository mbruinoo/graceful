#!/usr/bin/env python3
"""Draws figures/gloss_throats.png: graceful labellings on 8 nodes with and without a throat
(a gap between two neighbouring nodes that is under every edge). Examples found by exhaustive search.
Usage: python3 src/figs/throats.py"""
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, HOT, GREY, LOW, HIGH, T = "#1f2933", "#c2410c", "#9aa5b1", "#bfdbfe", "#fde68a", "#0f766e"
N = 7
def info(arcs):
    par = list(range(N + 1))
    def f(x):
        while par[x] != x: x = par[x]
        return x
    for a, b in arcs:
        if f(a) == f(b): return None
        par[f(a)] = f(b)
    deg = [0] * (N + 1)
    for a, b in arcs: deg[a] += 1; deg[b] += 1
    throats = [g for g in range(N) if all(a <= g < b for a, b in arcs)]
    cross = any(a < c < b < d for a, b in arcs for c, d in arcs)
    inner = [x for x in range(N + 1) if deg[x] > 1]
    cat = all(sum(1 for a, b in arcs if (a == x and deg[b] > 1) or (b == x and deg[a] > 1)) <= 2 for x in inner)
    adj = {x: [] for x in range(N + 1)}
    for a, b in arcs: adj[a].append(b); adj[b].append(a)
    def code(x, p): return "(" + "".join(sorted(code(y, x) for y in adj[x] if y != p)) + ")"
    return dict(arcs=arcs, throats=throats, cross=cross, cat=cat, degs=tuple(sorted(deg, reverse=True)),
                name=min(code(x, -1) for x in range(N + 1)))
allg = []
for lefts in itertools.product(*[range(N - k + 1) for k in range(N, 0, -1)]):
    r = info([(l, l + N - i) for i, l in enumerate(lefts)])
    if r: allg.append(r)
withT = [r for r in allg if r["throats"]]; without = [r for r in allg if not r["throats"]]
names_with = {r["name"] for r in withT}
never = sorted({r["name"] for r in allg} - names_with)          # trees on 8 nodes with no throat in any labelling
assert never, "expected some tree without any throat labelling"
star = next(r for r in withT if r["degs"][0] == N)
ex = [(star, "The star: the throat is right after 0"),
      (next(r for r in withT if r["cat"] and not r["cross"] and r["degs"][0] == 2), "A staircase (bare path): throat in the middle"),
      (next(r for r in withT if not r["cat"]), "Not a caterpillar, arcs cross: still a throat"),
      (next(r for r in without if r["cat"] and r["degs"][0] == 2), "A bare path again, labelled without a throat"),
      (next(r for r in without if not r["cat"] and r["name"] in names_with), "No throat here (this tree has one in another labelling)"),
      (next(r for r in without if r["name"] == never[0]), "A tree where no labelling at all has a throat")]
print("trees with no throat labelling:", never)
fig, ax = plt.subplots(2, 3, figsize=(17, 8.6))
for a, (r, title) in zip(ax.flat, ex):
    arcs = r["arcs"]; g = r["throats"][0] if r["throats"] else None
    a.plot([-0.5, N + 0.5], [0, 0], color=GREY, lw=1)
    bad = [] if g is not None else None
    if g is None:      # show the gap under the most edges, and the edges that miss it
        best = max(range(N), key=lambda h: sum(1 for x, y in arcs if x <= h < y))
        bad = [(x, y) for x, y in arcs if not (x <= best < y)]; gg = best
    else: gg = g
    for lo, hi in arcs:
        d = hi - lo; col = HOT if bad and (lo, hi) in bad else INK
        a.add_patch(Arc(((lo + hi) / 2, 0), d, d * 0.9, theta1=0, theta2=180, color=col, lw=2.6 if col == HOT else 1.5))
        a.text((lo + hi) / 2, d * 0.45 + 0.06, str(d), ha="center", va="bottom", fontsize=10, color=col)
    for s in range(N + 1):
        fill = "white" if g is None else (LOW if s <= g else HIGH)
        a.scatter([s], [0], s=400, color=fill, edgecolor=INK, lw=1.5, zorder=3)
        a.text(s, 0, str(s), ha="center", va="center", fontsize=11, zorder=4)
    if g is not None:
        a.plot([g + .5, g + .5], [-0.55, 3.1], color=T, lw=1.8, ls=":")
        a.text(g + .5, -0.7, f"throat: all {N} edges go over this gap\nblue = low side, yellow = high side;\nevery edge joins a blue node to a yellow one", ha="center", va="top", fontsize=9.5, color=T)
    else:
        a.plot([gg + .5, gg + .5], [-0.55, 3.1], color=GREY, lw=1.2, ls=":")
        a.text(N / 2, -0.7, f"best gap has only {N - len(bad)} of {N} edges over it;\nthe orange edge{'s' if len(bad) > 1 else ''} miss{'' if len(bad) > 1 else 'es'} it. No gap has all {N}.", ha="center", va="top", fontsize=9.5, color=HOT)
    a.set_title(title, fontsize=11.5, color=INK)
    a.set_xlim(-0.8, N + 0.8); a.set_ylim(-2.0, 3.4); a.set_aspect("equal"); a.axis("off")
fig.suptitle(f"Throat: a gap that is under every edge.  Top row: with a throat.  Bottom row: without.   "
             f"(Of the {len(allg)} graceful labellings on 8 nodes, {len(withT)} have a throat.)", fontsize=12.5, color=INK, y=1.0)
fig.tight_layout(); fig.savefig("figures/gloss_throats.png", dpi=140, bbox_inches="tight", facecolor="white")
print(len(allg), len(withT))
