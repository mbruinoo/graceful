"""Pictures for src/pair/WRITEUP.md and the glossary: figures/gloss_sealed_corner.png, gloss_rigid_line.png,
gloss_end_pin.png.  Every line drawn is found here by trying all lines with a gap and checked from the definition.
Usage (repo root): python3 src/figs/pair_figs.py"""
import sys; sys.path.insert(0, "src/figs")
from gloss_lib import *
from itertools import permutations
def sides(E, r=0):
    P = parent_map(E, r)
    def d(x):
        k = 0
        while x != r: x = P[x]; k += 1
        return k
    return {x: d(x) % 2 for x in P}
def gap_lines(E, fix=None):
    """lines with a gap: the root's side on the left (slot = place), the other side on the right (slot = N - place)"""
    c = sides(E); A = [x for x in c if not c[x]]; B = [x for x in c if c[x]]; N = len(c) - 1
    for p in permutations(A):
        for q in permutations(B):
            f = {x: i for i, x in enumerate(p)}; f.update({x: N - j for j, x in enumerate(q)})
            if fix and any(f[x] != s for x, s in fix.items()): continue
            if graceful(f, E): yield f
def place(f, E, x):
    c = sides(E); N = len(c) - 1; return f[x] if c[x] == 0 else N - f[x]
def clean_split(f, E):
    """True when the line splits into an outer piece (the longest arcs) and an inner piece joined by one arc"""
    N = len(nodes(E)) - 1; S = sorted(E, key=lambda e: -L(f, e))
    for m in range(1, N - 1):
        out = {x for e in S[:m] for x in e}
        if len(out) != m + 1: continue
        lo = {f[x] for x in out}
        k = sum(1 for s in lo if s < N / 2 + 0.01 and all(t in lo for t in range(0, s + 1)))
        a = max([s for s in lo if all(t in lo for t in range(0, s + 1))], default=-1)
        b = min([s for s in lo if all(t in lo for t in range(s, N + 1))], default=N + 1)
        if all(f[x] <= a or f[x] >= b for x in out) and not any(a < f[x] < b for x in out) and \
           all(not (f[x] <= a or f[x] >= b) for e in S[m + 1:] for x in e): return True
    return False

def balance_ok(E, fix):
    """the balance rule (README 41) can hold with the nodes of fix on those slots"""
    c = sides(E); N = len(c) - 1
    def side_sums(k):
        X = [x for x in c if c[x] == k]; m = len(X); out = set()
        for p in permutations(range(m)):
            pl = dict(zip(X, p))
            if any(x in fix and place({x: (pl[x] if k == 0 else N - pl[x])}, E, x) != place(fix, E, x) for x in X if x in fix): continue
            out.add(sum((deg(E, x) - 1) * (2 * pl[x] - (m - 1)) for x in X))
        return out
    A, B = side_sums(0), side_sums(1); return any(-s in B for s in A)

def sealed_corner():
    # r with neighbour u; on u hangs a bare path (the piece of u has 4 nodes); r's other branch makes r's side large
    E = parse("((((())))((())(())))"); r = 0; c = sides(E); N = len(c) - 1
    assert max(deg(E, x) for x in nodes(E)) <= 3
    u = next(x for x in nbrs(E, r) if len(below(E, x)) == 4)
    fA = sum(1 for x in c if c[x] == 0); fix = {u: N, r: fA - 1}
    assert balance_ok(E, fix), "balance forbids it"
    assert not any(True for _ in gap_lines(E, fix)), "a line exists"
    order = [u]
    while len(order) < 4: order.append(next(y for y in nbrs(E, order[-1]) if y != r and y not in order))
    _, x1, x2, x3 = order
    f = {u: N, x1: 0, x2: N - 1, x3: 1, r: fA - 1}
    Es = [(u, x1), (x1, x2), (x2, x3), (r, u)]
    fg, ax = fig(2, 12.5, 4.6, ratios=[1, 2.3])
    tree(ax[0], E, None, {r: ROOT, u: BLUE, x1: GREEN, x2: GREEN, x3: GREEN}, {e: GREEN for e in E if set(e) <= set(order)}, "u and the bare path hanging on it", "r on the place next to the gap,\nu at the outer end of its side", r=r)
    line(ax[1], f, Es, {r: ROOT, u: BLUE, x1: GREEN, x2: GREEN, x3: GREEN}, {(u, x1): GREEN, (x1, x2): GREEN, (x2, x3): GREEN, (r, u): GREY}, "The longest arcs are forced into a staircase",
         "Lengths %d, %d, %d must use the path (u's other arc, to r, has length %d).\nThen length %d needs a node at slot 0, 1, %d or %d with an arc left: there is none.\nThe corner is sealed: no line, though the balance rule allows it." % (N, N - 1, N - 2, N - fA + 1, N - 3, N - 1, N), dash=[(r, u)], names={r: "r", u: "u"}, gaps=[(fA, GREY, "gap")], top=N)
    save(fg, "sealed_corner")

def rigid_line():
    E = parse("((((((()))))))")          # path 0-1-...-6, root 0 at one end
    r, u = 0, 2; N = 6; c = sides(E); fA = sum(1 for x in c if c[x] == 0)
    L_ = [f for f in gap_lines(E, {r: 2, u: 0})]
    assert len(L_) == 1; f = L_[0]
    corners = [x for x in nodes(E) if place(f, E, x) in (0,) or (c[x] == 0 and f[x] == fA - 1) or (c[x] == 1 and f[x] == fA)]
    assert len(corners) == 4 and not any(deg(E, x) == 1 for x in corners)
    assert not clean_split(f, E)
    fg, ax = fig(2, 12, 4.2, ratios=[1, 2.2])
    tree(ax[0], E, None, {r: ROOT, u: BLUE}, {}, "path of 7 nodes", "r at one end, u two steps in", r=r)
    line(ax[1], f, E, {r: ROOT, u: BLUE, **{x: AMBER for x in corners if x != u}}, {}, "Its only line with r on place 2 and u at the outer end",
         "The four corner places (amber, and u) hold no leaf, and the line does not split\ninto an outer and an inner piece: no move takes it to a smaller line.", names={r: "r", u: "u"}, gaps=[(fA, GREY, "gap")])
    save(fg, "rigid_line")

def end_pin():
    # a line with a corner leaf at the outer end; removing it pins its neighbour w at the matching corner
    for nm in ("((()())(())())", "((())(()()))", "(((())())(()))", "((()())(()()))"):
        E = parse(nm); N = len(nodes(E)) - 1; c = sides(E); fA = sum(1 for x in c if c[x] == 0)
        hit = None
        for f in gap_lines(E):
            inv = {s: x for x, s in f.items()}
            for y, w in ((inv[N], inv[0]), (inv[0], inv[N])):
                if deg(E, y) == 1 and 0 not in (y, w) and nbrs(E, y) == [w]: hit = (f, y, w); break
            if hit: break
        if hit: break
    f, y, w = hit
    f2, E2 = remove(f, E, [y]); assert graceful(f2, E2)
    fA2 = fA - (c[y] == 0)
    fg, ax = fig(2, 13, 3.9)
    line(ax[0], f, E, {0: ROOT, y: GREEN, w: BLUE}, {e: GREEN for e in E if y in e}, "A corner leaf at the outer end", "Its neighbour w stands on the other outer corner.", names={0: "r", y: "leaf", w: "w"}, gaps=[(fA, GREY, "gap")])
    line(ax[1], f2, E2, {0: ROOT, w: BLUE}, {}, "Take it away: w is now held at the outer end", "The request for the smaller tree: r on its place, w at the outer end (an end pin).\nThe leaf's own corner is free again, so each end carries at most one pin.", names={0: "r", w: "w"}, gaps=[(fA2, GREY, "gap")])
    save(fg, "end_pin")
run([sealed_corner, rigid_line, end_pin])
