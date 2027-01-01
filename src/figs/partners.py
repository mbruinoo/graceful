#!/usr/bin/env python3
"""figures/partners.png: every graceful labelling of a 5-node T - y gets its own labelling of the 6-node T,
differing in at most 1 node.  Recomputes the matching and re-checks every labelling it draws."""
import itertools, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

E = [(1, 0), (1, 2), (1, 3), (0, 4), (4, 5)]          # T; y = node 5, a leaf at node 4
y, Es = 5, E[:-1]
twin = lambda f: (f[0], f[1], f[3], f[2]) + f[4:]     # nodes 2 and 3 are interchangeable

def graceful(f, edges):
    return sorted(f) == list(range(len(f))) and sorted(abs(f[a] - f[b]) for a, b in edges) == list(range(1, len(f)))

F = [f for f in itertools.permutations(range(5)) if graceful(f, Es) and f[2] < f[3]]
G = [g for g in itertools.permutations(range(6)) if graceful(g, E)]
assert len(F) == 6 and len(G) == 12

def compare(f, g):                                     # fewest differing nodes of T - y
    best = None
    for p in range(5, -1, -1):
        for mir in (False, True):
            h = tuple(5 - x for x in g) if mir else g
            d = [u for u in range(5) if h[u] != f[u] + (f[u] >= p)]
            if best is None or len(d) < len(best[0]): best = (d, h, p)
    return best

def matching(k):
    own = {}
    def aug(i, seen):
        for g in G:
            key = min(g, twin(g))
            if key in seen or len(compare(F[i], g)[0]) > k: continue
            seen.add(key)
            if key not in own or aug(own[key][0], seen):
                own[key] = (i, g); return True
        return False
    for i in range(len(F)): aug(i, set())
    return {i: g for i, g in own.values()}

assert len(matching(0)) < 6
M = matching(1); assert len(M) == 6

def draw(ax, f, edges, x0, y0, blue, red=(), green=None):
    size = len(f)
    ax.plot([x0 - .3, x0 + size - .7], [y0, y0], color="#bbb", lw=1, zorder=0)
    for a, b in edges:
        l, r = sorted((f[a], f[b]))
        c = "#2a9d4b" if green in (a, b) else "#333"
        ax.add_patch(Arc((x0 + (l + r) / 2, y0), r - l, (r - l) * .52, theta1=0, theta2=180, color=c, lw=1.6))
    for u in range(size):
        col = "#2a9d4b" if u == green else "#d1495b" if u in red else blue
        ax.add_patch(Circle((x0 + f[u], y0), .17, color=col, zorder=3))
        ax.text(x0 + f[u], y0, "abcdey"[u], color="white", ha="center", va="center", fontsize=9, zorder=4)
        ax.text(x0 + f[u], y0 - .42, str(f[u]), ha="center", va="center", fontsize=9)

fig, ax = plt.subplots(figsize=(11, 12.4))
# the two trees
pos = {0: (2, 0), 1: (1, 0), 2: (0, .6), 3: (0, -.6), 4: (3, 0), 5: (4, 0)}
for x0, nodes, title in ((.2, 5, "T - y (5 nodes)"), (7.6, 6, "T (6 nodes): y hung on e")):
    ax.text(x0 + 1.7, 14.7, title, ha="center", fontsize=12)
    for a, b in (Es if nodes == 5 else E):
        ax.plot([x0 + pos[a][0], x0 + pos[b][0]], [13.5 + pos[a][1], 13.5 + pos[b][1]], color="#333", lw=1.4)
    for u in range(nodes):
        c = (x0 + pos[u][0], 13.5 + pos[u][1])
        ax.add_patch(Circle(c, .22, color="#2a9d4b" if u == 5 else "#3b6ea8", zorder=3))
        ax.text(*c, "abcdey"[u], color="white", ha="center", va="center", fontsize=10, zorder=4)
shown = [compare(F[i], M[i])[1] for i in range(6)]          # M[i] or its mirror image
assert len({min(g, twin(g)) for g in shown}) == 6           # the drawn partners are all different
order = sorted(range(6), key=lambda i: F[i])
for row, i in enumerate(order):
    d, g, p = compare(F[i], M[i]); assert graceful(g, E) and len(d) <= 1
    y0 = 11.2 - 2.15 * row
    draw(ax, F[i], Es, 0, y0, "#3b6ea8")
    draw(ax, g, E, 7.4, y0, "#3b6ea8", red=d, green=5)
    ax.annotate("", (6.8, y0 + .25), (4.9, y0 + .25), arrowprops=dict(arrowstyle="->", color="#666"))
    note = "nothing changes" if not d else "only %s moves" % "abcde"[d[0]]
    if p < 5: note += "\n(after opening number %d)" % p
    ax.text(5.85, y0 + .62, note, ha="center", va="center", fontsize=9, color="#d1495b" if d else "#333")
ax.set_title("Each of the 6 labellings of T - y gets its own labelling of T, differing in at most 1 old node\n"
             "(linear diagrams; b's two leaves c, d are interchangeable, so they are counted once; green = new node y)",
             fontsize=12)
ax.set_xlim(-.6, 13); ax.set_ylim(-.4, 15.1); ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), "..", "..", "figures", "partners.png"), dpi=110)
