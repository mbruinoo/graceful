"""One step of src/lobster/DEG3.md on a lobster with at most 3 edges per node, 39 nodes, with the four letters.
Labelling: a block (src/lobster/deg3/places) and a rest (src/lobster/deg3/one); tested below.  Writes figures/lobster_deg3.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from pathlib import Path
w = "32330231210131"
pl = list(map(int, "1 0 0 2 2 7 3 11 14 17 19 8 13 9 13 20 15 21 11 22 12 15 18 7 16 10 10 14 6 12 9 5 6 3 1 5 4 4 8".split()))
def tree(w):
    ed, side, sp, letter, xy = [], [], [], [], []
    for i, c in enumerate(w):
        x = len(side); sp.append(x); side.append(i % 2); letter.append(i); xy.append((i, 0))
        if i: ed.append((sp[i-1], x))
        l = int(c)
        if l:
            m = len(side); side.append(1-i % 2); letter.append(i); xy.append((i, -1)); ed.append((x, m))
            for j in range(1, l): side.append(i % 2); letter.append(i); xy.append((i+(0 if l == 2 else -.27+.54*(j-1)), -2)); ed.append((m, len(side)-1))
    return ed, side, sp, letter, xy
ed, side, sp, letter, xy = tree(w)
n = len(pl); lab = [p if s == 0 else n-1-p for p, s in zip(pl, side)]
assert sorted(lab) == list(range(n)) and sorted(abs(lab[a]-lab[b]) for a, b in ed) == list(range(1, n))
def block():   # the split into two ends and a middle for which the ends carry exactly the longest arcs
    for L in range(1, 5):
        for R in range(1, 5):
            o = {v for v in range(n) if letter[v] < L or letter[v] >= len(w)-R}; k = len(o)
            if sorted(pl[a]+pl[b] for a, b in ed if a in o and b in o) == list(range(k-2)): return o
out = block(); k = len(out); print("block of", k, "nodes, letters", sorted({letter[v] for v in out}))
A, B, G = "#d95f02", "#4a6fa5", "#1b9e77"
def col(u, v): return A if u in out and v in out else B if u not in out and v not in out else "#111"
fig = plt.figure(figsize=(13, 9.6)); gs = fig.add_gridspec(3, 1, height_ratios=[.95, 1.15, 2.7])
f = fig.add_subplot(gs[0]); t = fig.add_subplot(gs[1]); a = fig.add_subplot(gs[2])
for c, name in enumerate(["0: bare", "1: one leaf", "2: a leg of 2 nodes", "3: a node with two leaves"]):
    x0 = 3.3*c+1; f.plot([x0-.9, x0+.9], [0, 0], color="#bbb", lw=2, zorder=0)
    e, _, _, _, q = tree(str(c))
    for u, v in e: f.plot([x0+q[u][0], x0+q[v][0]], [q[u][1], q[v][1]], color="#333", lw=2, zorder=1)
    for i, (x, y) in enumerate(q): f.scatter([x0+x], [y], s=130, color="#fff", edgecolor="#333", zorder=2)
    f.text(x0, .55, name, ha="center", fontsize=11)
f.set_xlim(-.6, 12.4); f.set_ylim(-2.4, 1); f.axis("off"); f.set_title("What a spine node may carry when no node has more than 3 edges", loc="left", fontsize=12)
for u, v in ed: t.plot([xy[u][0], xy[v][0]], [xy[u][1], xy[v][1]], color=col(u, v), lw=2, ls="--" if col(u, v) == "#111" else "-", zorder=1)
for v in range(n):
    x, y = xy[v]; t.scatter([x], [y], s=210, color=G if v in (sp[0], sp[-1]) else "#fff", edgecolor="#333", zorder=2); t.text(x, y, lab[v], ha="center", va="center", fontsize=8, zorder=3)
t.set_xlim(-.6, len(w)-.4); t.set_ylim(-2.5, .8); t.axis("off"); t.set_title(f"A lobster with {n} nodes and an α-labelling. The two spine ends are green: numbers {lab[sp[0]]} and {lab[sp[-1]]}.", loc="left", fontsize=12)
for u, v in ed:
    l, r = sorted((lab[u], lab[v])); c = col(u, v); a.add_patch(Arc(((l+r)/2, 0), r-l, (r-l)*.62, theta1=0, theta2=180, color=c, lw=1.9, ls="--" if c == "#111" else "-", zorder=3 if c == A else 2))
a.scatter(range(n), [0]*n, s=26, color="#333", zorder=4)
for v in (sp[0], sp[-1]): a.scatter([lab[v]], [0], s=150, color=G, edgecolor="k", zorder=5)
for i in range(n): a.text(i, -.8, str(i), ha="center", va="top", fontsize=7.5)
a.set_xlim(-1, n); a.set_ylim(-2, 12.6); a.axis("off"); a.set_title(f"The {k-2} longest arcs (orange) use only the two ends of the spine. Two arcs (dashed) join them to the blue part,\nwhich is a shorter lobster of the same kind, labelled in the same way.", loc="left", fontsize=12)
fig.tight_layout(); fig.savefig(Path(__file__).resolve().parents[2] / "figures" / "lobster_deg3.png", dpi=110)
