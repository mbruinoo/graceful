"""Pictures for src/jump0/WRITEUP.md and the glossary: figures/gloss_repair.png, gloss_walk_fixed_size.png, figures/jump0_fails.png.
Labellings are found by listing or are the first failures printed by src/jump0/orders.cpp and census.cpp; each is checked here from the definition.
Usage (repo root): python3 src/figs/jump0_figs.py"""
import sys, random; sys.path[:0] = ["src/figs"]
from gloss_lib import *
def ed(s): return [tuple(map(int, e.split("-"))) for e in s.split()]
def ident(E): return {x: x for x in nodes(E)}
def ok(E): f = ident(E); assert graceful(f, E) and is_tree(E, list(range(max(max(e) for e in E) + 1))); return f
def placements(n):
    def rec(k, E, c):
        if not k: yield list(E); return
        for i in range(n - k):
            if c[i] != c[i + k]: yield from rec(k - 1, E + [(i, i + k)], [c[i] if z == c[i + k] else z for z in c])
    yield from rec(n - 1, [], list(range(n)))
def deg_(E, x): return sum(x in e for e in E)
def repair():
    n = 9; P = list(placements(n)); random.seed(4); by = {}
    for E in P: by.setdefault(canon(E, 0), []).append(E)
    while True:
        E = random.choice(P); lv = [x for x in range(1, n) if deg_(E, x) == 1 and (0, x) not in E]
        if not lv or not 3 <= deg_(E, 0) <= 4 or max(deg_(E, x) for x in range(n)) > 4: continue
        x = random.choice(lv); old = next(e for e in E if x in e); p = random.choice([y for y in range(1, n) if y != x and y not in old and deg_(E, y) > 1] or [0])
        if p == 0: continue
        new = (min(x, p), max(x, p)); T = [e for e in E if e != old] + [new]; h, F = min((len(set(G) - set(E)), G) for G in by.get(canon(T, 0), [[(0, 0)] * 20]))
        if h == 3 and new[1] - new[0] != old[1] - old[0]: break
    f = ok(E); g = ok(F); d = new[1] - new[0]; clash = next(e for e in E if e[1] - e[0] == d); fg, ax = fig(3, 17, 4.6)
    line(ax[0], f, E, {0: ROOT, x: AMBER}, {old: AMBER}, "1. A graceful labelling", "The amber leaf should hang on node %d instead." % p, names={0: "v"})
    line(ax[1], f, T, {0: ROOT, x: AMBER}, {new: AMBER, clash: AMBER}, "2. The leaf is moved", "Now two edges have length %d and none has length %d." % (d, old[1] - old[0]), names={0: "v"})
    ch = {e: GREEN for e in F if e not in E}; line(ax[2], g, F, {0: ROOT}, ch, "3. Repaired: 3 edges changed", "A graceful labelling of the tree in picture 2.\nThe other %d edges of picture 1 did not move." % (len(F) - 3), names={0: "v"})
    assert canon(T, 0) == canon(F, 0); save(fg, "repair")
def walk():
    # half way to the same tree: from the star, and from a random labelling
    A = ed("0-13 0-12 0-11 0-10 0-9 0-8 0-7 0-6 0-5 1-5 0-3 4-6 2-3"); A = [e if e != (0, 0) else e for e in A]
    random.seed(11); n = 14
    while True:
        c = list(range(n)); B = []
        for k in range(n - 1, 0, -1):
            i = random.choice([i for i in range(n - k) if c[i] != c[i + k]]); B.append((i, i + k)); c = [c[i] if z == c[i + k] else z for z in c]
        if deg_(B, 0) == 3 and max(deg_(B, x) for x in range(n)) <= 4: break
    # near-star with n nodes: found by listing the lengths 1..4 below a block of leaves on v
    fA = {x: x for x in range(n)}; L = sorted(e[1] - e[0] for e in A); assert L == list(range(1, n))
    ok(A); ok(B); fg, ax = fig(2, 16, 5.6)
    line(ax[0], fA, A, {0: ROOT}, {e: AMBER for e in A if e[0] == 0}, "On the way from the star", "Most leaves hang on v. They are alike: exchanging two of them changes nothing,\nso there is little to repair with.", names={0: "v"})
    line(ax[1], ident(B), B, {0: ROOT}, {}, "On the way from a random labelling", "The leaves hang on different nodes, so there are many ways to exchange them.", names={0: "v"}); save(fg, "walk_fixed_size")
def fails():
    X = [("0-6 0-5 1-5 0-3 4-6 2-3", "7 nodes: more edges at v", "No single move gives v another edge."), ("0-10 0-9 0-8 0-7 2-8 5-10 3-7 1-4 4-6 5-6", "11 nodes: nearer to a caterpillar, else longer distances", "The order that lasted longest: no move improves it."),
         (ISO, "9 nodes, at most 3 edges per node", "No move at all keeps every node at 3 edges or fewer."), ("0-10 1-10 2-10 1-8 0-6 2-7 0-4 6-9 3-5 5-6", "11 nodes: as far as it gets from a caterpillar", "Three moves are needed.")]
    fg, ax = fig(2, 16, 10.5, rows=2)
    for a, (s, t, c) in zip([ax[0][0], ax[0][1], ax[1][0], ax[1][1]], X): E = ed(s); line(a, ok(E), E, {0: ROOT}, {}, t, c, names={0: "v"})
    fg.tight_layout(); fg.savefig("figures/jump0_fails.png", dpi=130, bbox_inches="tight", facecolor="white"); print("figures/jump0_fails.png")
def iso():
    for E in placements(9):
        if max(deg_(E, x) for x in range(9)) > 3: continue
        S = set(E); good = True
        for e in E:
            k = e[1] - e[0]; R = [q for q in E if q != e]
            for i in range(9 - k):
                q = (i, i + k); F = R + [q]
                if q != e and is_tree(F, list(range(9))) and max(deg_(F, x) for x in range(9)) <= 3: good = False
            if not good: break
        if good: return " ".join("%d-%d" % e for e in E)
if __name__ == "__main__": ISO = iso(); print(ISO); repair(); walk(); fails()
