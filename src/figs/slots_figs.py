"""Draws figures/slots_fill.png, slots_balance.png, slots_tail.png, slots_crowd.png, slots_marked.png, slots_wide.png (src/slots/WRITEUP.md).
Every line drawn is found here by trying all of them and checked from the definition; the shares are read from src/slots/tables/fill.txt.
Usage (repo root): python3 src/figs/slots_figs.py"""
import sys; sys.path.insert(0, "src/figs")
from gloss_lib import *
from itertools import permutations
def sides(E, r=0):
    P = parent_map(E, r); c = {}
    for x in sorted(P, key=lambda x: len(chain(P, x))): c[x] = 0 if x == r else 1 - c[P[x]]
    return c
def chain(P, x):
    o = [x]
    while P.get(o[-1]) is not None and o[-1] != 0: o.append(P[o[-1]])
    return o
def gap_lines(E):
    """all lines with a gap under every arc, root 0 on the left side, its slot = its place from outside"""
    c = sides(E); A = [x for x in c if not c[x]]; B = [x for x in c if c[x]]
    for p in permutations(A):
        for q in permutations(B):
            f = {x: i for i, x in enumerate(p + q)}
            if graceful(f, E): yield f
def out(f, n): f.tight_layout(); f.savefig(f"figures/{n}.png", dpi=150, bbox_inches="tight", facecolor="white"); plt.close(f); print(n)

def fill():
    T = {}
    for l in open("src/slots/tables/fill.txt").read().split("\n")[1:]:
        if l: D, n, a, full, bal, end, oth, no = map(int, l.split()); T.setdefault(D, []).append((n, 100 * bal / a))
    f, a = plt.subplots(figsize=(8.4, 4.8))
    for D, col, t in ((3, GREEN, "at most 3 edges at a node"), (4, BLUE, "at most 4"), (5, AMBER, "at most 5"), (99, ROOT, "all branches")):
        x = [p for p in T[D] if p[0] >= 5]; a.plot(*zip(*x), color=col, lw=2, marker="o", ms=5); n, y = x[-1]
        a.annotate(f"{t}: {y:.2f} %", (n, y), xytext=(8, -9 if D == 4 else 3 if D == 3 else 0), textcoords="offset points", va="center", fontsize=10, color=INK)
    a.set_xlim(4.6, 22.5); a.set_ylim(40, 103); a.set_xticks(range(5, 19)); a.set_xlabel("nodes in the branch"); a.set_ylabel("branches, %")
    a.set_title("Share of branches whose root reaches every slot that the balance rule allows", fontsize=12, color=INK, loc="left")
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.grid(axis="y", color=PALE); a.set_axisbelow(True); out(f, "slots_fill")

def balance():
    E = parse("((())((())()))"); c = sides(E); f = next(g for g in gap_lines(E) if g[0] == 0 or True)
    nl = sum(1 for x in c if not c[x]); N = len(c); fg, ax = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={"width_ratios": [1.25, 1]})
    inner = [x for x in c if deg(E, x) > 1]; mid = lambda x: (nl - 1) / 2 if not c[x] else nl + (N - nl - 1) / 2
    away = lambda x: (f[x] - mid(x)) if not c[x] else (mid(x) - f[x]); tot = sum((deg(E, x) - 1) * away(x) for x in inner); assert tot == 0
    t = " + ".join(f"{deg(E, x) - 1}·({away(x):+g})" for x in sorted(inner, key=lambda x: f[x]))
    line(ax[0], f, E, {x: (ROOT if x == 0 else BLUE) for x in inner}, {}, "A line with a gap under every arc", "", gaps=[(nl, GREEN, "gap")])
    for s, m in ((0, (nl - 1) / 2), (1, nl + (N - nl - 1) / 2)): ax[0].annotate("middle of\nthis side", (m, -0.33), xytext=(m, -1.3), ha="center", fontsize=9, color=AMBER, arrowprops=dict(arrowstyle="->", color=AMBER))
    lo, hi = ax[0].get_ylim(); ax[0].set_ylim(min(lo, -3), hi)
    ax[0].text((N - 1) / 2, -2.2, f"coloured nodes (not leaves): (edges - 1) × steps from the middle (+ towards the gap)\n{t} = 0", ha="center", va="top", fontsize=10.5, color=INK)
    S = parse("((())(())(()))"); assert not list(gap_lines(S))
    tree(ax[1], S, nc={0: ROOT, 1: BLUE, 3: BLUE, 5: BLUE}, title="The smallest tree with no such line", cap="The three blue nodes fill their side: together 0.\nThe red node has 4 places, all off the middle: 2 × (±½ or ±1½) is never 0.")
    out(fg, "slots_balance")

def tail():
    B = parse("((())(()))"); L_ = {g[0] for g in gap_lines(B)}; assert L_ == {1}
    C = parse("((())())"); g = next(x for x in gap_lines(C) if x[0] == 0); n = len(g)
    # new root r on slot 0 joined to the old root: turn the line round, then r in front
    E2 = C + [(n, 0)]; h = {x: n - s for x, s in g.items()}; h[n] = 0; assert graceful(h, E2)
    fg, ax = plt.subplots(1, 3, figsize=(15, 4))
    line(ax[0], g, C, {0: ROOT}, {}, "c stands on slot 0", "", names={0: "c"})
    line(ax[1], h, E2, {n: ROOT, 0: AMBER}, {(n, 0): ROOT}, "turned round, and a new root b in front:\nb stands on slot 0", "", names={0: "c", n: "b"})
    tree(ax[2], parse("(((())(())))"), nc={0: ROOT, 1: AMBER}, lab=["b", "c", "", "", "", ""], title="The way back works too", cap="c, with two legs of 2, can only stand on the middle slot, not on 0.\nSo b cannot stand on 0, nor on the last slot,\nand no longer bare tail changes that.")
    out(fg, "slots_tail")

def crowd():
    fg, ax = plt.subplots(1, 2, figsize=(14, 4.8), gridspec_kw={"width_ratios": [1, 1.4]}); E = parse("(((())()()()())())"); P = parent_map(E)
    S = list(gap_lines(E)); nl = 6; assert {g[0] for g in S} == {0, nl - 1}
    w = next(x for x in nodes(E) if deg(E, x) > 3); x = next(y for y in nbrs(E, w) if y and deg(E, y) == 2); z = next(y for y in nbrs(E, 0) if y != w); x1 = next(y for y in nbrs(E, x) if y != w)
    nm = {0: "b", w: "w", x: "x", z: "z", x1: "x'"}; nc = {0: ROOT, w: BLUE, x: AMBER}; lab = [nm.get(u, "") for u in nodes(E)]
    tree(ax[0], E, lab=lab, nc=nc, title="w carries a crowd of leaves (here 4)")
    g = next(g for g in S if g[0] == 0); line(ax[1], g, E, nc, {(0, z): ROOT, (x, x1): AMBER}, "w takes the middle of its side and has an arc to every node on the other side.\nOnly the longest and the shortest arc are left", "They must be b–z and x–x'. So b stands at one end of its side, x at the other. Same for any number of leaves.", names=nm)
    out(fg, "slots_crowd")

def marked():
    E = parse("(((((())))))"); assert deg(E, 5) == 1; y = 5; S = list(gap_lines(E)); all_ = {g[0] for g in S}; al = {g[0] for g in S if alone(g, E, y)}; assert al == {0, 2} and all_ == {0, 1, 2}
    fg, ax = plt.subplots(1, 3, figsize=(15, 3.8)); t = {1: "b on slot 1: y never comes off alone"}
    for a, s in zip(ax, (0, 1, 2)):
        g = next(g for g in S if g[0] == s and (s == 1 or alone(g, E, y))); line(a, g, E, {0: ROOT, y: GREEN}, {}, t.get(s, f"b on slot {s}: y comes off alone"), names={0: "b", y: "y"}, gaps=[(3, GREY, "")])
    fg.suptitle("Bare leg of 6 nodes. Slot set of b: 0, 1, 2. With the mark y: 0 and 2", fontsize=12, color=INK); out(fg, "slots_marked")
def wide():
    """a centre joined to every node of the other side: where the other arcs must go"""
    fg, ax = plt.subplots(1, 2, figsize=(14, 5.4), gridspec_kw={"width_ratios": [1, 1.15]})
    E = parse("(()(())(())(()))"); tree(ax[0], E, nc={0: ROOT}, title="Diameter 4, three neighbours of the centre are not leaves", cap="The red centre is joined to every node of its other side.\nSuch a tree never has a gap with every arc above it.")
    a = ax[1]; f, g, r = 4, 4, 1
    for i in range(f):
        for j in range(g):
            col = ROOT if i == r else GREEN if i < r and j == 0 else BLUE if i > r and j == g - 1 else PALE
            a.add_patch(plt.Rectangle((j, -i), .94, .94, color=col)); a.text(j + .47, -i + .47, i + j, ha="center", va="center", fontsize=11, color="white" if col != PALE else INK)
    for j in range(g): a.text(j + .47, 1.12, j, ha="center", color=INK)
    for i in range(f): a.text(-.25, -i + .47, i, ha="right", va="center", color=INK)
    a.text(g / 2, 1.6, "place on the other side (0 = outermost)", ha="center", color=INK); a.text(-.9, -f / 2 + 1, "place on the centre's side", rotation=90, va="center", ha="center", color=INK)
    for y, t, c in ((-r + .47, "the centre: takes the sums 1 to 4", ROOT), (.47, "sum 0 is left:\nonly in the outermost column", GREEN), (-2.5 + .47, "sums 5 and 6 are left:\nonly in the innermost column", BLUE)): a.text(g + .2, y, t, va="center", color=c, fontsize=10.5)
    a.set_xlim(-1.2, g + 4.2); a.set_ylim(-f - .9, 2.1); a.axis("off"); a.set_aspect("equal")
    a.text(g / 2, -f + .2, "Each square is a possible arc; every sum 0 to 6 is used once.\nOnly 2 columns get a second arc: at most 2 neighbours are not leaves.", ha="center", va="center", fontsize=10.5, color=INK)
    out(fg, "slots_wide")
if __name__ == "__main__":
    for g in (fill, balance, tail, crowd, marked, wide): g()
