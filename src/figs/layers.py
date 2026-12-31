"""figures/layers.png: the nested blocks for T_4, and T_2 (14 nodes) numbered by src/blurred/layers.py, re-checked."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred"))
from layers import build, number
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
b = 2; par, cl = build([(0, b), (1, b)], b); n = len(par); lab, e, *_ = number(par, cl, paths=(0,))
assert sorted(lab) == list(range(n)); L = sorted(abs(lab[v]-lab[par[v]]) for v in range(1, n)); assert max(abs(sum(x <= t for x in L)-t) for t in range(n)) == e
C = ["black", "#2b6cb0", "#dd6b20"]
fig = plt.figure(figsize=(15, 8.4)); g = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], width_ratios=[1.35, 1])
a = fig.add_subplot(g[0, 0]); t = fig.add_subplot(g[0, 1]); l = fig.add_subplot(g[1, :])
for r, (q, nm) in enumerate(((4, "path"), (16, "hubs"), (64, "leaves"))):
    y = -1.5*r; N = q//2; h = 1/N
    for i in range(N):
        a.plot([i*h+.004, i*h+.004], [y, y+.45], color=C[r], lw=2); a.plot([(i+1)*h-.004]*2, [y-.45, y], color=C[r], lw=2)
    for i in range(N+1): a.plot([i*h, i*h], [y-.55, y+.55], color="#bbbbbb", lw=.6, zorder=0)
    a.plot([0, 1], [y, y], color="#999999", lw=.8); a.text(-.02, y, nm, ha="right", va="center", color=C[r])
a.set_xlim(-.12, 1.02); a.set_ylim(-4, 1); a.axis("off")
a.set_title("times, path of 4 with 4 hubs each, 4 leaves each: up = low, down = high;\neach block belongs to one low and one high node, and the blocks nest", fontsize=11)
pos = {0: (0, 0), 1: (4.4, 0)}; seen = {}
for v in range(2, n):
    p = par[v]; k = seen.get(p, 0); seen[p] = k+1; w = 2.2 if cl[v] == 1 else 1.0; pos[v] = (pos[p][0]+(k-.5)*w, pos[p][1]-1.2)
for v in range(1, n): t.plot(*zip(pos[v], pos[par[v]]), color=C[cl[v]], lw=1.4, zorder=1)
for v in range(n): t.scatter(*pos[v], s=300, color=C[cl[v]], zorder=2); t.text(*pos[v], lab[v], color="white", ha="center", va="center", fontsize=9, zorder=3)
t.axis("off"); t.set_ylim(-2.9, .5); t.set_title(f"the smallest case with 2 in place of 4: {n} nodes, 3 classes")
for v in range(1, n):
    u, w = lab[v], lab[par[v]]; l.add_patch(Arc(((u+w)/2, 0), abs(u-w), abs(u-w)*.62, theta1=0, theta2=180, color=C[cl[v]], lw=1.4))
at = {lab[v]: C[cl[v]] for v in range(n)}
for x in range(n): l.scatter(x, 0, s=330, color=at[x], zorder=2); l.text(x, 0, x, color="white", ha="center", va="center", fontsize=9, zorder=3)
l.set_xlim(-.7, n-.3); l.set_ylim(-.5, n*.33); l.axis("off"); l.set_title(f"its linear diagram: the k-th shortest edge has length within {e} of k")
plt.tight_layout(); plt.savefig("figures/layers.png", dpi=110); print(lab, L, e)
