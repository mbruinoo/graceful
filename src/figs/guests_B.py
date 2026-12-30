# Picture for notes/proofs/guests_B_29dec.md: the block scheme, and beside it one real small tree stacked that way.
# The labellings of the six pieces are found here by trying all; the whole tree is then re-checked from the definition.
# (The pieces are far smaller than the theorem asks: the picture shows the stacking, not the theorem's sizes.)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
from matplotlib.patches import Rectangle, Arc
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
C  = {"A0": "#5b9bd5", "X1": "#f0a93b", "b": "#6fbf6f", "a": "#b08bd0", "X2": "#e57373", "A2": "#9a9a9a"}
Lt = {"A0": "#cfe3f6", "X1": "#fde3b3", "b": "#d8eed3", "a": "#e6d8f0", "X2": "#f4c6c3", "A2": "#e2e2e2"}
ORDER = list(C)
# pieces: (number of nodes, edges, first node, last node). Runs: a spine with leaves. Guests: u is first = last.
def run(word):
    """a run: a spine; letter 0 bare, 1 a leaf, 2 a leg of 2 nodes"""
    E, sp, n = [], [], 0
    for c in word:
        v = n; n += 1
        if sp: E.append((sp[-1], v))
        sp.append(v)
        if c: E.append((v, n)); n += 1
        if c == 2: E.append((n - 1, n)); n += 1
    return (n, E, 0, sp[-1])
PIECE = {"A0": run((0, 0, 1)),
         "X1": (5, [(0, 1), (0, 2), (2, 3), (2, 4)], 1, 1),     # u = node 1
         "b":  run((0, 0, 1, 0)),
         "a":  run((1, 1)),
         "X2": (5, [(0, 1), (1, 2), (1, 3), (1, 4)], 0, 0),     # a star hung by a leaf
         "A2": run((2, 0, 1, 0))}

# one tree: global ids, two colours
node, E, part, N = {}, [], [], 0
for k in ORDER:
    node[k] = list(range(N, N + PIECE[k][0])); N += PIECE[k][0]; part += [k] * PIECE[k][0]
    E += [(node[k][x], node[k][y]) for x, y in PIECE[k][1]]
first = {k: node[k][PIECE[k][2]] for k in ORDER}; last = {k: node[k][PIECE[k][3]] for k in ORDER}
JOIN = [(last[x], first[y]) for x, y in zip(ORDER, ORDER[1:])]; E += JOIN
adj = {v: [] for v in range(N)}
for x, y in E: adj[x].append(y); adj[y].append(x)
col = {0: 0}; todo = [0]
for v in todo:
    for w in adj[v]:
        if w not in col: col[w] = 1 - col[v]; todo.append(w)
assert len(col) == N and len(E) == N - 1
size = {k: [sum(col[v] == c for v in node[k]) for c in (0, 1)] for k in ORDER}

def labellings(k):
    """every alpha-labelling of a piece, in places"""
    ns = node[k]; ed = [(x, y) for x, y in E if part[x] == k and part[y] == k]; pl = {}
    def rec(i, used, sums):
        if i == len(ns): yield dict(pl); return
        v = ns[i]
        for p in range(size[k][col[v]]):
            if (col[v], p) in used: continue
            new = [p + pl[x if y == v else y] for x, y in ed if v in (x, y) and (x if y == v else y) in pl]
            if len(set(new)) < len(new) or sums & set(new): continue
            pl[v] = p; yield from rec(i + 1, used | {(col[v], p)}, sums | set(new)); del pl[v]
    yield from rec(0, frozenset(), frozenset())
ALL = {k: list(labellings(k)) for k in ORDER}
depth = lambda k, f, v: size[k][col[v]] - 1 - f[v]

def pick(k, lo=None, hi=None):
    for f in ALL[k]:
        if (lo is None or f[first[k]] == lo) and (hi is None or depth(k, f, last[k]) == hi): return f
def build():
    for f1 in ALL["X1"]:
        pi1, d1 = f1[first["X1"]], depth("X1", f1, first["X1"])
        for f2 in ALL["X2"]:
            pi2, d2 = f2[first["X2"]], depth("X2", f2, first["X2"])
            if not (pi1 < d1 and pi2 < d2): continue
            for p in range(5):
                for e in range(5):
                    fs = {"A0": pick("A0", p, pi1), "X1": f1, "b": pick("b", d1, 1), "a": pick("a", 1, pi2),
                          "X2": f2, "A2": pick("A2", d2, e)}
                    if all(fs.values()): return fs, dict(p=p, e=e, pi1=pi1, d1=d1, pi2=pi2, d2=d2)
    raise SystemExit("no example")
fs, V = build()

# stack: raise each block's places by the nodes of that colour below it; then number the line
place, off = {}, [0, 0]
for k in ORDER:
    for v in node[k]: place[v] = fs[k][v] + off[col[v]]
    off = [off[0] + size[k][0], off[1] + size[k][1]]
f = {v: place[v] if col[v] == 0 else N - 1 - place[v] for v in range(N)}
assert sorted(f.values()) == list(range(N))
assert sorted(abs(f[x] - f[y]) for x, y in E) == list(range(1, N))
assert all((f[x] < off[0]) != (f[y] < off[0]) for x, y in E)
print("re-checked: graceful, alpha;", N, "nodes;", V)

fig = plt.figure(figsize=(15, 14))
gs = fig.add_gridspec(3, 1, height_ratios=[4.4, 3.2, 6.4], hspace=0.08)
# 1. the scheme
ax = fig.add_subplot(gs[0]); x = 0
width = dict(A0=2.6, X1=1.4, b=2.0, a=2.0, X2=1.4, A2=2.6)
ends = dict(A0=("place p", "depth π1"), X1=("", ""), b=("place δ1", "depth 1"), a=("place 1", "depth π2"), X2=("", ""), A2=("place δ2", "depth e"))
for i, k in enumerate(ORDER):
    w, y = width[k], i * 0.62
    ax.add_patch(Rectangle((x, y), w, 0.62, color=C[k]))
    ax.text(x + w / 2, y + 0.31, k, ha="center", va="center", fontsize=14)
    lo, hi = ends[k]
    if lo: ax.text(x + 0.05, y - 0.06, lo, fontsize=11, va="top")
    if hi: ax.text(x + w - 0.05, y + 0.68, hi, fontsize=11, va="bottom", ha="right")
    if i < 5: ax.plot([x + w - 0.04, x + w + 0.04], [y + 0.45, y + 0.8], color="black", lw=2, ls=(0, (2, 1)))
    x += w
ax.text(0, 4.15, "Each piece has its own α-labelling; stacked on the two sides, lowest first.\n"
        "An edge joining two neighbouring blocks gets the one missing sum when  depth below = place above.", fontsize=13, va="bottom")
ax.text(6.6, 0.5, "X1, X2: guests, u on place π, at depth δ\nA0, b, a, A2: runs; b a is one run cut in two", fontsize=12)
ax.set_xlim(-0.2, x + 0.2); ax.set_ylim(-0.35, 5.0); ax.axis("off")
# 2. the tree: the spine left to right, everything else below
ax = fig.add_subplot(gs[1])
def path(x, y, came=None):
    if x == y: return [x]
    for w in adj[x]:
        if w != came:
            r = path(w, y, x)
            if r: return [x] + r
spine = path(first["A0"], last["A2"])
pos = {v: (i * 1.15, 0) for i, v in enumerate(spine)}
def below(v, x, y):
    kids = [w for w in adj[v] if w not in pos]
    for j, w in enumerate(kids):
        pos[w] = (x + (j - (len(kids) - 1) / 2) * 0.66, y - 0.9); below(w, *pos[w])
for v in spine: below(v, *pos[v])
def style(x, y):
    same = part[x] == part[y]
    return dict(color=C[part[x]] if same else "black", lw=4 if same else 2.6, ls="-" if same else (0, (2, 1.2)))
for x, y in E: ax.plot(*zip(pos[x], pos[y]), zorder=1, **style(x, y))
for v in range(N):
    ax.scatter(*pos[v], s=560, color=C[part[v]], edgecolor="black", lw=1, zorder=3)
    ax.text(*pos[v], f[v], ha="center", va="center", fontsize=12, fontweight="bold", zorder=4)
for k in ("X1", "X2"):
    ax.text(pos[first[k]][0], 0.34, "u", ha="center", fontsize=15, color="#c0392b")
low = min(y for _, y in pos.values())
for k in ORDER:
    xs = [pos[v][0] for v in node[k]]
    ax.text((min(xs) + max(xs)) / 2, low - 0.55, k, ha="center", fontsize=13, bbox=dict(fc=Lt[k], ec="none", pad=3))
ax.set_title("One real tree of %d nodes, same colours \n(runs far shorter than the theorem asks; guests this small would not need the run cut)" % N, fontsize=14)
ax.set_ylim(low - 0.8, 0.75); ax.set_aspect("equal"); ax.axis("off")
# 3. its linear diagram
ax = fig.add_subplot(gs[2])
at = {x: v for v, x in f.items()}; s = 0
while s < N:
    t = s
    while t + 1 < N and part[at[t + 1]] == part[at[s]] and col[at[t + 1]] == col[at[s]]: t += 1
    ax.add_patch(Rectangle((s - .5, -1.7), t - s + 1, 2.3, fc=Lt[part[at[s]]], ec="white", lw=2, zorder=0))
    ax.text((s + t) / 2, -1.25, part[at[s]], ha="center", va="center", fontsize=13); s = t + 1
for x, y in E:
    a, b = sorted((f[x], f[y])); st = style(x, y); st["lw"] = 2.4
    ax.add_patch(Arc(((a + b) / 2, 0), b - a, (b - a) * .62, theta1=0, theta2=180, zorder=1, **st))
for x in range(N):
    ax.scatter(x, 0, s=420, color=C[part[at[x]]], edgecolor="black", lw=1, zorder=3)
    ax.text(x, 0, x, ha="center", va="center", fontsize=11, fontweight="bold", zorder=4)
ax.set_title("The same labelling as a linear diagram: low blocks at the two outer ends, high blocks in the middle;\n"
             "each block's arcs form one band of lengths, and a dotted arc is an edge joining two blocks", fontsize=13)
ax.set_xlim(-.8, N - .2); ax.set_ylim(-1.8, N * .31); ax.set_aspect("equal"); ax.axis("off")
plt.savefig(os.path.join(root, "figures/guests_B.png"), dpi=100, bbox_inches="tight", facecolor="white")
