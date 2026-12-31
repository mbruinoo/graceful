# figures/every_tree.png: pieces of a tree laid at mirror positions; the largest error against sqrt(n).
import math, os, re, sys, random
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + "/../blurred")
from every import number
C = ["#2a78d6", "#d9641e", "#12875a", "#8a4bbf", "#b8860b", "#c2255c"]
# a node with six branches of three shapes (2 copies each), 19 nodes
par = [-1]
for shape in ([0, 1, 2], [0, 1], [0, 1, 1, 2]) * 2:
    base = len(par)
    par.append(0)
    for k, p in enumerate(shape[1:], 1): par.append(base + (0 if p == 1 else k - 1))
n = len(par); x, sigma, D, k = number(par, 4)
branch = [None]*n; b = 0
for v in range(1, n):
    if par[v] == 0: branch[v] = b; b += 1
    else: branch[v] = branch[par[v]]
fig, ax = plt.subplots(1, 2, figsize=(12, 3.8), gridspec_kw={"width_ratios": [1.6, 1]})
a = ax[0]; a.axis("off"); a.set_xlim(-.7, n-.3); a.set_ylim(-1.6, n/2+.3)
for v in range(1, n):
    u = par[v]; L = abs(x[u]-x[v])
    a.add_patch(Arc(((x[u]+x[v])/2, 0), L, L, theta1=0, theta2=180, color=C[branch[v]], lw=1.4, ls="-" if u else ":"))
for v in range(n):
    a.plot(x[v], 0, "o", ms=6 if v else 10, color=C[branch[v]] if v else "k")
    a.text(x[v], -.8, str(x[v]), ha="center", fontsize=7)
ls = sorted(abs(x[v]-x[par[v]]) for v in range(1, n))
a.set_title(f"one centre (black, number 0), six branches: each branch's two colours sit at mirror positions\nlargest error {max(abs(sum(L > t for L in ls) - (n-1-t)) for t in range(n))}", fontsize=10)
rows = [l.split() for l in open(here + "/../blurred/every.out")]
pts = {}
for l in open(here + "/../blurred/every.out"):
    m = re.match(r"n=\s*(\d+) (\S+).*\|e\|=\s*(\d+) .*bound (\d+)", l)
    pts.setdefault(m[2], []).append((int(m[1]), int(m[3])))
a = ax[1]; ns = [1000, 10000, 100000, 1000000]
a.loglog(ns, [17*math.sqrt(m)+22 for m in ns], color=C[0], lw=2, label="proved: 17√n + 22")
for name, col, mk in (("path", C[1], "s"), ("uniform", C[2], "o"), ("spider2", C[3], "^")):
    a.loglog(*zip(*pts[name]), mk+"-", color=col, label=name)
a.set_xlabel("nodes n"); a.set_title("largest error of the numbering", fontsize=10); a.legend(fontsize=8, frameon=False)
a.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(here + "/../../figures/every_tree.png", dpi=170)
