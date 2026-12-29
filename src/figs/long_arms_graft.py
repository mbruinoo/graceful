"""One graft of src/lobster/LONG_ARMS.md on a small tree, with a real labelling: the four pieces T, U, B, A2 take
consecutive places on both sides, low to high.  Writes figures/long_arms_graft.png"""
import random, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
E, col, pc, xy = [], [], [], []
def node(piece, x, y, parent=None):
    i = len(col); col.append(0 if parent is None else 1 - col[parent]); pc.append(piece); xy.append((x, y))
    if parent is not None: E.append((parent, i))
    return i
u = node(1, 4, 0)
def stretch(piece, start, word, x0, dx):
    last, sp = start, []
    for k, c in enumerate(word):
        x = x0 + dx * k; s = node(piece if not callable(piece) else piece(k), x, xy[start][1], last); sp.append(s); last = s
        if c != "0":
            m = node(pc[s], x, xy[s][1] - 1, s)
            if c == "2": node(pc[s], x, xy[s][1] - 2, m)
    return sp
stretch(0, u, "101", 3, -1)                                  # T, drawn to the left of u
arm = node(2, 4, -1.6, u); last = arm
stretch(2, arm, "1", 4.9, .9)                               # B, the arm below u
stretch(lambda k: 1 if k == 0 else 3, u, "101210121012", 5, 1)     # S: first letter goes with u (U), the rest is A2
n = len(col); adj = [[] for _ in range(n)]
for a, b in E: adj[a].append(b); adj[b].append(a)
order = [0]; par = {0: None}
for v in order:
    for w in adj[v]:
        if w not in par: par[w] = v; order.append(w)
rng = {}; used = [0, 0]
for p in range(4):
    for c in (0, 1):
        k = sum(1 for v in range(n) if pc[v] == p and col[v] == c); rng[p, c] = range(used[c], used[c] + k); used[c] += k
def search(budget):
    pl = [None] * n; taken = [set(), set()]; sums = set(); steps = [0]
    def go(i):
        if i == n: return True
        v = order[i]; c = col[v]; opts = [q for q in rng[pc[v], c] if q not in taken[c]]; random.shuffle(opts)
        for q in opts:
            steps[0] += 1
            if steps[0] > budget: return False
            s = None if par[v] is None else q + pl[par[v]]
            if s is not None and (s in sums or s > n - 2): continue
            pl[v] = q; taken[c].add(q)
            if s is not None: sums.add(s)
            if go(i + 1): return True
            taken[c].discard(q); sums.discard(s)
        return False
    return pl if go(0) else None
random.seed(1); pl = None
for _ in range(3000):
    pl = search(20000)
    if pl: break
assert pl, "no labelling"
num = [pl[v] if col[v] == 0 else n - 1 - pl[v] for v in range(n)]
assert sorted(num) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n))
C = ["#8a8a8a", "#1f6fb4", "#d9731a", "#2e8b57"]; NAME = ["T (built so far)", "U = u and the stretch's first letter", "B (the arm)", "A2 (rest of the stretch)"]
fig, ax = plt.subplots(figsize=(13, 5.2))
for a, b in E:
    ax.plot([xy[a][0], xy[b][0]], [xy[a][1], xy[b][1]], color=C[pc[a]] if pc[a] == pc[b] else "#222222", lw=2.5 if pc[a] == pc[b] else 1.4, ls="-" if pc[a] == pc[b] else "--", zorder=1)
for v in range(n):
    ax.scatter(*xy[v], s=420, color=C[pc[v]], zorder=2, marker="o" if col[v] == 0 else "s")
    ax.text(*xy[v], str(num[v]), ha="center", va="center", color="white", fontsize=9, zorder=3, fontweight="bold")
ax.text(4, .25, "u", ha="center", fontsize=13)
for p in range(4): ax.scatter([], [], color=C[p], s=120, label=NAME[p])
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.2), ncol=4, frameon=False, fontsize=10)
ax.set_title(f"A graft on {n} nodes, graceful: numbers 0..{n-1}, edge lengths 1..{n-1}.  Each piece takes a block of numbers on each side (circles, squares).", y=-.08, fontsize=10)
ax.axis("off"); plt.tight_layout(); plt.savefig(Path(__file__).resolve().parents[2] / "figures" / "long_arms_graft.png", dpi=170)
print(n, "ok")
