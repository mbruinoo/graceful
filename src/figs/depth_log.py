"""figures/depth_log.png: two families of parents feeding one family of children: moments in a real run, and a small tree with its linear diagram, re-checked."""
import sys, os, random, warnings
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred")); warnings.filterwarnings("ignore")
from merged import tree, run
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
C = {'B': "#c05621", 'A': "#2b6cb0", 'k': "#2f855a", 'l': "#888888"}; NM = {'B': "parents with many\nchildren", 'A': "parents with few\nchildren", 'k': "children of both"}
SP = lambda a, b, ka, kb, kl: [('A', [('U', a)]), ('B', [('U', b)]), ('k', [('A', ka), ('B', kb)]), ('l', [('k', kl)])]
fig = plt.figure(figsize=(16, 10.5)); G = fig.add_gridspec(2, 2, height_ratios=[1, 1.15]); a = fig.add_subplot(G[0, 0]); t = fig.add_subplot(G[0, 1]); l = fig.add_subplot(G[1, :])
for seed in range(1, 200):
    fam, par = tree(SP(120, 48, (1, 3), (8, 14), (2, 5)), random.Random(seed))
    try: eb, *_ = run(fam, par, 8, seed); break
    except ValueError: pass
nb = 1+sum(map(len, fam.values())); mom = {f: {} for f in 'BAk'}
for x, s, v in run.items:
    if v[0] in mom: mom[v[0]].setdefault(round(x/(nb-1), 9), set()).add(s)
assert set(mom['B']) <= set(mom['A']) <= set(mom['k'])
for i, f in enumerate('BAk'):
    y = -1.6*i; a.plot([0, 1], [y, y], color="#999999", lw=.8); a.text(-.02, y, NM[f], ha="right", va="center", color=C[f])
    for x, ss in mom[f].items():
        for s in ss: a.plot([x, x], [y, y+.5*s], color=C[f], lw=1.2 if f == 'k' else 2.4)
        if f != 'k': a.plot([x, x], [y-.55, -3.8], color=C[f], lw=.6, ls=":", zorder=0)
a.set_xlim(-.25, 1.02); a.set_ylim(-3.9, .8); a.axis("off"); a.set_title(f"moments of the groups in a tree of {nb} nodes (up = low end, down = high end);\nthe children keep one family, whichever parent they have", fontsize=11)
best = None
for seed in range(3000):
    fm, pr = tree(SP(3, 2, (1, 2), (3, 5), (1, 3)), random.Random(seed)); n = 1+sum(map(len, fm.values()))
    if not 28 <= n <= 40 or any(sum(p == v for p in pr.values()) == 0 for f in 'ABk' for v in fm[f]): continue
    try: e, *_ = run(fm, pr, 1, seed)
    except Exception: continue
    if best is None or e < best[0]: best = (e, dict(run.lab), pr, n, seed)
e, lab, pr, n, seed = best; P = {lab[v]: lab[p] for v, p in pr.items()}; col = {lab[v]: C[v[0]] for v in pr}; col[0] = "black"
assert sorted(lab.values()) == list(range(n)); L = sorted(abs(v-p) for v, p in P.items()); assert max(abs(sum(x <= q for x in L)-q) for q in range(n)) == e
pos, nx = {}, [0]
def place(v, d):
    ch = sorted(c for c in P if P[c] == v)
    if ch: x = [place(c, d+1) for c in ch]; pos[v] = (sum(x)/len(x), -d)
    else: pos[v] = (nx[0], -d); nx[0] += 1
    return pos[v][0]
place(0, 0)
for v, p in P.items(): t.plot(*zip(pos[v], pos[p]), color=col[v], lw=1.3, zorder=1)
for v in pos: t.scatter(*pos[v], s=230, color=col[v], zorder=2); t.text(*pos[v], v, color="white", ha="center", va="center", fontsize=8, zorder=3)
t.axis("off"); t.set_title(f"a real tree of {n} nodes: blue and orange are two families of parents, green is one family of children", fontsize=10.5)
for v, p in P.items(): l.add_patch(Arc(((v+p)/2, 0), abs(v-p), abs(v-p)*.6, theta1=0, theta2=180, color=col[v], lw=1.2))
for v in range(n): l.scatter(v, 0, s=210, color=col[v], zorder=2); l.text(v, 0, v, color="white", ha="center", va="center", fontsize=8, zorder=3)
l.set_xlim(-.7, n-.3); l.set_ylim(-.9, n*.32); l.axis("off"); l.set_title(f"its linear diagram, numbered by the program: the k-th shortest edge has length within {e} of k", fontsize=11)
plt.tight_layout(); plt.savefig("figures/depth_log.png", dpi=105); print(n, e, seed, nb, eb)
