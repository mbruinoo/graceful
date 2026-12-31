"""figures/small_power.png: a tree with a long path cut into small node sets, each part touching at most two cut nodes; its linear diagram, re-checked."""
import sys, os, random, warnings
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../blurred")); warnings.filterwarnings("ignore")
import small_power as sp
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
C = ["#c53030", "#2b6cb0", "#2f855a", "#888888", "#805ad5"]
def tree(rng, spine):
    adj = [[]]
    def add(p): adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    v = 0; S = [0]
    for i in range(spine-1):
        v = add(v); S.append(v)
    for v in S[1:-1]:
        if rng.random() < .45:
            u = add(v)
            if rng.random() < .5: add(u)
    return adj, S
best = None
for seed in range(300):
    rng = random.Random(seed); adj, S = tree(rng, 22); n = len(adj)
    def small(adj, Q, con, k):                                              # drawing only: cut further than the program needs to
        if len(Q) <= 3: return set(Q), []
        return cut_small(adj, Q, con, k)
    def cut_small(adj, Q, contacts, k):
        root = contacts[0] if contacts else Q[0]; inC = set(Q); order, up = [root], {root: None}
        for v in order:
            for w in adj[v]:
                if w in inC and w != up[v]: up[w] = v; order.append(w)
        T = set(contacts) | {root}; left = {}; marks = {}
        for v in reversed(order):
            ch = [w for w in adj[v] if w in inC and up.get(w) == v]; left[v] = 1+sum(left[w] for w in ch)
            if left[v] > len(Q)/k: T.add(v)
            if v in T: left[v] = 0
            br = sum(marks[w] for w in ch)
            if br >= 2: T.add(v); left[v] = 0
            marks[v] = int(v in T or br > 0)
        parts = []; seen = set(T)
        for v in order:
            if v not in seen:
                P = [v]; seen.add(v)
                for x in P:
                    for w in adj[x]:
                        if w in inC and w not in seen: seen.add(w); P.append(w)
                parts.append(P)
        return T, parts
    sp.cut = small; sets, par, depth, where, colour = sp.layers(adj, 3)
    if max(depth) != 2: continue
    # numbering of the picture: a graceful-like order by the sets, best of random tries at the rule "same orientation as the parent set"
    for t in range(60):
        r = random.Random(1000*seed+t); T = {0: 0.}; O = {0: 1}
        for i in range(1, len(sets)): T[i] = r.random()*.999+.001; O[i] = O[par[i]] if r.random() < .8 else -O[par[i]]
        lab = {}; p, q = 0, n-1
        for i in sorted(T, key=T.get):
            for v in sets[i]:
                if (colour[v] == 0) == (O[i] > 0): lab[v] = p; p += 1
                else: lab[v] = q; q -= 1
        L = sorted(abs(lab[v]-lab[w]) for v in range(n) for w in adj[v] if v < w); e = max(abs(sum(x <= z for x in L)-z) for z in range(n))
        if best is None or e < best[0]: best = (e, lab, adj, S, sets, par, depth, where)
e, lab, adj, S, sets, par, depth, where = best; n = len(adj); assert sorted(lab.values()) == list(range(n))
fig, (t, l) = plt.subplots(2, 1, figsize=(16, 10), height_ratios=[1, 1.5]); pos = {v: (i, 0) for i, v in enumerate(S)}
for v in S:
    x = pos[v][0]
    for w in adj[v]:
        if w not in pos:
            pos[w] = (x, -1)
            for z in adj[w]:
                if z not in pos: pos[z] = (x, -2)
col = lambda v: C[depth[where[v]]]
for v in range(n):
    for w in adj[v]:
        if v < w: t.plot(*zip(pos[v], pos[w]), color="#777777", lw=1.3, zorder=1)
for v in range(n): t.scatter(*pos[v], s=270, color=col(v), zorder=2); t.text(*pos[v], lab[v], color="white", ha="center", va="center", fontsize=9, zorder=3)
for i, m in enumerate(["first cut: the tree falls into parts", "second cut, inside every part", "third cut: nothing is left"]): t.scatter([], [], s=150, color=C[i], label=m)
t.legend(loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(.5, 1.02), fontsize=11); t.set_ylim(-2.4, 1.1); t.axis("off")
t.set_title(f"a tree of {n} nodes with a long path; every part between cut nodes touches at most two of them", fontsize=12)
for v in range(n):
    for w in adj[v]:
        if v < w:
            a, b = sorted((lab[v], lab[w])); d = v if depth[where[v]] > depth[where[w]] else w; l.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.6, theta1=0, theta2=180, color=col(d), lw=1.3))
for v in range(n): l.scatter(lab[v], 0, s=230, color=col(v), zorder=2); l.text(lab[v], 0, lab[v], color="white", ha="center", va="center", fontsize=8, zorder=3)
l.set_xlim(-.7, n-.3); l.set_ylim(-.9, n*.32); l.axis("off"); l.set_title(f"its linear diagram, whole sets placed one after another (times found by random tries): the k-th shortest edge has length within {e} of k", fontsize=12)
plt.tight_layout(); plt.savefig("figures/small_power.png", dpi=105); print(n, e, len(sets), max(map(len, sets)))
