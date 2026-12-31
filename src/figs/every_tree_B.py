# figures/every_tree_B.png: a real tree cut into pieces, and its linear diagram filled from both ends inwards.
# The numbering comes from, and is re-checked by, notes/proofs/check_every_B/fill.py.
import os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + "/../../notes/proofs/check_every_B")
from fill import fill, errors, cut, pieces
COL = ["#2a78d6", "#d9641e", "#12875a", "#8a4bbf", "#b8860b", "#c2255c", "#3b8f9e", "#7a5230"]
# two cut nodes 0 and 1 joined by an edge; branches at each
par = [-1, 0]
def add(at, shape):
    b = len(par); par.extend(at if p < 0 else b+p for p in shape)
P2, P3, STAR, BROOM = [-1, 0], [-1, 0, 1], [-1, 0, 0, 0], [-1, 0, 1, 1]
for at, sh in ((0, STAR), (0, P2), (0, BROOM), (1, P3), (1, BROOM), (1, P2)): add(at, sh)
h = 4; n = len(par); x, sig = fill(par, h); inS = cut(par, h); C = pieces(par, inS)
lens = sorted(abs(x[v]-x[par[v]]) for v in range(1, n)); lo, hi = errors(par, x)
off = max(abs(l-k) for k, l in enumerate(lens, 1)); assert sig == 2 and sorted(x) == list(range(n))
col = ["#222222"]*n; own = [-1]*n
for i, c in enumerate(sorted(C, key=lambda c: min(c[0]+c[1]))):
    for v in c[0]+c[1]: col[v] = COL[i]; own[v] = i
chosen = {frozenset((c[2], c[3])) for c in C}
kids = [[] for _ in par]
for v in range(1, n): kids[par[v]].append(v)
pos = {}; slot = [0]
def lay(v, d):
    ks = [w for w in kids[v] if not (v == 0 and w == 1)]
    for w in ks: lay(w, d+1)
    if ks: X = sum(pos[w][0] for w in ks)/len(ks)
    else: X = slot[0]; slot[0] += 1
    pos[v] = (X, -d)
lay(0, 0); slot[0] += .6; lay(1, 0)
fig, ax = plt.subplots(2, 1, figsize=(11, 9.4), gridspec_kw={"height_ratios": [1, 1.75]})
a = ax[0]; a.axis("off")
for v in range(1, n):
    u = par[v]; e = frozenset((u, v)); inside = own[u] == own[v] >= 0
    a.plot(*zip(pos[u], pos[v]), color=col[v] if inside or e in chosen else "#222222", ls="-" if inside else (0, (4, 2)), lw=2, zorder=1)
for v in range(n):
    left = x[v] < n/2
    a.scatter(*pos[v], s=430, color=col[v] if left else "white", edgecolors=col[v], linewidths=2, zorder=2)
    a.text(*pos[v], str(x[v]), ha="center", va="center", fontsize=11, color="white" if left else col[v], zorder=3)
a.set_title(f"A tree of {n} nodes. Remove the 2 black nodes: {len(C)} pieces of at most {h} nodes are left (one colour each).\nFilled nodes get low numbers, white nodes high ones; every edge inside a piece joins the two.", fontsize=12)
a.margins(.04, .16)
a = ax[1]; a.axis("off")
for v in range(1, n):
    u = par[v]; L = abs(x[u]-x[v]); e = frozenset((u, v)); inside = own[u] == own[v] >= 0
    a.add_patch(Arc(((x[u]+x[v])/2, .45), L, L*.75, theta1=0, theta2=180, color=col[v] if inside or e in chosen else "#222222", ls="-" if inside else (0, (4, 2)), lw=1.8))
for v in range(n):
    left = x[v] < n/2
    a.scatter(x[v], 0, s=300, color=col[v] if left else "white", edgecolors=col[v], linewidths=2, zorder=2)
    a.text(x[v], 0, str(x[v]), ha="center", va="center", fontsize=10, color="white" if left else col[v], zorder=3)
a.annotate("", (n/2-1.2, -1), (1.6, -1), arrowprops=dict(arrowstyle="->", color="#555")); a.annotate("", (n/2+.2, -1), (n-.6, -1), arrowprops=dict(arrowstyle="->", color="#555"))
a.text((n-1)/2, -1.7, "each piece in turn takes the next free numbers at both ends, so its edges have about the length of what is still free", ha="center", fontsize=11, color="#333")
a.set_xlim(-.8, n-.2); a.set_ylim(-2.1, n*.375+.9)
a.set_title(f"Its linear diagram, same colours. Dashed: edges at the black nodes.\nThe k-th shortest edge has length within {off} of k, for every k.", fontsize=12)
plt.tight_layout(); plt.savefig(here + "/../../figures/every_tree_B.png", dpi=150); print(n, lens, lo, hi, off)
