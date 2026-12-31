"""figures/exact_B_lengths.png (Theorem A on a tree of 20 nodes) and figures/exact_B_move.png (the -1 move on a real
spider of 61 nodes).  Both recount what they draw."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "../../notes/proofs/check_exact_B"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from common import *
BL, OR, GR = "#2a78d6", "#eb6834", "#999999"
# --- Theorem A
nb = [[] for _ in range(20)]
for a, b in [(0,1),(1,2),(1,3),(2,4),(2,5),(3,6),(3,7),(4,8),(4,9),(5,10),(6,11),(6,12),(7,13),(7,14),(8,15),(11,16),(12,17),(13,18),(14,19)]:
    nb[a].append(b); nb[b].append(a)
par = depth_first(nb, 0); n = len(par); col, P, Q, x = numbering(par); w = max(cuts(par)[1:])
L = sorted(abs(x[i] - x[par[i]]) for i in range(1, n)); assert all(k <= l <= k + w - 1 for k, l in enumerate(L, 1))
kids = [[] for _ in range(n)]
for i in range(1, n): kids[par[i]].append(i)
X = [0] * n; Y = [0] * n; leaf = [0]
def place(u, d):
    Y[u] = -d
    for v in kids[u]: place(v, d + 1)
    if kids[u]: X[u] = sum(X[v] for v in kids[u]) / len(kids[u])
    else: X[u] = leaf[0]; leaf[0] += 1
place(0, 0)
fig, ax = plt.subplots(3, 1, figsize=(10, 13), gridspec_kw=dict(height_ratios=[4, 5, 4]))
a = ax[0]
for i in range(1, n): a.plot([X[i], X[par[i]]], [Y[i], Y[par[i]]], color=GR, zorder=1)
for i in range(n):
    a.plot(X[i], Y[i], "o", ms=20, color=BL if col[i] == 0 else OR); a.text(X[i], Y[i], x[i], color="w", ha="center", va="center", fontsize=10)
a.set_title("Walk through the tree, smaller branches first. Blue nodes get 0, 1, 2, … and orange nodes 19, 18, 17, … in the order met", fontsize=10.5); a.axis("off"); a.margins(.08)
a = ax[1]
for i in range(1, n):
    d = abs(x[i] - x[par[i]]); m = (x[i] + x[par[i]]) / 2; a.add_patch(Arc((m, 0), d, d, theta1=0, theta2=180, color=GR, lw=1.3))
for i in range(n):
    a.plot(x[i], 0, "o", ms=16, color=BL if col[i] == 0 else OR); a.text(x[i], 0, x[i], color="w", ha="center", va="center", fontsize=9)
a.set_xlim(-.7, n - .3); a.set_ylim(-.8, 10); a.set_aspect("equal"); a.axis("off"); a.set_title("Its linear diagram", fontsize=10.5)
a = ax[2]; ks = list(range(1, n))
a.fill_between(ks, ks, [min(n - 1, k + w - 1) for k in ks], color="#dddddd", label=f"allowed by Theorem A: k to k + {w-1}")
a.plot(ks, ks, color="k", lw=1, label="graceful: the k-th length is k"); a.plot(ks, L, "o", color="#1baf7a", label="this numbering")
a.set_xlabel("k"); a.set_ylabel("k-th shortest edge length"); a.legend(frameon=False); a.set_xticks(ks); a.set_yticks(range(1, n, 2)); a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(here, "../../figures/exact_B_lengths.png"), dpi=130); print("lengths", L, "w", w)
# --- the -1 move: spider with 3 legs grown in turn
n = 61; par = [-1] + [0 if i <= 3 else i - 3 for i in range(1, n)]; col, P, Q, x = numbering(par); nb = adjacency(par); K = 30; t = n - 1 - K
N = longer(par, x); e = N[t] - K
def tryit():
    for z in range(K, K + 6):
        if col[z]: continue
        u = z + 3; qw = -1 - (P[z] - P[K]); ww = next(i for i in range(n) if col[i] and Q[i] - Q[K] == qw)
        for r in range(K + 10, n - 4):
            if col[r] != 1 or r in (u, ww): continue
            y = x[:]; y[u], y[ww], y[r] = x[ww], x[r], x[u]
            if all(P[v] + Q[r] >= K for v in nb[ww]) and longer(par, y)[t] == N[t] - 1: return z, u, ww, r, y
z, u, ww, r, y = tryit(); assert e == 1 and longer(par, y)[t] == K
fig, ax = plt.subplots(1, 2, figsize=(12, 7), sharey=True)
low = lambda v: v - P[K]; high = lambda v: (n - 1 - v) - Q[K]
mark = {u: ("u", BL), ww: ("w′", OR), r: ("r", "#4a3aa7")}
for a, f, ttl in ((ax[0], x, f"before: {N[t]} edges longer than {t}"), (ax[1], y, f"after: {K}")):
    a.plot([-13, 13], [12, -14], color="k", lw=1)
    for i in range(1, n):
        l, h = (i, par[i]) if col[i] == 0 else (par[i], i); m = mark.get(h)
        a.plot(low(f[l]), high(f[h]), "o", ms=9 if m else 4, color=m[1] if m else "#bbbbbb", zorder=3 if m else 2)
    for v, (s, c) in mark.items():
        a.axhline(high(f[v]), color=c, lw=.7, alpha=.6); a.text(-12.6, high(f[v]) + .15, s, color=c, fontsize=13)
    a.set_xlim(-13, 13); a.set_ylim(-13, 13); a.set_title(ttl); a.set_xlabel("blue end of the edge (its number, counted from the cut)"); a.set_aspect("equal")
    a.text(-12, -12, f"longer than {t}", fontsize=10); a.text(4, 11.6, f"length {t} or less", fontsize=10)
ax[0].set_ylabel("orange end of the edge (counted down from the top, from the cut)")
fig.suptitle("Each dot is an edge. Three orange nodes u, w′, r exchange numbers (rows): u gains one long edge, w′ loses its two, r changes nothing", fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(here, "../../figures/exact_B_move.png"), dpi=130, bbox_inches="tight"); print("move", K, t, e, z, u, ww, r)
