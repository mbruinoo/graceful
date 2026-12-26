"""The commonest cut of src/catpos/INNER3.md (layout I) on one small caterpillar: the long piece lies next to v and gets the lowest places, then the short piece with v, then the left end, then the right end.
Pieces are searched, the result is tested here. Output: figures/inner_direct.png. Based on three_pieces.py."""
import random
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
NAMES = ["left end", "long piece", "short piece with v", "right end"]; COL = ["#8a8a8a", "#2a6fb0", "#d1495b", "#3a9a5b"]; VB = 1    # v = middle spine node of B
def sides(w):
    s = [0, 0]
    for i, a in enumerate(w): s[i % 2] += 1; s[1 - i % 2] += a == "1"
    return s
def labs(w):
    S, L, out = sides(w), len(w), []
    def go(i, st, lf, use, sums):
        if i == L: out.append((st[:], lf[:])); return
        d = i % 2
        for p in range(S[d]):
            if (d, p) in use or (i and p + st[-1] in sums): continue
            s2 = sums | ({p + st[-1]} if i else set()); u2 = use | {(d, p)}
            if w[i] == "0": go(i + 1, st + [p], lf + [None], u2, s2); continue
            for q in range(S[1 - d]):
                if (1 - d, q) not in u2 and p + q not in s2: go(i + 1, st + [p], lf + [q], u2 | {(1 - d, q)}, s2 | {p + q})
    go(0, [], [], frozenset(), frozenset()); return out
def glue(x, a, y, b, low):                                             # x left of y in the word; low: x gets the lower places
    A = sides(x); B = sides(y)[::-1] if len(x) % 2 else sides(y); zs = (len(x) - 1) % 2
    z, u = a[0][-1], b[0][0]
    if (A[zs] - 1 - z != u) if low else (B[1 - zs] - 1 - u != z): return None
    up = lambda v, k: None if v is None else v + k; o = len(x)
    st = [v + (0 if low else B[i % 2]) for i, v in enumerate(a[0])] + [v + (A[(i + o) % 2] if low else 0) for i, v in enumerate(b[0])]
    lf = [up(v, 0 if low else B[1 - i % 2]) for i, v in enumerate(a[1])] + [up(v, A[1 - (i + o) % 2] if low else 0) for i, v in enumerate(b[1])]
    return st, lf
random.seed(5); best = None; bank = {}; t0 = __import__("time").time()
XS = ["1101", "1011", "111", "1110", "10101", "11011"]; YS = ["11011", "1111", "110101", "101011", "11101", "10111"]    # each end needs enough nodes on the side it answers on
while not best and __import__("time").time() - t0 < 40:                 # choose small pieces until the fixed order fits
    W = [random.choice(XS), random.choice(["10101", "1011", "1101", "1001"]), random.choice(["101", "110", "011"]), random.choice(YS)]; w = "".join(W); n = len(w) + w.count("1")
    if "000" in w or not 20 <= n <= 29: continue
    iv = len(W[0]) + len(W[1]) + VB; P = [bank.setdefault(q, labs(q)) for q in W]
    if not all(P): continue
    join = lambda A, B, x, y, low: [c for c in (glue(x, p, y, q, low) for p in random.sample(A, min(150, len(A))) for q in random.sample(B, min(150, len(B)))) if c]
    c = join(P[1], P[2], W[1], W[2], True)                             # the long piece goes below the short piece
    c = join(P[0], c, W[0], W[1] + W[2], False) if c else []           # the left end goes above both
    c = [q for q in join(c, P[3], W[0] + W[1] + W[2], W[3], True) if 0 < q[0][iv] < sides(w)[iv % 2] - 1]     # the right end goes above
    if c: best = c[0]
st, lf = best; blk = [k for k, q in enumerate(W) for _ in q]; pos = lambda s, p: p if s == 0 else n - 1 - p
E = [(i, i + 1) for i in range(len(w) - 1)]; num = [pos(i % 2, st[i]) for i in range(len(w))]; leaf = [None if q is None else pos(1 - i % 2, q) for i, q in enumerate(lf)]
arcs = [(num[i], num[j], COL[blk[i]] if blk[i] == blk[j] else "black") for i, j in E] + [(num[i], leaf[i], COL[blk[i]]) for i in range(len(w)) if leaf[i] is not None]
assert sorted(num + [q for q in leaf if q is not None]) == list(range(n)) and sorted(abs(a - b) for a, b, _ in arcs) == list(range(1, n))
fig, (T, D) = plt.subplots(2, 1, figsize=(14, 9.4), gridspec_kw=dict(height_ratios=[1, 2.1]))
def dot(ax, x, y, k, t, v=False): ax.plot(x, y, "o", ms=20, color=COL[k], mec="black" if v else COL[k], mew=2.6, zorder=3); ax.text(x, y, t, color="white", ha="center", va="center", fontsize=10, weight="bold", zorder=4)
for i, j in E: T.plot([i, j], [0, 0], color=COL[blk[i]] if blk[i] == blk[j] else "black", lw=2, ls="-" if blk[i] == blk[j] else (0, (2, 2)), zorder=1)
for i in range(len(w)):
    if leaf[i] is not None: T.plot([i, i], [0, -1], color=COL[blk[i]], lw=2, zorder=1); dot(T, i, -1, blk[i], leaf[i])
    dot(T, i, 0, blk[i], num[i], i == iv)
for k in range(4): T.text(sum(i for i in range(len(w)) if blk[i] == k) / len(W[k]), .55, NAMES[k], ha="center", fontsize=12, weight="bold", color=COL[k])
T.text(iv - .27, -.42, "v", ha="center", fontsize=15, weight="bold"); T.set_xlim(-.7, len(w) - .3); T.set_ylim(-1.5, 1.5); T.set_aspect("equal"); T.axis("off"); T.set_title("The tree, cut into four pieces at the dotted edges. v is the ringed node.", fontsize=12)
for a, b, c in arcs: D.add_patch(Arc(((a + b) / 2, 0), abs(a - b), abs(a - b) * .62, theta1=0, theta2=180, color=c, lw=2.4 if c == "black" else 1.6, ls=(0, (2, 2)) if c == "black" else "-"))
for i in range(len(w)):
    dot(D, num[i], 0, blk[i], num[i], i == iv)
    if leaf[i] is not None: dot(D, leaf[i], 0, blk[i], leaf[i])
D.text(num[iv], -1.25, "v", ha="center", fontsize=15, weight="bold"); D.set_xlim(-.8, n - .2); D.set_ylim(-1.6, n * .32); D.set_aspect("equal"); D.axis("off")
D.set_title(f"The four pieces put together: every edge length 1 to {n - 1} once", fontsize=12)
fig.tight_layout(); fig.savefig("figures/inner_direct.png", dpi=140); print("v on", num[iv], "of", n)
