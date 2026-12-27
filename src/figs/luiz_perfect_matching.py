"""Perfect matching: a 10-node lobster that has one (with an alpha-labelling), and an 8-node one that has none.
python3 src/figs/luiz_perfect_matching.py  ->  figures/luiz_perfect_matching.png"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

PAIR, EDGE, LOW, HIGH, BAD = "#0b7a75", "#8a8f98", "#dfe9f7", "#fbe7cf", "#c0392b"
pos = {0: (0, 0), 9: (1, 0), 1: (2, 0), 6: (3, 0), 3: (4, 0), 7: (5, 0), 8: (2, 1), 2: (2, 2), 4: (3, 1), 5: (3, 2)}
edges = [(0, 9), (9, 1), (1, 6), (6, 3), (3, 7), (1, 8), (8, 2), (6, 4), (4, 5)]
match = {(0, 9), (1, 6), (3, 7), (8, 2), (4, 5)}
# tests: perfect matching, graceful, alpha
assert sorted(x for e in match for x in e) == list(range(10)) and match <= set(edges)
assert sorted(abs(a - b) for a, b in edges) == list(range(1, 10))
assert max(min(e) for e in edges) == 4 and min(max(e) for e in edges) == 5

fig, (a, b, c) = plt.subplots(1, 3, figsize=(15, 4.7), gridspec_kw={"width_ratios": [5.6, 7.5, 4.6]})
def node(ax, x, y, t, fc, ec="#333"):
    ax.plot(x, y, "o", ms=23, mfc=fc, mec=ec, mew=1.6, zorder=3); ax.text(x, y, t, ha="center", va="center", fontsize=12, zorder=4)
def style(e): return dict(color=PAIR, lw=6) if e in match else dict(color=EDGE, lw=2)
for e in edges:
    a.plot(*zip(pos[e[0]], pos[e[1]]), zorder=1, **style(e))
for v, (x, y) in pos.items(): node(a, x, y, str(v), LOW if v < 5 else HIGH)
a.set_title("A lobster with a perfect matching:\nthe 5 thick edges use every node once", fontsize=12)
a.set_xlim(-.5, 5.5); a.set_ylim(-.6, 2.6)
for u, v in edges:
    l, h = min(u, v), max(u, v)
    b.add_patch(Arc(((l + h) / 2, 0), h - l, (h - l) * .92, theta1=0, theta2=180, zorder=1, **style((u, v))))
for v in range(10): node(b, v, 0, str(v), LOW if v < 5 else HIGH)
b.plot([4.5, 4.5], [-.7, 4.6], ls="--", color="#555", lw=1.2)
b.text(4.5, -1.0, "every arc is above the gap between nodes 4 and 5", ha="center", fontsize=11)
b.set_title("The same tree as a linear diagram:\nlengths 1 to 9, once each, an α-labelling", fontsize=12)
b.set_xlim(-.6, 9.6); b.set_ylim(-1.3, 4.8)
q = {i: (i, 0) for i in range(5)}; q.update({5: (2, 1), 6: (1.4, 1.9), 7: (2.6, 1.9)})
for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (5, 7)]: c.plot(*zip(q[u], q[v]), color=EDGE, lw=2, zorder=1)
for v, (x, y) in q.items(): node(c, x, y, "", "#f6c9c3" if v in (6, 7) else "white", BAD if v in (5, 6, 7) else "#333")
c.set_title("No α-labelling, and no perfect matching:\ntwo leaves need the same node", fontsize=12)
c.set_xlim(-.5, 4.5); c.set_ylim(-.6, 2.6)
for ax in (a, b, c): ax.axis("off")
a.set_aspect("equal"); b.set_aspect("equal"); c.set_aspect("equal")
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), "../../figures/luiz_perfect_matching.png"), dpi=130)
