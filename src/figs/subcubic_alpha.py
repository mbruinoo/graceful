"""tools/meet/referee/younso_table_check.md, own lead: the lobsters with at most 3 edges per node that have no alpha-labelling, and one example
with three bare spine nodes in a row that has one (found by genlist.cpp, tested here from the definition).
usage: python3 src/figs/subcubic_alpha.py   Output: figures/subcubic_alpha_exceptions.png, figures/subcubic_alpha_example.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, Y, GY = "#2a6fb0", "#e0a11b", "#9a9a9a"
def tree(w):                      # positions for drawing, edges; spine nodes first, then branches, then the two end leaves
    m = len(w); xy = [(i, 0) for i in range(m)]; E = [(i, i + 1) for i in range(m - 1)]
    def add(p, x, y): xy.append((x, y)); E.append((p, len(xy) - 1)); return len(xy) - 1
    for i, c in enumerate(w):
        if c != "0": h = add(i, i, -.8)
        if c == "P": add(h, i, -1.6)
        if c == "C": add(h, i - .28, -1.6); add(h, i + .28, -1.6)
    add(0, -1, 0); add(m - 1, m, 0); return xy, E
def draw(ax, w, col=None, lab=None, x0=0, y0=0, ms=11):
    xy, E = tree(w)
    for a, b in E: ax.plot([x0 + xy[a][0], x0 + xy[b][0]], [y0 + xy[a][1], y0 + xy[b][1]], color=GY, lw=1.8, zorder=1)
    for v, (x, y) in enumerate(xy):
        ax.plot(x0 + x, y0 + y, "o", ms=ms, color=col[v] if col else B, zorder=2)
        if lab: ax.text(x0 + x, y0 + y, lab[v], color="white", ha="center", va="center", fontsize=10, weight="bold", zorder=3)
    return len(xy)
fig, ax = plt.subplots(figsize=(13, 6.6)); ax.set_aspect("equal"); ax.axis("off")
ax.text(-1.2, 1.45, "Five single trees", fontsize=14, weight="bold")
x = 0
for w in ("0PL", "0CL", "LCL", "00CL", "0PCL"):
    n = draw(ax, w, x0=x); ax.text(x + (len(w) - 1) / 2, .55, f"{n} nodes", ha="center", fontsize=12); x += len(w) + 2.4
y = -4.2; ax.text(-1.2, y + 1.3, "One family: spine nodes in turn bare and with a path of 2 nodes, an odd number of paths", fontsize=14, weight="bold")
x = 0
for w in ("0P0", "0P0P0P0"):
    n = draw(ax, w, x0=x, y0=y); ax.text(x + (len(w) - 1) / 2, y + .5, f"{n} nodes", ha="center", fontsize=12); x += len(w) + 2.4
ax.text(x - .9, y - .2, "then 23, 31, 39, … nodes", fontsize=13, va="center")
fig.savefig("figures/subcubic_alpha_exceptions.png", dpi=130, bbox_inches="tight", facecolor="white")
row = open("tools/meet/referee/work_younso_table/example_row.txt").read().split(); w, f = row[0], list(map(int, row[4:]))
xy, E = tree(w); n = len(xy); side = [None] * n; side[0] = 0
while None in side:
    for a, b in E:
        for p, q in ((a, b), (b, a)):
            if side[p] is not None and side[q] is None: side[q] = 1 - side[p]
k = side.count(1); lab = [k + f[v] if side[v] == 0 else k - 1 - f[v] for v in range(n)]
assert sorted(lab) == list(range(n)) and sorted(abs(lab[a] - lab[b]) for a, b in E) == list(range(1, n))
assert all(min(lab[a], lab[b]) < k <= max(lab[a], lab[b]) for a, b in E)
col = [B if l < k else Y for l in lab]
fig, (T, D) = plt.subplots(2, 1, figsize=(10, 9.5), gridspec_kw=dict(height_ratios=[1, 2.3]))
draw(T, w, col, lab, ms=20); T.set_aspect("equal"); T.axis("off"); T.set_xlim(-1.6, len(w) + .6); T.set_ylim(-2, .5)
T.set_title(f"A lobster with {n} nodes and three bare spine nodes in a row", fontsize=13)
for a, b in E:
    p, q = sorted((lab[a], lab[b])); D.add_patch(Arc(((p + q) / 2, 0), q - p, q - p, theta1=0, theta2=180, color=GY, lw=1.8))
    D.text((p + q) / 2, (q - p) / 2, q - p, ha="center", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=.8))
for l in range(n): D.plot(l, 0, "o", ms=20, color=B if l < k else Y, zorder=3); D.text(l, 0, l, color="white", ha="center", va="center", fontsize=10, weight="bold", zorder=4)
D.axvline(k - .5, ymin=.1, ymax=.97, color="#d1495b", ls="--", lw=1.5)
D.text(k - .5, -.75, f"every arc is above the gap between nodes {k-1} and {k}", ha="center", color="#d1495b", fontsize=11)
D.set_aspect("equal"); D.axis("off"); D.set_xlim(-.7, n - .3); D.set_ylim(-1, n / 2 + .2)
fig.savefig("figures/subcubic_alpha_example.png", dpi=130, bbox_inches="tight", facecolor="white")
