"""Picture for notes/lobster_middle_26dec.md and the glossary: figures/lobster_middle_stack.png. A lobster cut into x | N | M | y, stacked M, x, y, N from the outside in. Usage (repo root): python3 src/figs/lobster_middle.py"""
import sys, random; sys.path[:0] = ["src/figs"]
from itertools import permutations, product
from gloss_lib import *
def tree(w, s):  # spine nodes, sides, edges of a word whose first spine node is on side s
    sp, side, E = [], [], []
    for c in w:
        v = len(side); side.append(s)
        if sp: E.append((sp[-1], v))
        sp.append(v)
        if c > "0": side.append(1 - s); E.append((v, v + 1))
        if c == "2": side.append(s); E.append((v + 1, v + 2))
        s = 1 - s
    return sp, side, E
def labs(w, s):  # all placements: places 0.. on each side, edge sums 0..n-2 once each
    sp, side, E = tree(w, s); n = len(side); I = [[v for v in range(n) if side[v] == t] for t in (0, 1)]; out = []
    for P in permutations(range(len(I[0]))):
        for Q in permutations(range(len(I[1]))):
            at = {**dict(zip(I[0], P)), **dict(zip(I[1], Q))}
            if sorted(at[u] + at[v] for u, v in E) == list(range(n - 1)): out.append(at)
    return sp, side, E, out
random.seed(4)
def find():
    while True:
        W = ["1"] + ["".join(random.choice("012") for _ in range(3)) for _ in range(3)]
        if "000" in "".join(W) or any(len(tree(w, 0)[1]) > 7 for w in W): continue
        T, s = [], 0
        for w in W: T.append(labs(w, s)); s = (s + len(w)) % 2
        c = [[t[1].count(0), t[1].count(1)] for t in T]; order = [2, 0, 3, 1]; lo = {}; a = [0, 0]; N = []
        for i in order: lo[i] = a[:]; a = [a[0] + c[i][0], a[1] + c[i][1]]; N.append(sum(a) - 1)
        if s == 1: continue
        for L in product(*[t[3] for t in T]):
            e = lambda i, k: L[i][T[i][0][k]] + lo[i][T[i][1][T[i][0][k]]]
            if sorted(e(i, -1) + e(i + 1, 0) for i in range(3)) == N[:3] and e(0, 0) >= 2 and e(3, -1) >= 2: return W, T, L, lo, a
W, T, L, lo, tot = find(); n = sum(tot); f, E, side = {}, [], {}; col = ["#c0392b", BLUE, "#9aa5b1", "#2e8b57"]; nc, ec = {}, {}; last = None
for i, (sp, sd, ed, _) in enumerate(T):
    for v in range(len(sd)):
        p = L[i][v] + lo[i][sd[v]]; f[(i, v)] = p if sd[v] == 0 else n - 1 - p; nc[(i, v)] = col[i]
    for u, v in ed: E.append(((i, u), (i, v))); ec[E[-1]] = col[i]
    if last: E.append((last, (i, sp[0]))); ec[E[-1]] = "#e69f00"
    last = (i, sp[-1])
assert sorted(f.values()) == list(range(n)) and sorted(abs(f[u] - f[v]) for u, v in E) == list(range(1, n))
idx = {v: k for k, v in enumerate(f)}; g = {idx[v]: f[v] for v in f}; E2 = [(idx[u], idx[v]) for u, v in E]
fg, ax = fig(1, 15, 7); a = ax[0] if hasattr(ax, "__len__") else ax
line(a, g, E2, {idx[v]: nc[v] for v in nc}, {(idx[u], idx[v]): ec[u, v] for u, v in ec}, "One lobster cut into four pieces, each labelled by itself, then stacked",
     f"Order along the spine: x (red), N (blue), M (grey), y (green). Order from the outside in: M, x, y, N. {n} nodes.\nThe three cut edges (orange) get exactly the lengths the pieces leave free. Spine ends on {f[(0,0)]} and {f[last]}.", names={idx[(0, 0)]: "first", idx[last]: "last"})
fg.savefig("figures/lobster_middle_stack.png", dpi=130, bbox_inches="tight", facecolor="white"); print(W, n, f)
