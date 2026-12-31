# figures/even_branches.png: a real tree numbered by src/blurred/even.py, its linear diagram, and the measured errors.
import os, sys, re, random, math
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here+"/../blurred")
import even as E
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
par = [-1, 0, 1]
def leg(u, g):
    for _ in range(g): par.append(u); u = len(par)-1
for u, gs in ((0, (2, 2, 2, 1, 1)), (1, (1, 1)), (2, (2, 1, 2, 1))): [leg(u, g) for g in gs]
h = 3; n = len(par); spine, L, dep, d = E.parts(par, h); S, PI, PP = E.fluid(n, spine, L, dep)
E.signed_tags.dep = dep; tag, side, *_ = E.signed_tags(n, spine, L, S, PI, PP, True)
x = E.place(par, spine, L, dep, S, tag, side); lens = sorted(abs(x[v]-x[par[v]]) for v in range(1, n))
off = max(abs(k-l) for k, l in enumerate(lens, 1)); assert sorted(x) == list(range(n)) and spine == [0, 1, 2]
pal = {0: "#2a78d6", 1: "#12875a", 2: "#d9641e"}; own = list(range(n))
for v in range(3, n): own[v] = own[par[v]] if own[par[v]] < 3 else par[v]
col = [pal[o] for o in own]
fig = plt.figure(figsize=(12, 9.6)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], width_ratios=[1.15, 1])
a = fig.add_subplot(gs[0, 0]); a.axis("off"); pos = {0: (2.2, 0), 1: (6.3, 0), 2: (9.7, 0)}; X = {0: 0, 1: 5.8, 2: 8}
for v in range(3, n):
    if par[v] < 3: pos[v] = (X[par[v]], -1); X[par[v]] += 1.1
    else: pos[v] = (pos[par[v]][0], -2)
for v in range(1, n): a.plot(*zip(pos[v], pos[par[v]]), color="#222" if v < 3 else col[v], lw=3 if v < 3 else 1.8, zorder=1)
b = fig.add_subplot(gs[1, :]); b.axis("off")
for v in range(1, n):
    l = abs(x[v]-x[par[v]]); b.add_patch(Arc(((x[v]+x[par[v]])/2, .45), l, l*.55, theta1=0, theta2=180, color="#222" if v < 3 else col[v], lw=2.6 if v < 3 else 1.6, ls="-" if v < 3 or par[v] < 3 else (0, (2, 2))))
for v in range(n):
    for ax, p in ((a, pos[v]), (b, (x[v], 0))):
        ax.scatter(*p, s=380 if ax is a else 330, color=col[v] if v < 3 else "white", edgecolors=col[v], linewidths=2, zorder=2)
        ax.text(*p, str(x[v]), ha="center", va="center", fontsize=10.5, color="white" if v < 3 else col[v], zorder=3)
a.margins(.05, .12); a.set_title(f"A tree of {n} nodes. Thick: the backbone, three nodes.\nEach carries small branches, in its own colour.", fontsize=12)
b.set_xlim(-.8, n-.2); b.set_ylim(-.8, n*.275+1); b.set_title(f"Its linear diagram. Solid arcs of one colour: a backbone node to its small branches, spread over short and long lengths alike.\nThe k-th shortest edge has length within {off} of k.", fontsize=12)
c = fig.add_subplot(gs[0, 1]); D = {}
for m in re.finditer(r"n=\s*(\d+) (.{30}) largest \|e\|=\s*(\d+) .*construction:\s*(\d+)", open(here+"/../blurred/even_big.out").read()): D.setdefault(m[2].strip(), []).append((int(m[1]), int(m[3]), int(m[4])))
for name, cc in (("path of equal hubs, legs of 2", "#2a78d6"), ("binary tree of hubs", "#d9641e")):
    r = sorted(D[name]); lab = {"path of equal hubs, legs of 2": "path of nodes with √n/2 legs of 2", "binary tree of hubs": "binary tree, up to √n legs a node"}[name]
    c.plot([q[0] for q in r], [q[2] for q in r], "--o", color=cc, lw=1.5, ms=5, label=lab+": before"); c.plot([q[0] for q in r], [q[1] for q in r], "-o", color=cc, lw=2, ms=5, label="same trees: now")
c.set_xscale("log"); c.set_yscale("log"); c.set_xlabel("nodes n"); c.set_title("Largest error measured (random spreading)", fontsize=12); c.grid(alpha=.25); c.legend(fontsize=9, frameon=False)
for s in ("top", "right"): c.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig(here+"/../../figures/even_branches.png", dpi=130); print(n, lens, off)
