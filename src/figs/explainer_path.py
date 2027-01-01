"""The two GIFs of EXPLAINER.md section 11.  python3 src/figs/explainer_path.py   (needs matplotlib, Pillow, networkx)
figures/explain/11_path_race.gif: graceful labellings of the star, a three-legged tree and the path on 9 nodes, counted.
figures/explain/11_path_room.gif: the midpoint rule on the path and the three-legged tree of figures/path_outside_in.png.
Every count is made here by listing all labellings; every labelling drawn is re-checked before it is drawn."""
import io, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "explain")
INK, BLUE, ORANGE, GREEN, PINK, GREY = "#222222", "#1f5fa8", "#d9791a", "#12875a", "#c51b7d", "#999999"
N = 9

def labellings(n, E):
    """all graceful labellings of the tree with edges E, each node a number 0..n-1, copies counted separately"""
    nb = {v: [a + b - v for a, b in E if v in (a, b)] for v in range(n)}
    order, par = [0], {0: None}
    for v in order:
        for u in nb[v]:
            if u != par[v]:
                par[u] = v; order.append(u)
    lab, used, lens = [None] * n, set(), set()
    def rec(i):
        if i == n:
            yield tuple(lab); return
        v = order[i]
        for x in range(n):
            if x in used: continue
            d = abs(x - lab[par[v]]) if i else None
            if i and d in lens: continue
            lab[v] = x; used.add(x)
            if i: lens.add(d)
            yield from rec(i + 1)
            used.remove(x)
            if i: lens.discard(d)
    yield from rec(0)

def check(n, E, x):
    assert sorted(x) == list(range(n)) and sorted(abs(x[a] - x[b]) for a, b in E) == list(range(1, n))

def from_chains(chains):
    """chains of numbers as read off the drawing -> edges on nodes 0..8, and the labelling number-of-node"""
    nums = []
    E = []
    for c in chains:
        for v in c:
            if v not in nums: nums.append(v)
        E += [(nums.index(a), nums.index(b)) for a, b in zip(c, c[1:])]
    return E, tuple(nums)

# the two drawings of figures/path_outside_in.png, and the star
PATH_E, PATH_X = from_chains([[3, 0, 8, 1, 7, 2, 6, 4, 5]])
LEGS_E, LEGS_X = from_chains([[3, 7, 2, 0, 8, 1, 4], [0, 6, 5]])
STAR_E = [(0, i) for i in range(1, N)]
PATH_P = {PATH_X.index(v): (i, 0) for i, v in enumerate([3, 0, 8, 1, 7, 2, 6, 4, 5])}
LEGS_P = {LEGS_X.index(v): p for v, p in zip([3, 7, 2, 0, 8, 1, 4, 6, 5], [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (3, 1), (3, 2)])}
import math
STAR_P = {0: (0, 0), **{i: (math.cos(math.pi / 2 - 2 * math.pi * (i - 1) / 8), math.sin(math.pi / 2 - 2 * math.pi * (i - 1) / 8)) for i in range(1, 9)}}
for E, x in ((PATH_E, PATH_X), (LEGS_E, LEGS_X)):
    check(N, E, x)
ALL = {k: list(labellings(N, E)) for k, E in (("star", STAR_E), ("legs", LEGS_E), ("path", PATH_E))}
for k, E in (("star", STAR_E), ("legs", LEGS_E), ("path", PATH_E)):
    for x in ALL[k]: check(N, E, x)
CNT = {k: len(v) for k, v in ALL.items()}
# the claim on the last frame, re-checked: on 9 nodes no tree has fewer than the path; on 6 nodes two do
def counts(n):
    return [(sum(1 for _ in labellings(n, list(t.edges()))), max(d for _, d in t.degree())) for t in nx.nonisomorphic_trees(n)]
nine = counts(N)
assert min(c for c, _ in nine) == CNT["path"] and [d for c, d in nine if c == CNT["path"]] == [2] and len(nine) == 47
six = counts(6); p6 = [c for c, d in six if d == 2][0]
assert sorted(c for c, _ in six if c < p6) == [12, 16] and p6 == 24
print("counts", CNT, "all 47 trees on 9 nodes: path lowest")

def grab(fig):
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=100); plt.close(fig); b.seek(0)
    return Image.open(b).convert("RGB")

def save(name, frames, ms):
    # one palette for all frames, taken from the last (it has every colour)
    pal = frames[-1].quantize(colors=128, method=Image.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    path = os.path.join(OUT, name)
    q[0].save(path, save_all=True, append_images=q[1:], duration=ms, loop=0, optimize=True)
    assert os.path.getsize(path) < 3_000_000
    print(name, len(q), "frames", frames[0].size, os.path.getsize(path), "bytes")

def draw_tree(a, E, P, x, colour, size=430):
    for u, v in E: a.plot(*zip(P[u], P[v]), color=colour, lw=2.5, zorder=1)
    for v, (X, Y) in P.items():
        a.scatter(X, Y, s=size, color=INK, zorder=2)
        a.text(X, Y, str(x[v]), color="white", ha="center", va="center", fontsize=11, fontweight="bold", zorder=3)
    a.axis("off")

def nodes_on_line(b):
    b.plot([-.3, N - .7], [0, 0], color=GREY, lw=1, zorder=1)
    for i in range(N):
        b.scatter(i, 0, s=250, color=INK, zorder=3)
        b.text(i, 0, str(i), color="white", ha="center", va="center", fontsize=9.5, zorder=4)

# ---------------- GIF 1: the count ----------------
COLS = [("star", "star", STAR_E, STAR_P, ORANGE), ("legs", "three legs", LEGS_E, LEGS_P, GREEN), ("path", "path", PATH_E, PATH_P, BLUE)]

def race(shown, end=0):
    fig = plt.figure(figsize=(9, 6.4), dpi=100)
    fig.text(.5, .945, "Three trees with 9 nodes: how many graceful labellings?", ha="center", fontsize=17, color=INK)
    fig.text(.5, .895, "a labelling: the numbers 0 to 8 on the nodes, so that the 8 differences are 1 to 8", ha="center", fontsize=12, color="#555")
    for j, (key, name, E, P, col) in enumerate(COLS):
        left = .01 + j * .333
        fig.text(left + .16, .83, name, ha="center", fontsize=15, color=col, fontweight="bold")
        k = shown.get(key, 0)
        x = ALL[key][k - 1] if k else [""] * N
        a = fig.add_axes([left + .015, .50, .29, .30])
        draw_tree(a, E, P, x, col, 330 if key == "star" else 250)
        if key == "star": a.set_xlim(-1.35, 1.35); a.set_ylim(-1.25, 1.25); a.set_aspect("equal")
        elif key == "legs": a.set_xlim(-.5, 6.5); a.set_ylim(-1.2, 2.6)
        else:
            a.set_xlim(-.5, 8.5); a.set_ylim(-2.2, 1.6)
        b = fig.add_axes([left + .01, .27, .31, .23]); b.axis("off"); b.set_xlim(-.6, 8.6); b.set_ylim(-1.1, 5)
        b.plot([-.3, 8.3], [0, 0], color=GREY, lw=1)
        for i in range(9):
            b.scatter(i, 0, s=14, color=INK, zorder=3); b.text(i, -.75, str(i), ha="center", va="center", fontsize=8, color="#555")
        if k:
            for u, v in E:
                p, q = sorted((x[u], x[v]))
                b.add_patch(Arc(((p + q) / 2, 0), q - p, (q - p) * 1.15, theta1=0, theta2=180, color=col, lw=1.4))
        fig.text(left + .16, .185, format(k, ",") if k else "", ha="center", fontsize=30, color=col, fontweight="bold")
    if end >= 1:
        fig.text(.842, .145, "the fewest", ha="center", fontsize=13, color=BLUE)
        fig.text(.5, .085, "A path always has a graceful labelling. So if no tree has fewer than the path,", ha="center", fontsize=13, color=INK)
        fig.text(.5, .04, "every tree has one, and the whole puzzle is settled.  That \"if\" is open.", ha="center", fontsize=13, color=INK)
    else:
        fig.text(.5, .06, "one of the labellings counted so far is drawn, on the tree and on the line", ha="center", fontsize=11, color="#777")
    return grab(fig)

frames, ms, shown = [race({})], [1500], {}
for key, steps in (("star", 12), ("legs", 10), ("path", 8)):
    total = CNT[key]
    ks = sorted({1, 2, 3, total} | {round(total ** (i / steps)) for i in range(1, steps)})
    for k in ks:
        shown[key] = k; frames.append(race(shown)); ms.append(260 if k > 3 else 500)
    ms[-1] = 1300
frames.append(race(shown, 1)); ms.append(7000)
save("11_path_race.gif", frames, ms)

# ---------------- GIF 2: the midpoints ----------------
def spread(E, x):
    return sum(((x[u] + x[v]) / 2 - 4) ** 2 for u, v in E)

def terms(E, x):
    deg = [sum(v in e for e in E) for v in range(N)]
    return {v: (deg[v] - 2) * (x[v] - 4) ** 2 / 2 for v in range(N) if deg[v] != 2}

TWO = [("path", PATH_E, PATH_P, PATH_X, BLUE, 8), ("three legs", LEGS_E, LEGS_P, LEGS_X, ORANGE, 16)]
for name, E, P, x, col, want in TWO:
    for y in ALL["path" if name == "path" else "legs"]:
        assert abs(spread(E, y) - (9 + sum(terms(E, y).values()))) < 1e-9     # the midpoint rule, every labelling
    assert spread(E, x) == want == 9 + sum(terms(E, x).values())
assert max(spread(PATH_E, y) for y in ALL["path"]) == 8
b0 = LEGS_X.index(0)
assert max(spread(LEGS_E, y) for y in ALL["legs"] if y[b0] == 0) == 16

def num(v):
    return ("%g" % v)

def room(shown, end=0):
    """shown = how many arcs (longest first); end: 1 leaves marked, 2 branch node too, 3 the summing-up"""
    fig = plt.figure(figsize=(9, 7.2), dpi=100)
    fig.text(.5, .955, "Where are the middles of the arcs?", ha="center", fontsize=17, color=INK)
    fig.text(.5, .915, "pink dot: the middle of an arc.  Take its distance from the centre (dashed), square it, add up.", ha="center", fontsize=11.5, color="#555")
    for j, (name, E, P, x, col, want) in enumerate(TWO):
        left = .005 + j * .50
        fig.text(left + .245, .865, name, ha="center", fontsize=15, color=col, fontweight="bold")
        a = fig.add_axes([left + .02, .65, .45, .19]); draw_tree(a, E, P, x, col, 290)
        a.set_ylim(-.6, 2.5)
        a.set_xlim(*((-.5, 8.5) if name == "path" else (-.9, 6.9)))
        t = terms(E, x)
        for v, val in t.items():
            leaf = val <= 0
            if end >= (1 if leaf else 2):
                a.scatter(*P[v], s=600, facecolors="none", edgecolors=PINK, linewidths=2, zorder=4)
                off = (0, -.5)
                if not leaf: off = (.65, .42)
                elif P[v][1] == 2: off = (.9, 0)
                a.text(P[v][0] + off[0], P[v][1] + off[1], ("+" if val > 0 else "\u2212" if val < 0 else "") + num(abs(val)), ha="center", va="center", fontsize=12, color=PINK, fontweight="bold")
        b = fig.add_axes([left + .005, .29, .49, .34]); b.axis("off"); b.set_xlim(-.55, 8.55); b.set_ylim(-1.3, 6.3)
        b.plot([4, 4], [-.9, 6.2], color=GREY, lw=1, ls="--", zorder=1)
        nodes_on_line(b)
        order = sorted(E, key=lambda e: -abs(x[e[0]] - x[e[1]]))
        total = 0
        for i, (u, v) in enumerate(order[:shown]):
            p, q = sorted((x[u], x[v])); L = q - p; m = (p + q) / 2; h = L * .68
            fresh = i == shown - 1 and not end
            b.add_patch(Arc((m, .35), L, 2 * h, theta1=0, theta2=180, color=col, lw=2.8 if fresh else 1.5))
            b.scatter(m, .35 + h, s=70 if fresh else 40, color=PINK, zorder=5)
            total += (m - 4) ** 2
            if fresh:
                if m != 4: b.plot([4, m], [.35 + h] * 2, color=PINK, lw=2.5, zorder=4)
                fig.text(left + .245, .255, "this one: distance %s, squared %s" % (num(abs(m - 4)), num((m - 4) ** 2)), ha="center", fontsize=12, color=PINK)
        if shown == len(order): assert total == want
        fig.text(left + .245, .185, num(total), ha="center", fontsize=28, color=col, fontweight="bold")
    fig.text(.5, .195, "total", ha="center", fontsize=11, color="#555")
    if end == 0:
        pass
    else:
        fig.text(.5, .125, "A rule for every graceful labelling of a 9-node tree: the total is 9, changed only by the marked nodes.", ha="center", fontsize=11.5, color=INK)
        fig.text(.5, .083, "A leaf takes away (nothing if it is on 4).  A branch node (3 edges) adds, the more the farther its number is from 4.", ha="center", fontsize=11.5, color=INK)
    if end >= 3:
        fig.text(.255, .03, "9 \u2212 0.5 \u2212 0.5 = 8", ha="center", fontsize=15, color=BLUE, fontweight="bold")
        fig.text(.755, .03, "9 + 8 \u2212 0.5 \u2212 0.5 \u2212 0 = 16", ha="center", fontsize=15, color=ORANGE, fontweight="bold")
    return grab(fig)

frames, ms = [room(0)], [1500]
for k in range(1, N):
    frames.append(room(k)); ms.append(1100)
ms[-1] = 1600
for end, t in ((1, 2500), (2, 2500), (3, 7000)):
    frames.append(room(N - 1, end)); ms.append(t)
save("11_path_room.gif", frames, ms)
