# figures/below_sqrt.png: hubs under one root: hubs numbered backwards against the walk; three kinds of edge.
import math, sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
degs = [3, 5, 4]; sigma = len(degs); k = sum(degs); g = 2; n = 1 + sigma + k*g
C = ["#2a78d6", "#d9641e", "#12875a"]
x = {"root": n-1}; E = []; lo, hi, nlow, i = sigma, n-2, 0, 0
for j, d in enumerate(degs):
    x["h", j] = sigma-1-j; E.append(("root", ("h", j), j, ":"))
    for _ in range(d):
        rootlow = nlow*g < lo - sigma + j; nlow += rootlow
        for v in (0, 1):
            if (v == 0) == rootlow: x[i, v] = lo; lo += 1
            else: x[i, v] = hi; hi -= 1
        E += [(("h", j), (i, 0), j, "-"), ((i, 0), (i, 1), j, "--")]; i += 1
ls = sorted(abs(x[u]-x[v]) for u, v, _, _ in E)
err = max(abs(sum(L > t for L in ls) - (n-1-t)) for t in range(n))
fig, a = plt.subplots(figsize=(11, 4.4)); a.axis("off"); a.set_xlim(-.7, n-.3); a.set_ylim(-1.8, n/2+.5)
for u, v, j, st in E:
    L = abs(x[u]-x[v]); a.add_patch(Arc(((x[u]+x[v])/2, 0), L, L, theta1=0, theta2=180, color=C[j], lw=1.3, ls=st))
for key, p in x.items():
    col = "k" if key == "root" else C[key[1]] if key[0] == "h" else None
    if col is None:
        col = next(C[j] for u, v, j, _ in E if key in (u, v))
    big = key == "root" or key[0] == "h"
    a.plot(p, 0, "s" if big else "o", ms=9 if big else 5, color=col); a.text(p, -.9, str(p), ha="center", fontsize=7)
a.set_title(f"a root (black), three hubs (squares, numbered 2, 1, 0) with 3, 5, 4 legs of 2 nodes: largest error {err}\n"
            "dotted: root-hub edges, exactly the longest lengths; solid: hub-leg edges; dashed: inside a leg", fontsize=10)
plt.tight_layout(); plt.savefig(os.path.dirname(os.path.abspath(__file__)) + "/../../figures/below_sqrt.png", dpi=170)
