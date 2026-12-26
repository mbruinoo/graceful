"""figures/walls_one_wall.png and figures/walls_levels.png for notes/walls_dimensions_26dec.md. Every line drawn is checked."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gloss_lib import *
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "figures")
def lin(a, f, E, col, fill, title):
    for u, v in E: arc(a, *sorted((f[u], f[v])), col=col.get((u, v), INK), lw=2.6 if (u, v) in col else 1.5)
    for x, s in f.items(): node(a, s, 0, s, fc=fill.get(x, "white"), s=330)
    a.set_title(title, fontsize=11); a.set_xlim(-.6, len(f) - .4); a.set_ylim(-.6, (len(f) - 1) * .45 + .75); a.set_aspect("equal"); a.axis("off")
# --- one wall, on the path of 5 nodes: lengths 3 and 4 trade, and the length-1 edge turns over
E = [(0, 1), (1, 2), (2, 3), (3, 4)]; g = dict(enumerate((3, 0, 4, 2, 1))); h = dict(enumerate((4, 0, 3, 1, 2)))
assert graceful(g, E) and graceful(h, E)
assert [L(g, e) for e in E] == [3, 4, 2, 1] and [L(h, e) for e in E] == [4, 3, 2, 1]
up = lambda f: [f[b] > f[a] for a, b in E]; assert [i for i in range(4) if up(g)[i] != up(h)[i]] == [3]
import string
fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); col = {(0, 1): ROOT, (1, 2): BLUE, (3, 4): GREEN}
for a, f, t in ((ax[0], g, "before: red 3, blue 4"), (ax[1], h, "after: red 4, blue 3, green turned over")):
    lin(a, f, E, col, {4: G1}, t)
    for x, s0 in f.items(): a.text(s0, -.42, string.ascii_uppercase[x], ha="center", va="center", fontsize=10, color=GREY)
    a.set_ylim(-.65, 2.4)
fig.suptitle("One wall crossed on the path A-B-C-D-E: red and blue trade lengths; the green length-1 edge turns over", fontsize=11.5, y=.99)
fig.tight_layout(); fig.savefig(f"{OUT}/walls_one_wall.png", dpi=170); plt.close(fig)
# --- levels: the spider with three legs of 2 edges, a leaf comes off, three levels
E = [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6)]; g = dict(enumerate((0, 1, 4, 6, 2, 5, 3)))
q, F = remove(g, E, [6]); assert graceful(g, E) and graceful(q, F)
def levels(f, E):
    P = parent_map(E); h = {}
    for x, p in P.items(): h[x] = 0 if p is None else h[p] + (1 if f[x] > f[p] else -1)
    lo = min(h.values()); return {x: v - lo for x, v in h.items()}
H = levels(g, E); assert max(H.values()) == 2 and all(H[x] == v for x, v in levels(q, F).items())
assert not [1 for z in lines(E) for y in leaves(E) if max(levels(z, E).values()) == 1 and alone(z, E, y)]
FC = {0: B1, 1: Y1, 2: G1}
fig, ax = plt.subplots(2, 2, figsize=(11, 7.4), gridspec_kw=dict(height_ratios=[1, 1.25]))
for a, l, D, t in ((ax[0, 0], g, E, "7 nodes, three levels; the red node is a leaf"), (ax[0, 1], q, F, "the leaf deleted, its gap closed: still graceful")):
    for u, v in D: a.plot([l[u], l[v]], [H[u], H[v]], color=ROOT if 6 in (u, v) else INK, lw=1.8, zorder=1); a.text((l[u] + l[v]) / 2, (H[u] + H[v]) / 2, L(l, (u, v)), fontsize=10, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1), zorder=2)
    for x in l: node(a, l[x], H[x], l[x], fc=FC[H[x]], s=360, ec=ROOT if x == 6 else INK, lw=2.6 if x == 6 else 1.5)
    for i, w in enumerate(("bottom", "middle", "top")): a.text(-1.0, i, w, ha="right", va="center", fontsize=10, color=GREY)
    a.set_xlim(-2, 6.6); a.set_ylim(-.4, 2.4); a.axis("off"); a.set_title(t, fontsize=11)
lin(ax[1, 0], g, E, {(5, 6): ROOT}, {x: FC[H[x]] for x in g}, "the same labelling as a linear diagram")
lin(ax[1, 1], q, F, {}, {x: FC[H[x]] for x in q}, "the smaller one, as a linear diagram")
fig.suptitle("Every edge goes up exactly one level, from its smaller number to its larger number", fontsize=12.5); fig.tight_layout(); fig.savefig(f"{OUT}/walls_levels.png", dpi=170)
