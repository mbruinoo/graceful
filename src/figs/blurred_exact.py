"""figures/blurred_exact.png: the depth-first numbering of a tree of 14 nodes, and one trade of two numbers
(same colour) after which every block of 3 lengths holds exactly 3 edges."""
import os, random, itertools
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

n, C = 14, 3
def number(par):
    kids = [[] for _ in range(n)]
    for i in range(1, n): kids[par[i]].append(i)
    size = [1] * n; col = [0] * n
    for u in range(n - 1, 0, -1): size[par[u]] += size[u]
    for u in range(1, n): col[u] = 1 - col[par[u]]
    st = [0]; x = [0] * n; c = [0, 0]
    while st:
        u = st.pop(); x[u] = c[0] if col[u] == 0 else n - 1 - c[1]; c[col[u]] += 1
        st.extend(sorted(kids[u], key=lambda k: -size[k]))
    return x, col
def counts(par, x):
    c = [0] * 5
    for i in range(1, n): c[(abs(x[i] - x[par[i]]) - 1) // C] += 1
    return c
want = [3, 3, 3, 3, 1]
for seed in range(100000):
    rng = random.Random(seed); par = [-1] + [rng.randrange(max(0, i - 4), i) for i in range(1, n)]
    deg = [0] * n
    for i in range(1, n): deg[i] += 1; deg[par[i]] += 1
    if max(deg) > 3: continue
    x, col = number(par)
    if sum(abs(a - b) for a, b in zip(counts(par, x), want)) != 2: continue
    found = None
    for u, v in itertools.combinations(range(n), 2):
        if col[u] != col[v]: continue
        y = x[:]; y[u], y[v] = y[v], y[u]
        if counts(par, y) == want: found = (u, v, y); break
    if found: break
u, v, y = found
cols = ["#2a78d6", "#eb6834", "#1baf7a", "#4a3aa7", "#999999"]
fig, axes = plt.subplots(2, 1, figsize=(10, 9))
for ax, f, title in [(axes[0], x, "depth-first numbering"), (axes[1], y, f"after the two red nodes trade numbers {x[u]} and {x[v]}")]:
    ax.plot([-.5, n - .5], [0, 0], color="#999", lw=1)
    for i in range(1, n):
        a, b = sorted((f[i], f[par[i]])); d = b - a; c = cols[(d - 1) // C]
        ax.add_patch(Arc(((a + b) / 2, 0), d, d, theta1=0, theta2=180, color=c, lw=2))
        ax.text((a + b) / 2, d / 2 + .05, str(d), ha="center", va="bottom", color=c, fontsize=10)
    for w in range(n):
        ax.plot(f[w], 0, "o", ms=17, mfc="#c33" if w in (u, v) else "white", mec="#222")
        ax.text(f[w], 0, str(f[w]), ha="center", va="center", fontsize=9, color="white" if w in (u, v) else "black")
    cnt = counts(par, f)
    ax.set_title(f"{title}: blocks 1-3, 4-6, 7-9, 10-12, 13 hold {', '.join(map(str, cnt))} (wanted 3, 3, 3, 3, 1)", fontsize=11)
    ax.set_xlim(-.7, n - .3); ax.set_ylim(-.8, 7.4); ax.set_aspect("equal"); ax.axis("off")
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/blurred_exact.png"), dpi=130, bbox_inches="tight")
print(seed, par, x, y)
