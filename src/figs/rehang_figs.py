"""Pictures for src/rehang/WRITEUP.md and the glossary: figures/gloss_re_hang.png, gloss_way_back.png, gloss_stuck_request.png.
Every line is found by listing all lines with a gap (src/rehang/stuck.py) and checked from the definition.
Usage (repo root): python3 src/figs/rehang_figs.py"""
import sys; sys.path[:0] = ["src/figs", "src/rehang"]
from gloss_lib import *
import stuck
def conv(ch, a, b):
    """cells -> (slots, edges); node i < a = place i of the left side, a + j = place j of the right side"""
    N = a + b - 1; f = {i: i for i in range(a)}; f.update({a + j: N - j for j in range(b)})
    E = [(i, a + j) for i, j in ch]; assert graceful(f, E) and is_tree(E, list(range(a + b))); assert all(min(f[u], f[v]) < a <= max(f[u], f[v]) for u, v in E)
    return f, E
def jumps(ch, a, b, S):
    for s in range(len(ch)):
        for i in range(a):
            if 0 <= s - i < b and i != ch[s][0]:
                d = ch[:s] + ((i, s - i),) + ch[s + 1:]
                if d in S: yield s, d
def corners(a, b): return [0, a, a - 1, a + b - 1]
def rigid(ch, a, b, r):
    ad = stuck.nb(ch, a); S = stuck.split_at(ch)
    return not any(v != r and len(ad[v]) == 1 for v in corners(a, b)) and (("A", r) if r < a else ("B", r - a)) not in S
def named(E, pin, r):
    """bracket name of the tree rooted at r with the pin marked"""
    ad = {v: nbrs(E, v) for v in nodes(E)}; return stuck.code(ad, r, -1, {pin: "o"})
def path7():
    """the only line of the 7-path with r at one end on place 2 and u two steps in at the outer end; and one re-hang"""
    for a, b in ((3, 4), (4, 3)):
        Ls = stuck.lines(a, b, 3); S = set(Ls)
        for ch in Ls:
            f, E = conv(ch, a, b)
            if any(deg(E, x) > 2 for x in nodes(E)): continue
            for r in leaves(E):
                if (r if r < a else r - a) != 2: continue
                u = [y for x in nbrs(E, r) for y in nbrs(E, x) if y != r][0]
                if u not in (0, a) : continue
                yield a, b, ch, r, u, S
def re_hang():
    a, b, ch, r, u, S = next(x for x in path7() if x[0] == 4); assert rigid(ch, a, b, r)
    f, E = conv(ch, a, b)
    s, d = next((s, d) for s, d in jumps(ch, a, b, S) if any(v != r and len(stuck.nb(d, a)[v]) == 1 for v in corners(a, b)) and len(stuck.nb(d, a)[r]) <= 2)
    g, F = conv(d, a, b); old, new = (ch[s][0], a + ch[s][1]), (d[s][0], a + d[s][1]); leaf = next(v for v in corners(a, b) if v != r and deg(F, v) == 1)
    nm = {r: "r", u: "u"}; nm.setdefault(leaf, "leaf") if leaf != u else None
    fg, ax = fig(2, 13, 4.4)
    line(ax[0], f, E, {r: ROOT, u: BLUE}, {old: AMBER}, "A rigid line of the path of 7 nodes", "No leaf on a corner place. The amber arc has length %d." % L(f, old), names={r: "r", u: "u"}, gaps=[(a, GREY, "gap")])
    line(ax[1], g, F, {r: ROOT, u: BLUE, leaf: GREEN if leaf != u else BLUE}, {new: GREEN}, "The same length, put down elsewhere", "Another tree with 7 nodes; every node kept its place.\nNow a corner place (%s) holds a leaf, which can be peeled." % ("u" if leaf == u else "green"), names=nm, gaps=[(a, GREY, "gap")])
    save(fg, "re_hang")
def way_back():
    """a tree T2 with the same request in two lines; the same edge can go back in one and not in the other"""
    a, b, ch, r, u, S = next(x for x in path7() if x[0] == 4); f, E = conv(ch, a, b)
    # tree T = path; T2 = T - xy + x'y' for a jump; list all lines of T2 with r and u on their places, follow the nodes by isomorphism
    for s, d in jumps(ch, a, b, S):
        g, F = conv(d, a, b); x, y = ch[s][0], a + ch[s][1]; x2, y2 = d[s][0], a + d[s][1]
        good = bad = None; N = a + b - 1
        for p in itertools.permutations(range(a)):
            for q in itertools.permutations(range(b)):
                h = {i: p[i] for i in range(a)}; h.update({a + j: N - q[j] for j in range(b)})
                if h[r] != g[r] or not graceful(h, F): continue
                if L(h, (x, y)) == L(h, (x2, y2)): good = good or h
                else: bad = bad or h
            if good and bad: break
        if good and bad: break
    fg, ax = fig(2, 13, 4.8); nm = {x: "x", y: "y", x2: "x'", y2: "y'"}
    for w in {x, y} & {x2, y2}: nm[w] = "x = x'" if w == x == x2 else "y = y'"
    for A, h, t, c in ((ax[0], good, "This line of T2 leads back", "x-y and x'-y' are equally far apart (%d and %d):\nthe green arc may move to x-y, and T is back." % (L(good, (x, y)), L(good, (x2, y2)))),
                       (ax[1], bad, "This line of the same T2 does not", "x-y and x'-y' are %d and %d apart:\nthe arc cannot go back." % (L(bad, (x, y)), L(bad, (x2, y2))))):
        line(A, h, F + [(x, y)], {r: ROOT, x: BLUE, y: BLUE, x2: GREEN if x2 not in (x, y) else BLUE, y2: GREEN if y2 not in (x, y) else BLUE}, {(x, y): AMBER, (x2, y2): GREEN}, t, c, dash=[(x, y)], names=nm, gaps=[(a, GREY, "gap")])
    save(fg, "way_back")
def stuck_request():
    """8 nodes, sides 4 and 4: all lines of the request are rigid and jumps (r and u kept in place) never leave them"""
    a = b = 4; Ls = stuck.lines(a, b, 99); S = set(Ls); want = "((((()(o()))())))"; Q = []
    for ch in Ls:
        f, E = conv(ch, a, b)
        for r in (2, a + 2):
            for o in (0, a):
                if o != r and named(E, o, r) == want: Q.append((ch, r, o))
    assert Q and all(rigid(ch, a, b, r) for ch, r, o in Q)
    reach = {(ch, r) for ch, r, o in Q}; st = list(reach)
    while st:
        c, r = st.pop()
        for _, d in jumps(c, a, b, S):          # any number of edges per node allowed here
            if (d, r) not in reach: reach.add((d, r)); st.append((d, r))
    assert all(rigid(c, a, b, r) for c, r in reach)
    assert len(Q) == 2 and len(reach) == 4   # each line counted twice: once read from the left, once from the right
    ch, r, o = next(q for q in Q if q[1] < a); f, E = conv(ch, a, b); near = [d for _, d in jumps(ch, a, b, S)]; assert len(near) == 1
    s, d = next(jumps(ch, a, b, S)); g, F = conv(d, a, b); old, new = (ch[s][0], a + ch[s][1]), (d[s][0], a + d[s][1])
    fg, ax = fig(3, 16, 4.6, ratios=[1, 1.7, 1.7])
    tree(ax[0], E, None, {r: ROOT, o: BLUE}, {}, "8 nodes", "r on place 2,\nu (blue) at the outer end", r=r)
    line(ax[1], f, E, {r: ROOT, o: BLUE}, {old: AMBER}, "Its only line (up to flipping left and right)", "Only the amber arc can move, and to one place only.", names={r: "r", o: "u"}, gaps=[(a, GREY, "gap")])
    line(ax[2], g, F, {r: ROOT, o: BLUE}, {new: GREEN}, "The only line one move away", "Rigid too, and its only move leads back:\nno re-hang ever frees a corner leaf.", names={r: "r", o: "u"}, gaps=[(a, GREY, "gap")])
    save(fg, "stuck_request")
if __name__ == "__main__": run([re_hang, way_back, stuck_request])
