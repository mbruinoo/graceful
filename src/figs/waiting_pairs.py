"""figures/waiting_pairs.png : a rooted tree, a labelling with one spare, and the grid P(T,v) of waiting pairs.
Builds src/pairs/pgrid.cpp into $PAIRS_BUILD; every drawn labelling is re-checked."""
import os, sys, subprocess, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pairs"))
BUILD = os.environ.setdefault("PAIRS_BUILD", "/tmp/pairs_build")
os.makedirs(BUILD, exist_ok=True)
subprocess.run(["g++", "-O2", "-w", "-o", BUILD + "/pgrid", os.path.join(HERE, "..", "pairs", "pgrid.cpp")], check=True)
import common as c
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle

leaf = ()
T = tuple(sorted([((),), ((), ())]))                  # v, two children with 1 and 2 leaves
par, _ = c.parents(T); m = len(par); N = m + 1
P = c.pairs(c.grids([T])[0])
assert (N, N) not in P

def find(a, b):
    for f in itertools.permutations([x for x in range(1, N+1) if x != a], m):
        g = (0,) + f
        d = [abs(g[i] - g[par[i-1]]) for i in range(1, m+1)]
        if len(set(d)) == m and b not in d: return g
b = min(x for x, y in P if x == y); f = find(b, b)
assert sorted(f[1:] + (b,)) == list(range(1, N+1))
assert sorted([abs(f[i]-f[par[i-1]]) for i in range(1, m+1)] + [b]) == list(range(1, N+1))
G = list(f) + [b]; edges = [(par[i-1], i) for i in range(1, m+1)] + [(0, m+1)]
assert sorted(abs(G[u]-G[w]) for u, w in edges) == list(range(1, N+1)) and sorted(G) == list(range(N+1))

fig = plt.figure(figsize=(16, 9.6))
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1], hspace=.32, wspace=.28)
BLUE, RED = "#1f4e99", "#c0392b"

# tree
ax = fig.add_subplot(gs[0, 0]); ax.axis("off")
pos = {0: (1.5, 2)}
kids = {i: [j for j in range(1, m+1) if par[j-1] == i] for i in range(m+1)}
x = [0]
def place(i, depth):
    if not kids[i]: pos[i] = (x[0], 2 - depth); x[0] += 1
    else:
        for j in kids[i]: place(j, depth+1)
        pos[i] = (sum(pos[j][0] for j in kids[i]) / len(kids[i]), 2 - depth)
place(0, 0)
pos[m+1] = (pos[0][0] + 1.4, 1.2)
for u, w in edges:
    new = w == m+1
    ax.plot(*zip(pos[u], pos[w]), color=RED if new else "black", ls="--" if new else "-", lw=2, zorder=1)
for i, (px, py) in pos.items():
    ax.scatter([px], [py], s=650, color="white", edgecolor=RED if i == m+1 else BLUE, lw=2, zorder=2)
    ax.text(px, py, str(G[i]), ha="center", va="center", fontsize=14, zorder=3)
ax.text(pos[0][0], 2.3, "v", ha="center", fontsize=14)
ax.set_xlim(-.5, max(p[0] for p in pos.values()) + .6); ax.set_ylim(-.6, 2.6)
ax.set_title(f"a tree T of {m+1} nodes, v on 0\nnumber {b} and length {b} wait; the new leaf (red) takes both", fontsize=11)

# linear diagram
ax = fig.add_subplot(gs[0, 1:3]); ax.axis("off")
for u, w in edges:
    lo, hi = sorted((G[u], G[w])); d = hi - lo; new = w == m+1
    ax.add_patch(Arc(((lo+hi)/2, 0), d, d*.8, theta1=0, theta2=180, color=RED if new else "black", lw=2, ls="--" if new else "-"))
    ax.text((lo+hi)/2, d*.4 + .08, str(d), ha="center", fontsize=12, color=RED if new else "black")
ax.plot([0, N], [0, 0], color="grey", lw=1)
for k in range(N+1):
    ax.scatter([k], [0], s=260, color="white", edgecolor=RED if k == b else BLUE, lw=2, zorder=3)
    ax.text(k, -.38, str(k), ha="center", fontsize=12, color=RED if k == b else "black")
ax.set_xlim(-.5, N+.5); ax.set_ylim(-.7, N*.4 + .6)
ax.set_title("its linear diagram: with the red leaf the labelling is graceful", fontsize=11)

def grid(ax, t, title):
    g = c.grids([t])[0]; n = len(g); S = c.pairs(g)
    for a in range(1, n+1):
        for bb in range(1, n+1):
            col = ("#e08a1e" if a == bb else BLUE) if (a, bb) in S else "#eeeeee"
            ax.add_patch(Rectangle((bb-.5, a-.5), 1, 1, facecolor=col, edgecolor="white"))
    ax.set_xlim(.5, n+.5); ax.set_ylim(.5, n+.5); ax.set_aspect("equal")
    step = 1
    ax.set_xticks(range(1, n+1, step)); ax.set_yticks(range(1, n+1, step)); ax.tick_params(labelsize=8, length=0)
    ax.set_xlabel("length b left over", fontsize=9); ax.set_ylabel("number a left over", fontsize=9)
    ax.set_title(f"{title}\n{len(S)} of {n*n} pairs", fontsize=11)

grid(fig.add_subplot(gs[0, 3]), T, "P(T, v) of the tree on the left\n(orange: a = b; corner (6,6) missing)")
def path(k): return () if k == 1 else (path(k-1),)
grid(fig.add_subplot(gs[1, 0]), path(10), "path of 10 nodes, v an end")
grid(fig.add_subplot(gs[1, 1]), tuple([leaf]*9), "star, v the centre (the fewest)")
grid(fig.add_subplot(gs[1, 2]), tuple([path(3)]*3), "spider, three legs of 3 nodes")
worst = ((tuple([leaf]*7),),)
assert c.size(worst) == 10
grid(fig.add_subplot(gs[1, 3]), worst, "fewest of the other trees to 10 nodes:\nv, one node, one node, 7 leaves")
out = os.path.join(HERE, "..", "..", "figures", "waiting_pairs.png")
fig.savefig(out, dpi=100, bbox_inches="tight"); print("wrote", out, "pairs (b,b) used b =", b)
