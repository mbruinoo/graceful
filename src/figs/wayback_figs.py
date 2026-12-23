"""Pictures for src/jump0/WAYBACK.md and the glossary: figures/gloss_exchange_way_back.png, gloss_piece_layout.png, figures/wayback_never.png.
Every labelling is checked here from the definition. Usage (repo root): python3 src/figs/wayback_figs.py"""
import sys; sys.path[:0] = ["src/figs"]
from gloss_lib import *
def ed(s): return [tuple(map(int, e.split("-"))) for e in s.split()]
def layout_fig():
    # out/pieces st4x2 0 1 2 5 0: a node with four branches, each a node with two leaves
    E = ed("0-1 1-2 1-3 0-4 4-5 4-6 0-7 7-8 7-9 0-10 10-11 10-12"); lab = [10, 0, 12, 11, 7, 2, 3, 4, 6, 5, 1, 9, 8]; f = dict(enumerate(lab)); assert graceful(f, E) and is_tree(E)
    P = [({0, 1, 2, 3, 10, 11, 12}, BLUE), ({4, 5, 6}, GREEN), ({7, 8, 9}, "#b7a5dd")]; cut = [(0, 4), (0, 7)]; nc = {x: c for s, c in P for x in s}
    ec = {e: (AMBER if e in cut else nc[e[0]]) for e in E}; assert sorted(L(f, e) for e in cut) == [13 - 10, 13 - 7]
    fg, ax = fig(2, 17, 5.6, ratios=[1, 1.5])
    tree(ax[0], E, nc=nc, ec=ec, title="1. Cut two edges: three caterpillars", cap="13 nodes. The amber edges are cut.\nPieces of 7, 3 and 3 nodes.")
    line(ax[1], f, E, nc, ec, "2. Lay the pieces from the outside in, each as a zigzag", "Lengths left free: 13 - 7 = 6 and 13 - 7 - 3 = 3. The two amber edges have lengths 6 and 3,\nso every length occurs once. The first joint's length goes to the last piece: any order is allowed.")
    save(fg, "piece_layout")
def back():
    import random; random.seed(5); n = 9
    while True:
        c = list(range(n)); B = []
        for k in range(n - 1, 0, -1):
            i = random.choice([i for i in range(n - k) if c[i] != c[i + k]]); B.append((i, i + k)); c = [c[i] if z == c[i + k] else z for z in c]
        if max(deg(B, x) for x in range(n)) > 4: continue
        W = [(e, (i, i + 3)) for e in B if e[1] - e[0] == 3 for i in range(n - 3) if not {i, i + 3} & set(e) and is_tree([q for q in B if q != e] + [(i, i + 3)])]
        if W: break
    e, g = W[0]; T = [q for q in B if q != e] + [g]; f = {x: x for x in range(n)}; assert graceful(f, B) and graceful(f, T) and not {*e} & {*g}
    fg, ax = fig(2, 16, 4.6)
    line(ax[0], f, B, {}, {e: AMBER}, "A tree S", "The amber edge %d-%d has length 3." % e); line(ax[1], f, T, {}, {g: GREEN}, "A tree T, one edge exchanged", "The green edge %d-%d also has length 3. No node moved." % g); save(fg, "exchange_way_back")
def never():
    X = [("0-2 0-4 0-5 1-4 2-3", (0, 5), (0, 5))]
    X = [("0-2 2-3 1-4 0-4 0-5", (0, 2), (3, 4), "6 nodes"), ("3-5 3-4 4-6 2-5 1-5 0-5 0-6 0-7 0-8", (0, 6), (3, 5), "9 nodes"), ("1-3 1-2 2-4 5-8 3-7 1-6 0-6 0-7 0-8", (0, 7), (1, 3), "9 nodes"), ("3-5 3-4 4-6 2-5 1-5 0-5 0-6 0-7 0-8 0-9", (0, 6), (3, 5), "10 nodes")]
    fg, ax = fig(4, 19, 4.6)
    for a, (s, e, g, t) in zip(ax, X):
        E = [q for q in ed(s) if q != g]; assert is_tree(E); pos = layout(E); tree(a, E, ec={e: AMBER}, title=t, pos=pos); a.plot([pos[g[0]][0], pos[g[1]][0]], [pos[g[0]][1], pos[g[1]][1]], color=GREEN, lw=2.6, ls="--", zorder=1)
    fg.suptitle("Take out amber, put in dashed green: no graceful labelling gives the two the same length", y=0.02, fontsize=13); fg.savefig("figures/wayback_never.png", dpi=130, bbox_inches="tight", facecolor="white"); print("figures/wayback_never.png")
if __name__ == "__main__": layout_fig(); back(); never()
