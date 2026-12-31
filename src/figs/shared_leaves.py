"""figures/shared_leaves.png: two hubs share a stretch; a real tree numbered by src/blurred/shared_leaves.py; measured errors. Re-checks the tree."""
import sys, random, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred"))
from shared_leaves import number, error
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
par = [None, 0, 0, 0, 0]; leaves = [0, 5, 3, 4, 6]; n = 5+sum(leaves)
best = None
for s in range(4000):
    lab, lf, inf = number(par, leaves, 1, 1.5, random.Random(s)); e = error(par, lab, lf, n)
    if inf['U'] == 1 and (best is None or e < best[0]): best = (e, lab, lf, s)
e, lab, lf, s = best; print("error", e, "seed", s, lab, lf)
ed = [(lab[v], lab[par[v]], 0) for v in range(1, 5)]+[(a, lab[h], h) for a, h in lf]
assert sorted(lab+[a for a, _ in lf]) == list(range(n))
L = sorted(abs(a-b) for a, b, _ in ed); assert max(abs(sum(x <= t for x in L)-t) for t in range(n)) == e
col = ["black", "#2b6cb0", "#dd6b20", "#2f855a", "#b83280"]
fig = plt.figure(figsize=(15, 8)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.45], width_ratios=[1, 1])
a = fig.add_subplot(gs[0, 0]); t = fig.add_subplot(gs[0, 1]); l = fig.add_subplot(gs[1, :])
# scheme: a low hub at the start of a stretch, a high hub at its end; every length of the stretch once
m, T = 4, 14; ea = [(0, T-i) for i in range(m)]; eb = [(T-m, 1+i) for i in range(m)]
assert sorted(abs(p-q) for p, q in ea+eb+[(0, T-m)]) == list(range(T-2*m, T+1))
for es, c in ((ea, col[1]), (eb, col[2])):
    for p, q in es: a.add_patch(Arc(((p+q)/2, 0), abs(q-p), abs(q-p)*.62, theta1=0, theta2=180, color=c, lw=1.2))
a.add_patch(Arc(((T-m)/2, 0), T-m, (T-m)*.62, theta1=0, theta2=180, color="black", lw=1.2, ls="--"))
for x in range(T+1):
    c = col[1] if x == 0 or x > T-m else col[2] if x <= m or x == T-m else "#cccccc"
    a.scatter(x, 0, s=230, color=c, zorder=2); a.text(x, 0, x, color="white" if c != "#cccccc" else "black", ha="center", va="center", fontsize=8, zorder=3)
a.text(0, -.6, "low hub\n(placed first)", ha="center", va="top", color=col[1], fontsize=9); a.text(T-m, -.6, "high hub\n(placed last)", ha="center", va="top", color=col[2], fontsize=9)
a.text(7, -.6, "free", ha="center", va="top", fontsize=9)
a.set_title("two hubs share a stretch: blue lengths 11..14, orange 6..9, dashed 10")
a.set_xlim(-1.4, T+.8); a.set_ylim(-1.9, 4.9); a.axis("off")
pos = {lab[0]: (0, 0)}
for v in range(1, 5):
    x = (v-2.5)*3.4; pos[lab[v]] = (x, -1.2); own = [b for b, h in lf if h == v]
    for i, b in enumerate(sorted(own)): pos[b] = (x+(i-(len(own)-1)/2)*.58, -2.6)
for u, v, h in ed: t.plot(*zip(pos[u], pos[v]), color=col[h], lw=1.4, zorder=1)
cl = {lab[v]: col[v] for v in range(5)} | {b: col[h] for b, h in lf}
for x, (px, py) in pos.items(): t.scatter(px, py, s=250, color=cl[x], zorder=2); t.text(px, py, x, color="white", ha="center", va="center", fontsize=8, zorder=3)
t.axis("off"); t.set_ylim(-3.1, .5); t.set_title(f"a tree of {n} nodes: a root and four hubs with 5, 3, 4 and 6 leaves")
for u, v, h in ed: l.add_patch(Arc(((u+v)/2, 0), abs(u-v), abs(u-v)*.75, theta1=0, theta2=180, color=col[h], lw=1.2, ls="--" if h == 0 else "-"))
for x in range(n): l.scatter(x, 0, s=300, color=cl[x], zorder=2); l.text(x, 0, x, color="white", ha="center", va="center", fontsize=9, zorder=3)
l.set_xlim(-.8, n-.2); l.set_ylim(-.8, n*.4); l.axis("off")
l.set_title(f"its linear diagram: the k-th shortest edge has length within {e} of k" if e else "its linear diagram: every length once (graceful)")
plt.tight_layout(); plt.savefig("figures/shared_leaves.png", dpi=110)
