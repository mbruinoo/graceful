"""figures/aprime_cuts.png: the two cuts of Statement A' (notes/proofs/aprime_24dec.md), each carried out and checked on a tree with 19 nodes."""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
W = "11011101101"; BLUE, ORANGE, GREY = "#2f6db5", "#d9822b", "#8a8f98"; GREEN, RED = "#2e8b57", "#c0392b"
def tree(w):
    side = [i % 2 for i in range(len(w))]; E = [(i, i + 1) for i in range(len(w) - 1)]
    for i, a in enumerate(w):
        if a == "1": E.append((i, len(side))); side.append(1 - i % 2)
    return side, E
def solve(w, pins):
    side, E = tree(w); n = len(side); S = [side.count(0), side.count(1)]; pl = {}; order = []
    for i in range(len(w)): order += [i] + [b for a, b in E if a == i and b >= len(w)]
    def go(k, sums):
        if k == n: return dict(pl)
        v = order[k]
        for p in ([pins[v]] if v in pins else range(S[side[v]])):
            if any(side[u] == side[v] and p == x for u, x in pl.items()) or any(u != v and side[u] == side[v] and x == p for u, x in pins.items()): continue
            s = [p + pl[a + b - v] for a, b in E if v in (a, b) and a + b - v in pl]
            if any(x in sums for x in s): continue
            pl[v] = p; r = go(k + 1, sums | set(s))
            if r: return r
            del pl[v]
    return go(0, frozenset())
L = len(W); side, E = tree(W); n = len(side); A = side.count(0); g = (L - 1) % 2; owner = lambda v: v if v < L else next(a for a, b in E if b == v)
def join(cut, p, q):
    x, y = W[:cut], W[cut:]; sx, _ = tree(x); sy, _ = tree(y); Gx = sx.count(g); P = sx.count((cut - 1) % 2)
    for d in range(min(P, sy.count(0))):
        a = solve(x, {0: p, cut - 1: P - 1 - d}); b = a and solve(y, {0: d, L - 1 - cut: q - Gx})
        if b: break
    else: raise SystemExit("no join")
    pl = {}; lf = {i: L + W[:i].count("1") for i in range(L)}
    for v in range(n):
        o = owner(v)
        if o < cut: pl[v] = a[o if v < L else len(x) + x[:o].count("1")]
        else: pl[v] = b[o - cut if v < L else len(y) + y[: o - cut].count("1")] + sx.count(side[v])
    num = [pl[v] if side[v] == 0 else n - 1 - pl[v] for v in range(n)]
    assert sorted(num) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n)) and num[0] == p and pl[L - 1] == q
    assert all((num[v] < A) == (side[v] == 0) for v in range(n)); return num, Gx, d
fig, ax = plt.subplots(2, 2, figsize=(16, 9.6), gridspec_kw=dict(width_ratios=[1, 1.35]))
G = side.count(g); assert g == 0
def row(r, cut, p, q, name, text):
    num, Gx, d = join(cut, p, q); col = lambda v: BLUE if owner(v) < cut else ORANGE; T, D = ax[r]
    pos = lambda v: (v, 0) if v < L else (owner(v), -1.1)
    for a, b in E:
        c = "black" if (a, b) == (cut - 1, cut) else col(a); T.plot(*zip(pos(a), pos(b)), color=c, lw=2.2, ls="--" if c == "black" else "-", zorder=1)
        x, y = sorted((num[a], num[b])); D.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .7, theta1=0, theta2=180, color=c, lw=2.6 if c == "black" else 1.6))
    for v in range(n):
        ring = GREEN if v == 0 else RED if v == L - 1 else "#333"
        for B, (x, y) in ((T, pos(v)), (D, (num[v], 0))): B.plot(x, y, "o", ms=20, mfc=col(v), mec=ring, mew=4 if v in (0, L - 1) else 1, zorder=3); B.text(x, y, num[v], color="white", ha="center", va="center", fontsize=10, fontweight="bold", zorder=4)
    T.text(0, .5, "near end", color=GREEN, ha="center", fontsize=12); T.text(L - 1, .5, "far end", color=RED, ha="center", fontsize=12); T.set_xlim(-1, L); T.set_ylim(-2.2, 2); T.set_aspect("equal"); T.axis("off"); T.set_title(name, loc="left", fontsize=13)
    D.set_xlim(-.8, n - .2); D.set_ylim(-1.2, n * .37); D.set_aspect("equal"); D.axis("off"); D.set_title(text(Gx, abs(num[cut - 1] - num[cut])), loc="left", fontsize=12)
row(0, 5, 1, 5, "Cut 1: near end on 1, far end on 5", lambda Gx, l: f"The far end is asked for 5, so cut where blue holds {Gx} nodes of its side.\nBlue takes the outer numbers, orange the inner ones; the black edge (length {l}) joins them")
row(1, 7, 1, 9, "Cut 2: near end on 1, far end on 9", lambda Gx, l: f"The far end is asked for a high number of its side (0 to {G - 1}), so cut close to it.\nThe orange piece is short, and all short pieces are checked by program. The black edge has length {l}")
fig.suptitle(f"One tree with {n} nodes, two requests, two cuts. In each linear diagram every length from 1 to {n - 1} occurs once,\nand the gap between nodes {A - 1} and {A} has every edge above it (an illustration; the statement is about larger trees)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, .95)); fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/aprime_cuts.png"), dpi=130); print("ok", n, A, G)
