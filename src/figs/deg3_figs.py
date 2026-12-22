"""Pictures for src/deg3/WRITEUP.md and the glossary: figures/gloss_corner_leaf.png, gloss_end_lemma.png,
deg3_nineteen.png, deg3_moves.png.  Every line drawn is found here by trying all and checked from the definition.
Usage (repo root): python3 src/figs/deg3_figs.py"""
import sys; sys.path.insert(0, "src/figs")
from gloss_lib import *
from itertools import permutations
def sides(E, r=0):
    P = parent_map(E, r); c = {}
    def d(x):
        k = 0
        while x != r: x = P[x]; k += 1
        return k
    return {x: d(x) % 2 for x in P}
def gap_lines(E):
    """all lines with a gap under every arc: the root's side on the left, slot = place from the outer (left) end;
    the other side on the right, its places counted from the right end"""
    c = sides(E); A = [x for x in c if not c[x]]; B = [x for x in c if c[x]]
    for p in permutations(A):
        for q in permutations(B):
            f = {x: i for i, x in enumerate(p + q)}
            if graceful(f, E): yield f
def out(f, n): f.tight_layout(); f.savefig(f"figures/{n}.png", dpi=150, bbox_inches="tight", facecolor="white"); plt.close(f); print(n)

def corner_leaf():
    E = parse("((()())(()))"); N = len(nodes(E)) - 1
    # a line whose longest arc (slot 0 to slot N) has a leaf at one end, not the root
    g = next(g for g in gap_lines(E) if any(deg(E, x) == 1 and x != 0 and g[x] in (0, N) for x in nodes(E)) and g[0] == 2)
    y = next(x for x in nodes(E) if deg(E, x) == 1 and g[x] in (0, N) and x != 0)
    assert alone(g, E, y)
    f2, E2 = remove(g, E, [y]); assert graceful(f2, E2)
    fg, ax = fig(2, 13, 3.9)
    line(ax[0], g, E, {0: ROOT, y: GREEN}, {e: GREEN for e in E if y in e}, "A corner leaf: a leaf at one end of the longest arc", "Take it away and close up: the rest is again a line with a gap under every arc.\nPut it back on the end next to its neighbour: always allowed.", names={0: "root", y: "leaf"}, gaps=[(sum(1 for v in sides(E).values() if v == 0), GREY, "gap")])
    line(ax[1], f2, E2, {0: ROOT}, {}, "The same line without the corner leaf", "Its neighbour now stands at the outer end of its side.", names={0: "root"}, gaps=[(sum(1 for v in sides(E).values() if v == 0) - (sides(E)[y] == 0), GREY, "gap")])
    save(fg, "corner_leaf")

def end_lemma():
    # a line whose first two slots hold leaves: the longest three arcs all start at the last slot
    found = None
    for nm in ("((()())(()))", "((()())()(()))", "(((()())())())", "((()())(())())", "(((()()))(()))"):
        E = parse(nm); N = len(nodes(E)) - 1
        for g in gap_lines(E):
            inv = {s: x for x, s in g.items()}
            if deg(E, inv[0]) == 1 and deg(E, inv[1]) == 1 and deg(E, inv[2]) > 1:
                w = inv[N]; assert {inv[0], inv[1], inv[2]} <= set(nbrs(E, w)); found = g; break
        if found: break
    assert found
    fg, ax = fig(1, 8, 4.4)
    line(ax[0], g, E, {inv[0]: GREEN, inv[1]: GREEN, w: BLUE}, {(a, b): BLUE for a, b in E if w in (a, b) and {g[a], g[b]} & {0, 1, 2}},
         "Leaves on the first places of a side", "The arcs of lengths %d, %d and %d must start at the far end (slot %d).\nSo the node there is joined to both leaves and to slot 2." % (N, N - 1, N - 2, N), gaps=[(sum(1 for x in sides(E).values() if x == 0), GREY, "gap")])
    save(fg, "end_lemma")

def nineteen():
    """the 19-node branch with the root on slot 2: why it cannot be"""
    nm = "((()((()())(()())))(()((()())(()()))))"; E = parse(nm)
    fg, ax = plt.subplots(1, 2, figsize=(15, 5.6), gridspec_kw={"width_ratios": [1.1, 1]})
    c = sides(E); d3 = [x for x in nodes(E) if c[x] == 0 and deg(E, x) == 3]; kids = nbrs(E, 0)
    tree(ax[0], E, nc={0: ROOT, **{x: BLUE for x in d3}, **{x: AMBER for x in kids}}, s=260,
         title="The exception on 19 nodes", cap="Root (red), its two children a (amber), the two nodes d with 3 edges on the root's side (blue).\nAll six nodes on the other side have 3 edges. Each child of the root has exactly one leaf.")
    a = ax[1]; n = 19; f = 13
    a.plot([-0.45, n - 0.55], [0, 0], color=GREY, lw=1, zorder=1)
    for s in range(n):
        fc = ROOT if s == 2 else (GREEN if s in (0, 1) else "white")
        node(a, s, 0, s, fc, s=260, fs=8)
    for lo, hi, col in ((0, 18, GREEN), (1, 18, GREEN), (2, 18, ROOT)): arc(a, lo, hi, col, 2.2)
    a.plot([f - 0.5] * 2, [-0.4, 8.5], color=GREY, lw=1.4, ls=":")
    a.text(f - 0.5, -0.9, "gap", ha="center", fontsize=9.5, color=GREY)
    a.text(9, -1.6, "Root on slot 2. Balance: 2 + 2·(p + p') = 30, so the blue nodes stand on p + p' = 14, both on slot 3 or later.\n"
           "So slots 0 and 1 hold leaves (green). Then the arcs of lengths 18, 17, 16 all start at slot 18,\n"
           "and the node there is joined to two leaves and to the root. It would be a child of the root\nwith two leaves. There is none: slot 2 is impossible, and slot 10 by turning the line round.",
           ha="center", va="top", fontsize=10, color=INK)
    a.set_xlim(-1, n); a.set_ylim(-5, 9); a.set_aspect("equal"); a.axis("off"); a.set_title("Why slot 2 fails", fontsize=11.5, color=INK)
    out(fg, "deg3_nineteen")

def moves():
    """shares of (branch, slot) reached by each move, from src/deg3/tables/moves.txt"""
    rows = [l.split() for l in open("src/deg3/tables/moves.txt") if l.strip() and not l.startswith("#")]
    xs = [r[0] for r in rows]
    fg, a = plt.subplots(figsize=(8.6, 4.8))
    for k, col, lab in ((1, GREEN, "a leaf away from the root comes off"), (2, BLUE, "one edge cut, not at the root"), (3, AMBER, "a corner leaf"), (4, ROOT, "cuts at the root only")):
        a.plot(range(len(xs)), [float(r[k]) for r in rows], marker="o", color=col, lw=2, label=lab)
    a.set_xticks(range(len(xs))); a.set_xticklabels([x.replace("s", " (sample)") for x in xs]); a.set_xlabel("nodes"); a.set_ylabel("% of (branch, slot) reached")
    a.set_ylim(0, 102); a.legend(frameon=False, fontsize=9.5, loc="center right"); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Branches with at most 3 edges at a node: which single move is available", fontsize=11.5, color=INK)
    out(fg, "deg3_moves")
run([corner_leaf, end_lemma, nineteen, moves])
