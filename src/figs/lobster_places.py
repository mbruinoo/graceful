"""Lobsters with at most 3 edges per node: one labelling with both spine ends on chosen places, and the first lobsters with no alpha-labelling.
Labelling found by src/lobster (solve.h) and tested here from the definition. Output: figures/lobster_places.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, R, GY, GR = "#2a6fb0", "#d1495b", "#8a8a8a", "#3a8f5c"
w = "01202101201"
raw = "0:0/0 1:1/0 2:0/1 3:0/2 4:1/1 5:0/4 6:1/2 7:0/5 8:1/5 9:0/8 10:1/3 11:0/3 12:0/6 13:1/6 14:0/9 15:0/10 16:1/8 17:0/11 18:1/7 19:0/7 20:1/4"
E = [(0,1),(1,2),(1,3),(3,4),(3,6),(4,5),(6,7),(7,8),(7,10),(8,9),(10,11),(10,12),(12,13),(13,14),(13,15),(15,16),(15,18),(16,17),(18,19),(19,20)]
n = 21; num = {}
for t in raw.split():
    i, r = t.split(":"); s, x = map(int, r.split("/")); num[int(i)] = x if s == 0 else n - 1 - x
assert sorted(num.values()) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n)) and num[0] == 0 and num[19] == 7
def layout(w):
    pos, kind, ed, k, prev = {}, {}, [], 0, None
    for i, c in enumerate(w):
        s = k; pos[k] = (i, 0); kind[k] = "s"; k += 1
        if prev is not None: ed.append((prev, s))
        prev = s; up = s
        for d in range(int(c)): pos[k] = (i, -d - 1); kind[k] = "l" if c == "1" else "g"; ed.append((up, k)); up = k; k += 1
    return pos, kind, ed
fig = plt.figure(figsize=(14, 13)); gs = fig.add_gridspec(3, 2, height_ratios=[1, 1.9, 1])
def tree(ax, w, lab=None, mark=()):
    pos, kind, ed = layout(w); col = dict(s=B, l=GY, g=GR)
    for a, b in ed: ax.plot([pos[a][0], pos[b][0]], [pos[a][1], pos[b][1]], color="#555555", lw=1.8, zorder=1)
    for i, (x, y) in pos.items():
        ax.plot(x, y, "o", ms=20, color=R if i in mark else col[kind[i]], zorder=2)
        if lab: ax.text(x, y, lab[i], color="white", ha="center", va="center", fontsize=10, weight="bold")
    ax.set_xlim(-.7, max(p[0] for p in pos.values()) + .7); ax.set_ylim(-2.5, .7); ax.set_aspect("equal"); ax.axis("off"); return ed
ax = fig.add_subplot(gs[0, :]); assert sorted(tree(ax, w, num, (0, 19))) == sorted(E)
ax.set_title("A lobster with 21 nodes: spine (blue), leaves (grey), legs of 2 nodes (green). Red: the two ends of the spine, put on 0 and 7", fontsize=13)
ax = fig.add_subplot(gs[1, :]); _, kind, _ = layout(w)
for a, b in E: ax.add_patch(Arc(((num[a] + num[b]) / 2, 0), abs(num[a] - num[b]), abs(num[a] - num[b]) * .8, theta1=0, theta2=180, color=GR if "g" in (kind[a], kind[b]) else GY if "l" in (kind[a], kind[b]) else B, lw=1.6))
for i, x in num.items(): ax.plot(x, 0, "o", ms=17, color=R if i in (0, 19) else dict(s=B, l=GY, g=GR)[kind[i]], zorder=3); ax.text(x, 0, x, color="white", ha="center", va="center", fontsize=9, weight="bold", zorder=4)
ax.axvline(11.5, color="#cccccc", ls="--", zorder=0); ax.text(11.6, 8.9, "the gap with every arc above it", color="#777777", fontsize=11)
ax.set_xlim(-1, n); ax.set_ylim(-1, 9.4); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("The same labelling as a linear diagram: every length from 1 to 20 once", fontsize=13)
for c, (z, t) in enumerate((("00200", "7 nodes: no labelling with such a gap"), ("002020200", "15 nodes: none either (then 23, 31, 39, ... nodes)"))):
    ax = fig.add_subplot(gs[2, c]); tree(ax, z); ax.set_title(t, fontsize=12)
fig.tight_layout(); fig.savefig("figures/lobster_places.png", dpi=110)
