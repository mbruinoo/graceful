"""figures/exponent_down.png: classes of equal pieces run side by side; a real small tree with its linear diagram (numbering re-checked).   python3 src/figs/exponent_down.py"""
import itertools, os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Arc, Rectangle
RED, BLUE, GREY = "#c0392b", "#2471a3", "#8a8a8a"
# tree: root 0; 2 paths of 4 nodes (red), 4 paths of 2 nodes (blue), 3 leaves (grey). pieces hang by their first node
items = sorted([(k*4+j+.5, "r%d" % k, j) for k in range(2) for j in range(4)]+[(k*2+j+.45, "b%d" % k, j) for k in range(4) for j in range(2)]+[((k+.5)*8/3+.1, "g%d" % k, 0) for k in range(3)])
names = sorted({i[1] for i in items}); n = 1+len(items); best = None
for flips in itertools.product((0, 1), repeat=len(names)):
    f = dict(zip(names, flips)); lo, hi, num = 1, n-1, {}
    for _, p, j in items:
        if (f[p]+j) % 2: num[p, j] = hi; hi -= 1
        else: num[p, j] = lo; lo += 1
    ed = [((0 if j == 0 else num[p, j-1]), num[p, j], p[0]) for _, p, j in items]; L = sorted(abs(a-b) for a, b, _ in ed); e = max(abs(l-k-1) for k, l in enumerate(L))
    if best is None or e < best[0]: best = (e, num, ed, L)
e, num, ed, L = best; assert sorted([0]+list(num.values())) == list(range(n)) and len(ed) == n-1 and min(L) > 0 and max(abs(l-k-1) for k, l in enumerate(L)) == e
col = {"r": RED, "b": BLUE, "g": GREY}
fig = plt.figure(figsize=(13, 9)); a = fig.add_axes([.04, .60, .43, .33]); b = fig.add_axes([.53, .55, .44, .40]); c = fig.add_axes([.03, .03, .94, .47])
for y, (t, k, w) in enumerate((("leaves at the root", 1, GREY), ("4 pieces of 2 nodes", 4, BLUE), ("2 pieces of 4 nodes", 2, RED))):
    for i in range(k): a.add_patch(Rectangle((i/k, y), 1/k, .6, fc=w, ec="white", lw=3, alpha=.8))
    a.text(0, y+.68, t, fontsize=12, color=w)
a.annotate("", (1, -.25), (0, -.25), arrowprops=dict(arrowstyle="->")); a.text(.5, -.6, "time: numbers used so far", ha="center", fontsize=11); a.set_xlim(-.02, 1.02); a.set_ylim(-.7, 3.1); a.axis("off"); a.set_title("Every class of equal pieces runs all the time, evenly", fontsize=13)
pos = {}; order = ["r0", "b0", "b1", "g0", "g1", "g2", "b2", "b3", "r1"]
for i, p in enumerate(order):
    for j in range({"r": 4, "b": 2, "g": 1}[p[0]]): pos[p, j] = (i-4, -1-j)
def node(ax, x, y, k, w): ax.plot(x, y, "o", ms=20, mfc="white", mec=w, mew=2, zorder=3); ax.text(x, y, str(k), ha="center", va="center", fontsize=10, zorder=4)
for (p, j), (x, y) in pos.items():
    q = (0, 0) if j == 0 else pos[p, j-1]; b.plot([x, q[0]], [y, q[1]], color=col[p[0]], lw=2)
for (p, j), (x, y) in pos.items(): node(b, x, y, num[p, j], col[p[0]])
node(b, 0, 0, 0, "black"); b.set_xlim(-4.6, 4.6); b.set_ylim(-4.6, .6); b.axis("off"); b.set_title(f"A real tree of {n} nodes, numbered that way", fontsize=13)
for u, v, k in ed: c.add_patch(Arc(((u+v)/2, 0), abs(u-v), abs(u-v)*.9, theta1=0, theta2=180, color=col[k], lw=2))
kind = {v: p[0] for (p, j), v in num.items()}
for v in range(n): node(c, v, 0, v, col[kind[v]] if v else "black")
c.set_xlim(-.7, n-.3); c.set_ylim(-1.6, n*.47); c.axis("off"); c.text((n-1)/2, -1.3, "its linear diagram.  Lengths in order: "+", ".join(map(str, L))+f"   (the k-th is within {e} of k)", ha="center", fontsize=12)
fig.savefig(os.path.join(os.path.dirname(__file__), "../../figures/exponent_down.png"), dpi=110); print(n, e, L)
