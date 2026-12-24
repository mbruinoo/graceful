"""figures/sum_statement.png: one spine end on 0, the other on three different numbers, and the cut (src/catpos/SUM.md)."""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
W = "010010111"; BLUE, ORANGE, GREY, RED, GREEN = "#2f6db5", "#d9822b", "#8a8f98", "#c0392b", "#2e8b57"
def tree(w):
    L = len(w); side = [i % 2 for i in range(L)]; E = [(i, i + 1) for i in range(L - 1)]
    for i in range(L):
        if w[i] == "1": E.append((i, len(side))); side.append(1 - i % 2)
    return L, side, E
def solve(w, pins, off=0):
    """places (side by side) with all edge sums 0..n-2 different; pins: node -> place"""
    L, side, E = tree(w); n = len(side); S = [side.count(0), side.count(1)]; nb = [[] for _ in side]
    for a, b in E: nb[a].append(b); nb[b].append(a)
    order = sorted(range(n), key=lambda v: (v if v < L else next(iter(nb[v])) + .5)); pl = [-1] * n; used = [set(), set()]; sums = set()
    def go(k):
        if k == n: return True
        v = order[k]
        for p in ([pins[v]] if v in pins else range(S[side[v]])):
            if p in used[side[v]] or any(x != v and side[x] == side[v] and q == p for x, q in pins.items()): continue
            s = [p + pl[u] for u in nb[v] if pl[u] >= 0]
            if any(x in sums for x in s): continue
            pl[v] = p; used[side[v]].add(p); sums.update(s)
            if go(k + 1): return True
            pl[v] = -1; used[side[v]].discard(p); sums.difference_update(s)
        return False
    return pl if go(0) else None
def check(w, num):
    L, side, E = tree(w); n = len(side)
    assert sorted(num) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n))
    A = side.count(0); assert all((num[v] < A) == (side[v] == 0) for v in range(n))  # a gap with every edge above it
L, side, E = tree(W); n = len(side); A = side.count(0)
def numbers(pl): return [p if s == 0 else n - 1 - p for p, s in zip(pl, side)]
def diagram(ax, num, title, col=None, ecol=None):
    check(W, num)
    for a, b in E:
        x, y = sorted((num[a], num[b])); c = ecol(a, b) if ecol else GREY
        ax.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .62, theta1=0, theta2=180, color=c, lw=2.4 if c == "black" else 1.6))
    for v in range(n):
        end = v == 0 or v == L - 1; c = col(v) if col else (GREEN if v == 0 else RED if v == L - 1 else "white")
        ax.plot(num[v], 0, "o", ms=17 if end else 13, mfc=c, mec=(GREEN if v == 0 else RED) if end else "#333", mew=3 if end and col else 1.2, zorder=3)
        ax.text(num[v], 0, str(num[v]), ha="center", va="center", fontsize=9, zorder=4, color="white" if (col or end) else "black", fontweight="bold" if end else "normal")
    ax.set_xlim(-.8, n - .2); ax.set_ylim(-1.5, n * .33); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=12, loc="left")
fig, ax = plt.subplots(3, 2, figsize=(15, 11)); T = ax[0, 0]
def draw_tree(T, col, title, ecol=None):
    for a, b in E:
        P = [(v, 0) if v < L else (next(x for x, y in E if y == v), -1) for v in (a, b)]; T.plot(*zip(*P), color=ecol(a, b) if ecol else GREY, lw=2, zorder=1)
    for v in range(n):
        x, y = (v, 0) if v < L else (next(a for a, b in E if b == v), -1); T.plot(x, y, "o", ms=17, mfc=col(v), mec="#333", zorder=3)
    T.text(0, .45, "one end\nof the spine", ha="center", color=GREEN, fontsize=11); T.text(L - 1, .45, "the other end\nof the spine", ha="center", color=RED, fontsize=11)
    T.set_xlim(-1, L); T.set_ylim(-2.2, 2); T.set_aspect("equal"); T.axis("off"); T.set_title(title, fontsize=12, loc="left")
draw_tree(T, lambda v: GREEN if v == 0 else RED if v == L - 1 else "white", f"The tree: a caterpillar with {n} nodes")
CUT = 2  # outer piece = spine nodes 0..2 with their leaves
where = lambda v: v if v < L else next(a for a, b in E if b == v)
X = [v for v in range(n) if where(v) <= CUT]; Y = [v for v in range(n) if where(v) > CUT]; q = sum(side[v] == 0 for v in X)
# joined labelling: outer piece by itself, inner piece by itself, matched at the cut
wx, wy = W[:CUT + 1], W[CUT + 1:]; Lx, sx, Ex = tree(wx); Ly, sy, Ey = tree(wy); best = None
for d in range(min(sx.count(CUT % 2), sy.count(0))):
    a = solve(wx, {0: 0, CUT: sx.count(CUT % 2) - 1 - d}); b = solve(wy, {0: d, Ly - 1: 0})
    if a and b: best = (a, b); break
a, b = best; pl = [0] * n; lx = {v: i for i, v in enumerate(X)}
def leafno(w, i): return len(w) + w[:i].count("1")
for v in range(n):
    s = where(v)
    if s <= CUT: pl[v] = a[s if v < L else leafno(wx, s)]
    else: j = s - CUT - 1; pl[v] = b[j if v < L else leafno(wy, j)] + sum(side[x] == side[v] for x in X)
joined = numbers(pl); assert joined[0] == 0 and joined[L - 1] == q
spots = [(ax[0, 1], q), (ax[1, 0], q + 1), (ax[1, 1], q + 3)]
for A_, t in spots: diagram(A_, joined if t == q else numbers(solve(W, {0: 0, L - 1: t})), f"One end on 0, the other end on {t}")
cv = lambda v: BLUE if where(v) <= CUT else ORANGE
ce = lambda a, b: "black" if {a, b} == {CUT, CUT + 1} else cv(a)
draw_tree(ax[2, 0], cv, f"The cut for the number {q}: the blue piece has {q} nodes\non the side of the other end (that side is 0 to {A - 1})", ce)
ax[2, 0].text(CUT + .5, -1.75, "removed edge", ha="center", fontsize=11); ax[2, 0].plot([CUT + .5] * 2, [-1.4, .5], "--", color="black", lw=1.2)
diagram(ax[2, 1], joined, f"Blue takes 0 to {q - 1} on that side, orange starts at {q}.\nThe black edge has length {abs(joined[CUT] - joined[CUT + 1])}, the one length neither piece uses", cv, ce)
fig.suptitle("α-labellings as linear diagrams: every length from 1 to %d occurs once, and there is a gap between nodes %d and %d with every edge above it" % (n - 1, A - 1, A), fontsize=13, y=.985)
fig.tight_layout(rect=(0, 0, 1, .97)); fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/sum_statement.png"), dpi=130)
print("ok", n, A, q, joined)
