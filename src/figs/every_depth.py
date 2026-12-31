"""figures/every_depth.png: moments of the groups in three layers (a real run), and a tree of 39 nodes, 4 layers below its root, re-checked."""
import sys, os, random, warnings
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred")); warnings.filterwarnings("ignore")
from every_depth import Tree, run
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
C = ["black", "#2b6cb0", "#2f855a", "#805ad5", "#dd6b20"]; NM = ["root", "hubs", "layer 2", "layer 3", "leaves"]
fig = plt.figure(figsize=(16, 10.5)); G = fig.add_gridspec(2, 2, height_ratios=[1, 1.15]); a = fig.add_subplot(G[0, 0]); t = fig.add_subplot(G[0, 1]); l = fig.add_subplot(G[1, :])
B = Tree(64, [(3, 6), (3, 6), (3, 6)], random.Random(1)); eb, _ = run(B, [8, 12, 24], 1); mom = [{}, {}, {}]
for x, k, v, s in run.lab[1]:
    if k < 3: mom[k].setdefault(round(x, 9), set()).add(s)
for k in range(2): assert set(mom[k]) <= set(mom[k+1])
for k in range(3):
    y = -1.6*k; a.plot([0, 1], [y, y], color="#999999", lw=.8); a.text(-.02, y, NM[k+1], ha="right", va="center", color=C[k+1])
    for x, ss in mom[k].items():
        for s in ss: a.plot([x, x], [y, y+.5*s], color=C[k+1], lw=2.4 if k == 0 else 1.6)
        if k < 2: a.plot([x, x], [y-.55, -3.8], color=C[k+1], lw=.6, ls=":", zorder=0)
a.set_xlim(-.13, 1.02); a.set_ylim(-3.9, .8); a.axis("off"); a.set_title(f"moments of the groups in a tree of {B.n} nodes (up = low end, down = high end);\nevery moment of one layer is also a moment of the next", fontsize=11)
S = 431; T = Tree(4+S % 3, [(1, 2)]*3, random.Random(S)); e, _ = run(T, [1, 1, 1], S); lab = run.lab[0]; n = T.n; par, lay = {}, {0: 0}
for i in range(T.sizes[0]): par[int(lab[0][i])] = 0; lay[int(lab[0][i])] = 1
for k in range(T.D):
    for i, r in enumerate(T.kids[k]):
        for c in r: par[int(lab[k+1][c])] = int(lab[k][i]); lay[int(lab[k+1][c])] = k+2
assert sorted(lay) == list(range(n)); L = sorted(abs(v-p) for v, p in par.items()); assert max(abs(sum(x <= q for x in L)-q) for q in range(n)) == e
pos, nx = {}, [0]
def place(v):
    ch = [c for c in par if par[c] == v]
    if ch: pos[v] = (sum(place(c) for c in ch)/len(ch), -lay[v])
    else: pos[v] = (nx[0], -lay[v]); nx[0] += 1
    return pos[v][0]
place(0)
for v, p in par.items(): t.plot(*zip(pos[v], pos[p]), color=C[lay[v]], lw=1.3, zorder=1)
for v in lay: t.scatter(*pos[v], s=240, color=C[lay[v]], zorder=2); t.text(*pos[v], v, color="white", ha="center", va="center", fontsize=8, zorder=3)
t.axis("off"); t.set_title(f"a real tree of {n} nodes with 4 layers below its root", fontsize=11)
for v, p in par.items(): l.add_patch(Arc(((v+p)/2, 0), abs(v-p), abs(v-p)*.6, theta1=0, theta2=180, color=C[lay[v]], lw=1.2))
for v in range(n): l.scatter(v, 0, s=210, color=C[lay[v]], zorder=2); l.text(v, 0, v, color="white", ha="center", va="center", fontsize=8, zorder=3)
l.set_xlim(-.7, n-.3); l.set_ylim(-.9, n*.32); l.axis("off"); l.set_title(f"its linear diagram, numbered with groups of 1 or 2 nodes: the k-th shortest edge has length within {e} of k", fontsize=11)
plt.tight_layout(); plt.savefig("figures/every_depth.png", dpi=105); print(n, e, B.n, eb)
