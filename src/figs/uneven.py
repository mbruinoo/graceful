"""figures/uneven.png: two groups of hubs sharing a stretch, and a real tree of 33 nodes numbered by src/blurred/uneven.py, re-checked."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred"))
from uneven import plan
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
hubs = [[3, 2], [2, 2], [1, 2], [1, 1], [1, 2]]; e, n, w, g, lab, lf = plan(hubs, 1, random.Random(922))
par = {0: None}; col = {0: "black"}; HC, KC, LC = "#2b6cb0", "#2f855a", "#dd6b20"; leaf = {}
for i in range(5): v = lab['h', i]; par[v] = 0; col[v] = HC
for i, h in enumerate(hubs):
    for j in range(len(h)): v = lab['k', i, j]; par[v] = lab['h', i]; col[v] = KC
for v, key in lf: par[v] = lab[key]; col[v] = LC; leaf.setdefault(lab[key], []).append(v)
assert sorted(par) == list(range(n)) and all(len(leaf[lab['k', i, j]]) == c for i, h in enumerate(hubs) for j, c in enumerate(h))
L = sorted(abs(v-p) for v, p in par.items() if p is not None); assert max(abs(sum(x <= t for x in L)-t) for t in range(n)) == e
fig = plt.figure(figsize=(15, 10)); G = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], width_ratios=[1, 1.35]); a = fig.add_subplot(G[0, 0]); t = fig.add_subplot(G[0, 1]); l = fig.add_subplot(G[1, :])
sh = [(.3, .8, .55), (.7, .35, .6)]; tot = [(5, 3, 6), (4, 7, 4)]
for s, (x0, sg) in enumerate(((0, 1), (10, -1))):
    for q in range(3):
        y = sg*(1.0+.55*q); a.add_patch(Rectangle((x0-.25, y-.2), .5, .4, color=HC)); a.text(x0+(-.5 if s == 0 else .5), y, "low hub" if s == 0 else "high hub", ha="right" if s == 0 else "left", va="center", fontsize=9, color=HC)
for q in range(12): a.plot([.6+q*.8]*2, [-2.2, -1.9], color=KC, lw=2); a.plot([.6+q*.8]*2, [1.9, 2.2], color=KC, lw=2)
for z in (1.4, 3.0): a.annotate("", (z, -1.8), (.35, .9), arrowprops=dict(arrowstyle="->", color="#777777"))
for z in (7.0, 8.6): a.annotate("", (z, 1.8), (9.65, -.9), arrowprops=dict(arrowstyle="->", color="#777777"))
a.text(5, 2.45, "low end: children of the high group (share $1-\\theta_i$ of hub i)", ha="center", fontsize=9, color=KC); a.text(5, -2.65, "high end: children of the low group (share $\\theta_i$ of hub i)", ha="center", fontsize=9, color=KC)
a.text(5, 0, "leaves of these children:\nequally many at both ends,\nline matched against line", ha="center", va="center", fontsize=10, color=LC)
a.set_xlim(-2.6, 12.6); a.set_ylim(-3, 3); a.axis("off"); a.set_title("one stretch of time, from a low group of hubs to the next, high, group:\nthe shares make every kind of child and every load equal at the two ends", fontsize=11)
x = 0; pos = {}
for i, h in enumerate(hubs):
    ks = []
    for j in range(len(h)):
        k = lab['k', i, j]; lv = leaf[k]; xs = [x+q for q in range(len(lv))]; x += len(lv)+.25
        for v, z in zip(lv, xs): pos[v] = (z, -3)
        pos[k] = (sum(xs)/len(xs), -2); ks.append(pos[k][0])
    pos[lab['h', i]] = (sum(ks)/len(ks), -1); x += .4
pos[0] = (x/2, 0)
for v, p in par.items():
    if p is not None: t.plot(*zip(pos[v], pos[p]), color=col[v], lw=1.3, zorder=1)
for v in par: t.scatter(*pos[v], s=250, color=col[v], zorder=2); t.text(*pos[v], v, color="white", ha="center", va="center", fontsize=8, zorder=3)
t.axis("off"); t.set_title(f"a real tree of {n} nodes: root, 5 hubs (blue), children (green) with 1, 2 or 3 leaves (orange)", fontsize=11)
for v, p in par.items():
    if p is not None: l.add_patch(Arc(((v+p)/2, 0), abs(v-p), abs(v-p)*.6, theta1=0, theta2=180, color=col[v], lw=1.2))
for v in range(n): l.scatter(v, 0, s=230, color=col[v], zorder=2); l.text(v, 0, v, color="white", ha="center", va="center", fontsize=8, zorder=3)
l.set_xlim(-.7, n-.3); l.set_ylim(-.8, n*.32); l.axis("off"); l.set_title(f"its linear diagram: the k-th shortest edge has length within {e} of k (groups of 1 or 2 hubs only; the theorem is about large trees)", fontsize=11)
plt.tight_layout(); plt.savefig("figures/uneven.png", dpi=110); print(n, e, L)
