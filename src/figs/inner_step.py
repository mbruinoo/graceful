"""The free-neighbour cut: v is asked for one place in the right piece y; its neighbour u at the cut lands anywhere, and x can always answer.
Two real labellings of one tree with v on the same place (searched and tested here). Output: figures/inner_step.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
X, Y, SV = "1101", "1011", 2                        # w = X|Y; v = step SV of Y (from 0)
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
from itertools import product
def fits(X):                                        # z takes every place in x, and u's side of y is no longer than z's side of x
    A, B = sides(X), sides(Y)[::-1] if len(X) % 2 else sides(Y); zs = (len(X) - 1) % 2
    return B[1 - zs] <= A[zs] and {l[0][-1] for l in labs(X)} == set(range(A[zs]))
X = next(x for L in (4, 5, 6) for x in map("".join, product("10", repeat=L)) if "000" not in x and x.count("1") > 1 and fits(x))
A = sides(X); zs = (len(X) - 1) % 2; P = A[zs]; lx = {l[0][-1]: l for l in labs(X)}
ys = {}
for l in labs(Y): ys.setdefault(l[0][SV], {}).setdefault(l[0][0], l)
t = max(ys, key=lambda k: len(ys[k])); us = sorted(ys[t]); us = [us[0], us[-1]]; assert us[0] != us[1]
w = X + Y; n = len(w) + w.count("1"); fig, ax = plt.subplots(2, 1, figsize=(10, 6.6))
for a, d in zip(ax, us):
    l1, l2 = lx[P - 1 - d], ys[t][d]; st, lf = [], []
    for i in range(len(w)):
        j = i - len(X); s, f = (l1[0][i], l1[1][i]) if j < 0 else (l2[0][j] + A[i % 2], None if l2[1][j] is None else l2[1][j] + A[1 - i % 2]); st.append(s); lf.append(f)
    pos = lambda side, p: p if side == 0 else n - 1 - p
    E = [(pos(i % 2, st[i]), pos((i + 1) % 2, st[i + 1]), "x" if i + 1 < len(X) else "cut" if i + 1 == len(X) else "y") for i in range(len(w) - 1)]
    E += [(pos(i % 2, st[i]), pos(1 - i % 2, lf[i]), "x" if i < len(X) else "y") for i in range(len(w)) if lf[i] is not None]
    assert sorted(abs(p - q) for p, q, _ in E) == list(range(1, n)); C = {"x": "#8a8a8a", "y": "#2a6fb0", "cut": "#d1495b"}
    for p, q, k in E: a.add_patch(Arc(((p + q) / 2, 0), abs(p - q), abs(p - q) * .62, theta1=0, theta2=180, color=C[k], lw=2.4 if k == "cut" else 1.6))
    own = {}
    for i in range(len(w)):
        k = "x" if i < len(X) else "y"; own[pos(i % 2, st[i])] = k
        if lf[i] is not None: own[pos(1 - i % 2, lf[i])] = k
    for p in range(n): a.plot(p, 0, "o", ms=9, color=C[own[p]], zorder=3); a.text(p, -.85, str(p), ha="center", va="center", fontsize=10)
    iv, iu, iz = len(X) + SV, len(X), len(X) - 1
    for i, nm in ((iv, "v"), (iu, "u"), (iz, "z")): a.text(pos(i % 2, st[i]), -1.75, nm, ha="center", va="center", fontsize=13, weight="bold", color=C["x" if nm == "z" else "y"])
    a.set_xlim(-.7, n - .3); a.set_ylim(-2.3, n * .32); a.axis("off"); a.set_aspect("equal")
    a.set_title(f"v on {pos(iv % 2, st[iv])}, its neighbour at the cut, u, lands on {pos(iu % 2, st[iu])}; z answers from {pos(iz % 2, st[iz])}", fontsize=12)
fig.text(.5, .02, "One tree, cut at the red edge into a grey piece and a blue piece. Only v's place is asked for.\nWherever u lands inside the blue piece, the grey piece has a labelling that fits.", ha="center", fontsize=11)
fig.subplots_adjust(hspace=.12, top=.94, bottom=.12); fig.savefig("figures/inner_step.png", dpi=140)
