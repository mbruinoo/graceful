"""figures/path_mean.png: one reversal step of the proof in notes/path_mean.md on a real pair of trees with 9 nodes,
and the chance of missing each length on 12 nodes.  Every statement drawn is re-checked here.
python3 src/figs/path_mean.py <avoid binary>   (the binary: src/shiftorder/path_mean/avoid.cpp)"""
import sys, os, subprocess
from itertools import permutations
from math import factorial
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "src", "shiftorder"))
from trees import *
B, O, G, K = "#2166ac", "#d9730d", "#8a8a8a", "#222222"
pos = {"x": (0, 0), "m": (1, 0), "y": (2, 0)}
U = ["u", "p"]; V = ["v", "q"]; col = dict(u=B, p=B, w=B, v=O, q=O, r=O, x=K, y=K, m=G)
inner = [("x", "m"), ("m", "y"), ("u", "w"), ("v", "r")]
both = inner + [("y", a) for a in U + V]                                      # both bundles on y
one = inner + [("y", a) for a in U] + [("x", a) for a in V]                   # one bundle on each
names = list("xymupwvqr"); n = 9; d = 2
strands = [[0, 2, 4, 6, 8], [1, 3, 5, 7]]
def lens(E, at): return sorted(abs(at[a] - at[b]) for a, b in E)
def find():
    for perm in permutations(range(n)):
        at = dict(zip(names, perm))
        if at["x"] != 4 or at["u"] != 2 or at["v"] != 6 or at["y"] not in (3, 5): continue
        if d in lens(both, at): continue
        who = {s: a for a, s in at.items()}
        S = [6, 8] + ([1] if at["y"] == 3 else [7])                           # orange side of x, then that side of y read inwards
        new = dict(at)
        for s, a in zip(S, [who[s] for s in S][::-1]): new[a] = s
        if d in lens(one, new) or len({abs(at[a] - at[b]) for a, b in both}) < 4: continue
        if at["y"] == 5: return at, new, S
at, new, S = find()
assert d not in lens(both, at) and d not in lens(one, new)
fig = plt.figure(figsize=(13, 11.2)); gs = fig.add_gridspec(4, 2, height_ratios=[1.25, .95, 1.25, 1.75], hspace=.42, wspace=.12)
def drawtree(ax, E, at, title):
    P = dict(x=(0, 0), m=(1.2, 0), y=(2.4, 0))
    f = lambda c, side: (P[c][0] + side, 0)
    if ("y", "v") in E: P.update(u=(1.9, .8), w=(1.3, 1.35), p=(2.9, .8), v=(1.9, -.8), r=(1.3, -1.35), q=(2.9, -.8))
    else: P.update(u=(2.9, .8), w=(3.6, 1.35), p=(3.4, 0), v=(-.5, -.8), r=(-1.2, -1.35), q=(-1, 0))
    for a, b in E:
        c = col[b] if b in col and b not in "xym" else G
        ax.plot(*zip(P[a], P[b]), color=c, lw=2.4, zorder=1)
    for a in P:
        ax.scatter(*P[a], s=330, color=col[a], zorder=2); ax.text(*P[a], str(at[a]), color="w", ha="center", va="center", fontsize=12, weight="bold", zorder=3)
    for a in P:
        dx, dy = (-.42, .12) if a in "wurv" and ("y", "v") in E else (0, -.6) if a == "m" else (0, .36)
        if a in "xy": dx, dy = (-.36, .3) if a == "y" else (0, .36)
        if a in "pq" and ("y", "v") in E: dx, dy = .45, -.12
        ax.text(P[a][0] + dx, P[a][1] + dy, a, ha="center", fontsize=12, style="italic")
    ax.set_xlim(-1.7, 4.2); ax.set_ylim(-1.8, 2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=12.5)
def drawstrands(ax, at, mark):
    who = {s: a for a, s in at.items()}
    for j, st in enumerate(strands):
        for i, s in enumerate(st):
            X, Y = i + .5 * j, -j * 1.35
            if i: ax.plot([X - 1, X], [Y, Y], color="#bbbbbb", lw=2, zorder=0)
            a = who[s]; ax.scatter(X, Y, s=330, color=col[a], zorder=2); ax.text(X, Y, str(s), color="w", ha="center", va="center", fontsize=12, weight="bold", zorder=3)
            ax.text(X, Y + .5, a, ha="center", fontsize=12, style="italic")
            if s in S: ax.scatter(X, Y, s=820, facecolors="none", edgecolors="#111111", lw=1.6, ls="--" , zorder=1)
    ax.set_xlim(-.7, 4.7); ax.set_ylim(-1.8, .8); ax.axis("off"); ax.set_title(mark, fontsize=11.5)
def drawline(ax, E, at, title):
    for a, b in E:
        l, r = sorted((at[a], at[b])); c = col[b] if b not in "xym" else G
        ax.add_patch(Arc(((l + r) / 2, 0), r - l, (r - l) * .62, theta1=0, theta2=180, color=c, lw=2.2))
    for a, s in at.items():
        ax.scatter(s, 0, s=330, color=col[a], zorder=3); ax.text(s, 0, str(s), color="w", ha="center", va="center", fontsize=11, weight="bold", zorder=4)
        if 1: ax.text(s, -.62, a, ha="center", fontsize=12, style="italic")
    ax.set_xlim(-.6, 8.6); ax.set_ylim(-.9, 2.75); ax.axis("off"); ax.set_title(title, fontsize=11.5)
L = lambda E, a: ", ".join(map(str, lens(E, a)))
drawtree(fig.add_subplot(gs[0, 0]), both, at, "Both bundles on y")
drawtree(fig.add_subplot(gs[0, 1]), one, new, "One bundle on each (nearer the path)")
drawstrands(fig.add_subplot(gs[1, 0]), at, "Places two apart, joined in grey:\nx has a blue and an orange neighbour beside it")
drawstrands(fig.add_subplot(gs[1, 1]), new, "The circled places read backwards (v, q, r becomes r, q, v):\nx has blue beside it, y has orange")
drawline(fig.add_subplot(gs[2, 0]), both, at, "Linear diagram: no edge of length 2   (lengths %s)" % L(both, at))
drawline(fig.add_subplot(gs[2, 1]), one, new, "Linear diagram: still no edge of length 2   (lengths %s)" % L(one, new))
ax = fig.add_subplot(gs[3, :]); n = 12
T = [("path", path(n), B), ("end leaf moved one in", canon(adj_of(n, [(i, i + 1) for i in range(n - 2)] + [(1, n - 1)])), "#1b9e77"),
     ("two stars joined at their centres", canon(adj_of(n, [(0, 1)] + [(i % 2, i) for i in range(2, n)])), O), ("star", canon(adj_of(n, [(0, i) for i in range(1, n)])), "#7b3294")]
out = subprocess.run([sys.argv[1]], input="".join(line(s) + "\n" for _, s, _ in T), capture_output=True, text=True, check=True).stdout.splitlines()
prev = None
for (name, s, c), l in zip(T, out):
    y = [int(a) / factorial(n) for a in l.split()]; ax.plot(range(1, n), y, marker="o", color=c, lw=2, ms=5, ls="--" if name == "path" else "-", zorder=5 if name == "path" else 2, label="%s: %.2f different lengths on average" % (name, n - 1 - sum(y)))
    assert prev is None or all(a >= b - 1e-12 for a, b in zip(prev, y)); prev = y
ax.set_xticks(range(1, n)); ax.set_xlabel("length d", fontsize=11); ax.set_ylabel("chance that no edge has length d", fontsize=11); ax.legend(frameon=False, fontsize=11)
ax.set_title("12 nodes, numbers 0 to 11 put on at random: the path misses each length most often", fontsize=12.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.savefig(os.path.join(ROOT, "figures", "path_mean.png"), dpi=110, bbox_inches="tight"); print(at, new, S)
