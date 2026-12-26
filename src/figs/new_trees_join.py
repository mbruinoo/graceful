"""Pictures for notes/new_trees_from_placement_26dec.md: a 40-node tree built by the rule, with its linear diagram.
Needs src/newtrees/place (g++ -O2 -o place place.cpp; or PLACE=path). Prints which known classes the trees are outside of."""
import os, sys, itertools
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, os.path.join(R, "src", "newtrees"))
import random; random.seed(5)
from join import caterpillar, sides, graceful, ask, join_any, in_U2
import networkx as nx
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
core = (6, [(0,1),(0,2),(1,3),(1,4),(2,5)])          # node 0 = the node that never gets the number 0
lab0 = [p for p in itertools.permutations(range(6)) if graceful(6, core[1], p)]
print("core: numbers node 0 can have:", sorted({p[0] for p in lab0}))
W = ["1011001101", "10110100111", "110110011011"]; assert all(in_U2(w) for w in W)
#      new node x (spine step)   node of the piece before
J = [(5, None), (2, 5), (8, 6)]                       # 0-based spine steps
from zigzag_only import fits
for k in (2, 3): print(f'{k} caterpillars: zigzags alone fit along these edges:', bool(fits({1, 2, 3, 4}, 6, W[:k], J[:k])))
pieces = [caterpillar(w) for w in W]
f = ask(0, *core, [(0, -1)]); T = core; col = ["k"]*6; last = None; pos = {0:(0,0),1:(-1,.45),2:(1,.45),3:(-1.6,.95),4:(-.7,1.1),5:(1.5,1)}
COL = ["#1f5fa8", "#c0392b", "#2e8b57"]; ox, oy = 0, 0; stages = []
for i, (n, e, sp) in enumerate(pieces):
    x = sp[J[i][0]]; y = 0 if i == 0 else last[J[i][1]]
    r, why = join_any((n, e), x, T, y, f); assert r, why
    yx, yy = pos[y]; pos = {v+n: p for v, p in pos.items()}; here = yy-1.5
    for k, s in enumerate(sp):
        X = yx + (k-J[i][0])*1.0; pos[s] = (X, here)
        for a, b in e:
            if a == s and b not in sp: pos[b] = (X+.28, here+.5)
    T, f = r; col = [COL[i]]*n + col; last = sp
    n_, e_ = T; assert graceful(n_, e_, f); stages.append((T, list(f), list(col), dict(pos)))
for (n, e), f, _c, _p in stages[1:]:
    G = nx.Graph(e); lv = [v for v in G if G.degree(v) == 1]; miss = n-2*len(nx.max_weight_matching(G, True))
    ecc = nx.eccentricity(G); D = max(ecc.values()); best = 99
    for a in G:
        if ecc[a] == D:
            for b, d in nx.single_source_shortest_path_length(G, a).items():
                if d == D: best = min(best, max(nx.multi_source_dijkstra_path_length(G, set(nx.shortest_path(G, a, b))).values()))
    low = sorted(f); c, _ = sides(n, e); alpha = {max(f[v] for v in range(n) if c[v] == k) for k in (0, 1)}
    print(f"{n} nodes: graceful {graceful(n,e,f)}; {len(lv)} leaves; longest path {D+1} nodes; some node {best} steps from every longest path; "
          f"nodes with 3+ edges {sum(G.degree(v)>2 for v in G)}; a largest matching misses {miss} nodes; numbers in node order {f}")
    print("  edges", e)
(n, e), f, col, pos = stages[1]
fig, ax = plt.subplots(2, 1, figsize=(14, 13), gridspec_kw={"height_ratios": [4.2, 6]})
a = ax[0]
for p, q in e:
    j = col[p] != col[q]; a.plot([pos[p][0], pos[q][0]], [pos[p][1], pos[q][1]], color="#d98c00" if j else col[p], lw=3.5 if j else 1.8, zorder=1)
for v in range(n):
    a.plot(*pos[v], "o", ms=17, color=col[v], zorder=2); a.text(*pos[v], str(f[v]), color="w", ha="center", va="center", fontsize=9, zorder=3)
a.set_aspect("equal"); a.axis("off"); a.margins(.04)
a.set_title("A tree of 40 nodes: a 6-node tree (black), a caterpillar of 16 nodes (blue), one of 18 (red), joined by two edges (orange)", fontsize=12)
b = ax[1]
for p, q in e:
    l, h = sorted((f[p], f[q])); j = col[p] != col[q]
    b.add_patch(Arc(((l+h)/2, 0), h-l, (h-l)*.85, theta1=0, theta2=180, color="#d98c00" if j else col[p], lw=3 if j else 1.3))
    if j: b.text((l+h)/2, (h-l)*.425+.25, f"length {h-l}", ha="center", color="#a86b00", fontsize=11, bbox=dict(fc="w", ec="none", pad=.6))
for v in range(n):
    b.plot(f[v], 0, "o", ms=14, color=col[v], zorder=3); b.text(f[v], 0, str(f[v]), color="w", ha="center", va="center", fontsize=8, zorder=4)
b.set_xlim(-1, n); b.set_ylim(-1, n*.43); b.set_aspect("equal"); b.axis("off")
b.set_title("Its linear diagram: each piece sits in the gap of the next one; every length 1 to 39 occurs once", fontsize=12)
plt.tight_layout(); plt.savefig(os.path.join(R, "figures", "new_trees_join.png"), dpi=130)
