"""One step of src/lobster/ANYLETTERS.md on a lobster of 39 nodes, and the pairs of places that the statement promises for it.
Labelling: src/lobster/anyletters/build one 2102201120210021201 2 3 .  Writes figures/lobster_anyletters.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Patch
from pathlib import Path
w = "2102201120210021201"; L, R = 1, 4
pl = list(map(int, "2 3 5 7 12 9 15 19 11 18 14 17 17 20 16 9 13 14 12 16 13 8 6 11 5 6 7 8 10 10 15 0 0 1 2 4 1 3 4".split()))
n = len(pl); ed = []; side = []; sp = []; letter = []
for i, c in enumerate(w):
    x = len(side); sp.append(x)
    if i: ed.append((sp[i-1], x))
    for j in range(int(c)+1):
        side.append((i+j) % 2); letter.append(i)
        if j: ed.append((x+j-1, x+j))
size = [side.count(0), side.count(1)]
lab = [p if s == 0 else n-1-p for p, s in zip(pl, side)]
assert sorted(lab) == list(range(n)) and sorted(abs(lab[a]-lab[b]) for a, b in ed) == list(range(1, n))
out = {v for v in range(n) if letter[v] < L or letter[v] >= len(w)-R}
A, B, G = "#d95f02", "#4a6fa5", "#1b9e77"
fig = plt.figure(figsize=(13, 10.6)); gs = fig.add_gridspec(3, 2, height_ratios=[1.15, 2.6, 3.1], width_ratios=[1.15, 1])
t = fig.add_subplot(gs[0, :]); a = fig.add_subplot(gs[1, :]); g = fig.add_subplot(gs[2, 0]); k = fig.add_subplot(gs[2, 1])
def col(u, v): return A if u in out and v in out else B if u not in out and v not in out else "#111"
def pos(v): return (letter[v], -(v-sp[letter[v]]))
for u, v in ed: (x, y), (X, Y) = pos(u), pos(v); t.plot([x, X], [y, Y], color=col(u, v), lw=2, ls="--" if col(u, v) == "#111" else "-", zorder=1)
for v in range(n):
    x, y = pos(v); t.scatter([x], [y], s=210, color=G if v in (sp[0], sp[-1]) else "#fff", edgecolor="#333", zorder=2); t.text(x, y, lab[v], ha="center", va="center", fontsize=8, zorder=3)
t.set_xlim(-.6, len(w)-.4); t.set_ylim(-2.5, .8); t.axis("off"); t.set_title("A lobster with 39 nodes, any mix of bare spine nodes, leaves and legs of 2 nodes. The two spine ends are green.", loc="left", fontsize=11)
for u, v in ed:
    l, r = sorted((lab[u], lab[v])); c = col(u, v); a.add_patch(Arc(((l+r)/2, 0), r-l, (r-l)*.62, theta1=0, theta2=180, color=c, lw=1.9, ls="--" if c == "#111" else "-", zorder=3 if c == A else 2))
a.scatter(range(n), [0]*n, s=26, color="#333", zorder=4)
for v in (sp[0], sp[-1]): a.scatter([lab[v]], [0], s=150, color=G, edgecolor="k", zorder=5)
for i in range(n): a.text(i, -.8, str(i), ha="center", va="top", fontsize=7.5)
a.set_xlim(-1, n); a.set_ylim(-2, 12.6); a.axis("off"); a.set_title("The 9 longest arcs (orange) use only the two ends of the spine. Two arcs (dashed) join them to the blue part,\nwhich is a shorter lobster, labelled in the same way: that is one step of the induction.", loc="left", fontsize=11)
P, Q = size[0], size[(len(w)-1) % 2]
def prom(p, q): return min(p, q) <= 4 and not (min(p, q) == 0 and max(p, q) <= 4)
same = (len(w)-1) % 2 == 0
for p in range(P):
    for q in range(Q):
        c = "#777" if same and p == q else G if prom(p, q) or prom(P-1-p, Q-1-q) else "#fff"
        if not prom(p, q) and not prom(P-1-p, Q-1-q) and (max(p, q) <= 4 or max(P-1-p, Q-1-q) <= 4): c = "#f2b8a0"
        if same and p == q: c = "#777"
        g.add_patch(plt.Rectangle((p-.45, q-.45), .9, .9, fc=c, ec="#999", lw=.4))
g.scatter([pl[sp[0]]], [pl[sp[-1]]], marker="*", s=120, color="k", zorder=5)
g.set_xlim(-1, P); g.set_ylim(-1, Q); g.set_aspect("equal"); g.set_xticks(range(0, P, 5)); g.set_yticks(range(0, Q, 5)); g.set_xlabel("place of the first spine end on its side"); g.set_ylabel("place of the last spine end on its side"); g.set_title("Pairs of places for the two spine ends of this lobster", loc="left", fontsize=11)
k.axis("off"); k.legend(handles=[Patch(fc=G, ec="#999", label="promised at every size from 19 nodes\n(unless the mod 2 rule excludes it)"), Patch(fc="#fff", ec="#999", label="both ends away from the extremes: not claimed\n(all possible at 19 to 25 nodes)"), Patch(fc="#f2b8a0", ec="#999", label="one end at 0, the other within 4: often impossible"), Patch(fc="#777", ec="#999", label="same place twice: impossible"), plt.Line2D([], [], marker="*", ls="", color="k", ms=11, label="the labelling drawn above")], loc="center left", frameon=False, fontsize=10.5)
fig.tight_layout(); fig.savefig(Path(__file__).resolve().parents[2] / "figures" / "lobster_anyletters.png", dpi=110)
