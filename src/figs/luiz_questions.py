"""One lobster for each of Questions 7.2 and 7.3 of Luiz's thesis (2018): find an
alpha-labelling, check it, draw it.  python3 src/figs/luiz_questions.py"""
import os, random, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def build(word):
    """word: inner spine nodes, 0 bare, L leaf, P path of 2 nodes, C node with 2 leaves."""
    edges, spine, n = [], [0], 1
    def add(p):
        nonlocal n
        edges.append((p, n)); n += 1
        return n - 1
    hang = []
    for c in word + "E":                      # E = the end leaf
        s = add(spine[-1]); spine.append(s)
        if c == "L": hang.append(add(s))
        if c == "P": a = add(s); hang += [a, add(a)]
        if c == "C": a = add(s); hang += [a, add(a), add(a)]
    return n, edges, set(spine)

def alpha(n, edges, seed=0, limit=200000):
    """Sum form: places 0.. on each colour side, edge sums 0..n-2 once each."""
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    side = [None] * n; side[0] = 0; order = [0]; par = {}
    for u in order:
        for v in adj[u]:
            if side[v] is None:
                side[v] = 1 - side[u]; par[v] = u; order.append(v)
    size = [side.count(0), side.count(1)]
    rng = random.Random(seed)
    while True:
        place = [None] * n; free = [set(range(size[0])), set(range(size[1]))]
        sums = set(); steps = 0
        def go(i):
            nonlocal steps
            if i == n: return True
            v = order[i]
            cand = list(free[side[v]]); rng.shuffle(cand)
            for x in cand:
                steps += 1
                if steps > limit: return False
                s = None if i == 0 else x + place[par[v]]
                if s is not None and s in sums: continue
                place[v] = x; free[side[v]].remove(x)
                if s is not None: sums.add(s)
                if go(i + 1): return True
                free[side[v]].add(x)
                if s is not None: sums.remove(s)
            return False
        if go(0):
            k = size[0]
            return [k - 1 - place[v] if side[v] == 0 else k + place[v] for v in range(n)]

def check(n, edges, lab):
    assert sorted(lab) == list(range(n))
    assert sorted(abs(lab[u] - lab[v]) for u, v in edges) == list(range(1, n))
    k = max(min(lab[u], lab[v]) for u, v in edges)
    assert all(min(lab[u], lab[v]) <= k < max(lab[u], lab[v]) for u, v in edges)
    return k

CASES = [("0P0P0PLL", "Question 7.2: no Y-leg, both ends forbidden (0P at the start, PLL at the end)"),
         ("0P0C0P0", "Question 7.3: a Y-leg in the middle")]
fig, axes = plt.subplots(2, 1, figsize=(10, 9.5))
for ax, (word, title) in zip(axes, CASES):
    n, edges, spine = build(word)
    lab = alpha(n, edges)
    k = check(n, edges, lab)
    print(word, n, "nodes; labels in node order:", lab, "; edges:", edges)
    for u, v in edges:
        a, b = sorted((lab[u], lab[v]))
        on_spine = u in spine and v in spine
        ax.add_patch(Arc(((a + b) / 2, 0), b - a, b - a, theta1=0, theta2=180,
                         lw=2.2 if on_spine else 1.0, color="black" if on_spine else "#2a6fb0"))
    ax.plot(range(n), [0] * n, "o", ms=13, mfc="white", mec="black", zorder=3)
    for v in range(n):
        ax.text(lab[v], 0, str(lab[v]), ha="center", va="center", fontsize=8, zorder=4)
    ax.axvline(k + 0.5, ls=":", color="#c0392b")
    ax.set_title(f"{title}\nword {word}, {n} nodes; every arc is above the gap between {k} and {k+1}", fontsize=10)
    ax.set_xlim(-0.8, n - 0.2); ax.set_ylim(-0.8, (n - 1) / 2 + 0.3)
    ax.set_aspect("equal"); ax.axis("off")
fig.text(0.5, 0.01, "thick black arcs: the spine (a longest path); blue arcs: the legs", ha="center", fontsize=9)
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig(os.path.join(os.path.dirname(__file__), "..", "..", "figures", "luiz_questions.png"), dpi=150)
