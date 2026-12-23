"""Pictures for src/catpos/WRITEUP.md and the glossary: figures/catpos_halving.png, figures/catpos_even.png, figures/catpos_two_exceptions.png.  Usage (repo root): python3 src/figs/catpos_figs.py"""
import sys; sys.path[:0] = ["src/figs", "src/catpos"]
from gloss_lib import *
from solve import solve, tree
def one(ax): return ax[0] if hasattr(ax, "__len__") else ax
def labels(w, p): ad, cls = tree(w); n = len(ad); return {u: p[u] if cls[u] == 0 else n - 1 - p[u] for u in range(n)}, [(u, v) for u in range(n) for v in ad[u] if u < v]
def tree_pic(a, w, cols={}, names={}, y=0, cut=None):
    L = len(w); k = L
    for i in range(L - 1): a.plot([i, i + 1], [y, y], color="#d9480f" if cut == i + 1 else "#555", lw=3 if cut == i + 1 else 1.8, zorder=1)
    pts = [(i, y, i) for i in range(L)]
    for i in range(L):
        if w[i] == "1": a.plot([i, i], [y, y + .8], color="#555", lw=1.8, zorder=1); pts.append((i, y + .8, k)); k += 1
    for X, Y, u in pts: a.scatter([X], [Y], s=330, color=cols.get(u, "white"), edgecolor="#333", lw=1.5, zorder=2); a.text(X, Y, names.get(u, ""), ha="center", va="center", fontsize=11, zorder=3)
    a.set_aspect("equal"); a.set_xlim(-.6, L - .4); a.set_ylim(y - .45, y + (1.25 if "1" in w else .45)); a.axis("off")
# 1. halving
X, Y = "1001", "01101"; w = X + Y; v = 2; ad, cl = tree(X); P = 1; px = sum(c == (len(X) - 1) % 2 for c in cl); done = None
SX = solve(X, None, 0)[0]; SY = solve(Y, None, 0)[0]
for a_ in SX:
    for b_ in SY:
        if px - 1 - a_[3] == b_[0] == 0 and done is None: done = (a_, b_)
a_, b_ = done; cy = tree(Y)[1]; sh = [cl.count(0), cl.count(1)]; adw, cw = tree(w); p = [0] * len(cw); lx = X.count("1"); L = len(w)
for u, q in enumerate(a_): p[u if u < 4 else L + u - 4] = q
for u, q in enumerate(b_): t = u + 4 if u < 5 else L + lx + u - 5; p[t] = q + sh[cw[t]]
f, E = labels(w, p); n = len(cw); assert sorted(f.values()) == list(range(n)) and sorted(abs(f[x] - f[y]) for x, y in E) == list(range(1, n))
inX = lambda u: u < 4 or L <= u < L + lx
import matplotlib.pyplot as plt
fg, (a, b) = plt.subplots(2, 1, figsize=(13, 9.5), gridspec_kw={"height_ratios": [1, 2.6]}); col = {u: "#a5d8ff" if inX(u) else "#ffd8a8" for u in range(n)}; col[4 + v] = "#69db7c"
tree_pic(a, w, col, {4 + v: "v"}, cut=4); a.set_title("Cut a caterpillar near the middle (red edge); v lies in the right half", fontsize=14)
line(b, f, E, col, {e: (BLUE if inX(e[0]) and inX(e[1]) else "#d9480f" if inX(e[0]) != inX(e[1]) else "#e8590c") for e in E}, "The left half lies outside, the right half inside", "The two ends of the cut edge need the same number of steps to the end of their piece: here 0 and 0.\nThen v stands %d places further in than it does in its own half." % sh[cw[4 + v]], names={f[4 + v]: "v"} if False else {4 + v: "v"})
fg.savefig("figures/catpos_halving.png", dpi=130, bbox_inches="tight", facecolor="white")
# 2. evenly leafed
fg, ax = plt.subplots(2, 1, figsize=(12, 5.2)); g = "010010110100110"; tree_pic(ax[0], g, {i: "#a5d8ff" if i % 2 else "#ffd8a8" for i in range(len(g)) if g[i] == "0"}); ax[0].set_title("Evenly leafed: at most 2 bare nodes in a row, at most 3 with a leaf in a row,\nand in every stretch the bare nodes at odd (blue) and even (orange) steps differ by at most 2 in number", fontsize=12)
h = "010101011110000"; tree_pic(ax[1], h, {i: "#a5d8ff" if i % 2 else "#ffd8a8" for i in range(len(h)) if h[i] == "0"}); ax[1].set_title("Not evenly leafed: 4 orange and no blue at the start, 4 with a leaf in a row, a bare tail", fontsize=12)
fg.savefig("figures/catpos_even.png", dpi=130, bbox_inches="tight", facecolor="white")
# 3. the two exceptions
fg, ax = plt.subplots(2, 1, figsize=(12, 4.6)); tree_pic(ax[0], "0" * 17, {0: "#69db7c"}, {0: "v"}); ax[0].set_title("A. the end of a path of 4k + 1 nodes: never the middle place of its side", fontsize=12)
tree_pic(ax[1], "0111101110", {5: "#69db7c"}, {5: "v"}); ax[1].set_title("B. v has 2 neighbours, every other inner node has 3: every second place is impossible", fontsize=12)
fg.savefig("figures/catpos_two_exceptions.png", dpi=130, bbox_inches="tight", facecolor="white")
