#!/usr/bin/env python3
"""Glossary pictures: the line picture and the older words (README 1 to 24).
Usage, from the top folder: python3 src/figs/glossary_old.py [picture ...]
Each picture is found by search from the definition, and the property it shows is asserted before drawing."""
from gloss_lib import *
import math

RED = "#dc2626"
def I(n): return {i: i for i in range(n)}                       # every node named by its slot
def arcs(p):                                                    # placement (p_1, ..), slots from 0
    return [(a, a + k) for k, a in enumerate(p, 1)]
def placements(n): return itertools.product(*[range(n - k) for k in range(1, n)])
def treeline(p): return is_tree(arcs(p), range(len(p) + 1))
def growth_order(E):                                            # longest first, always one connected piece
    s = sorted(E, key=lambda e: -abs(e[0] - e[1])); used = set(s[0])
    for e in s[1:]:
        if len(used & set(e)) != 1: return None
        used |= set(e)
    return s
def ghost(a, N, used):
    for s in range(N + 1):
        if s not in used: node(a, s, 0, s, "white", ec=GREY, ls="--")
def tape(a, y, N, used, new=(), x0=0, lab=""):
    for s in range(N + 1):
        a.add_patch(FancyBboxPatch((x0 + s - .42, y - .3), .84, .6, boxstyle="round,pad=0,rounding_size=0.08", fc=GREEN if s in new else (B1 if s in used else "white"), ec=GREY, lw=1))
        a.text(x0 + s, y, s, ha="center", va="center", fontsize=10, color="white" if s in new else INK)
    if lab: a.text(x0 - .8, y, lab, ha="right", va="center", fontsize=10, color=INK)

def slot_arc():
    E = parse("(()(()()))"); f = next(lines(E, {0: 0})); F, ax = fig(1, 7.4, 4.4); a = ax[0]; e = max((e for e in E if L(f, e) < len(E)), key=lambda e: L(f, e)); assert graceful(f, E)
    line(a, f, E, {}, {e: BLUE}, "A graceful line", f"blue: the arc (bracket) of length {L(f, e)}, from slot {min(f[e[0]], f[e[1]])} to slot {max(f[e[0]], f[e[1]])}\nslots 0 to {len(E)}: one node on each.  Lengths 1 to {len(E)}: one arc of each"); save(F, "slot_arc")
def rail():
    n = 5; F, ax = fig(1, 6.6, 4.6); a = ax[0]
    for k in range(1, n):
        y = -(n - 1 - k) * .95; a.plot([-.2, n - .8], [y, y], color=GREY, lw=1)
        for p in range(n - k):
            c = BLUE if p == 0 else GREY; o = .11 * p; a.plot([p, p, p + k, p + k], [y + .1 + o, y + .22 + o, y + .22 + o, y + .1 + o], color=c, lw=2.6 if p == 0 else 1.3)
        a.text(-.5, y + .15, f"length {k}", ha="right", va="center", fontsize=10, color=INK); a.text(n - .55, y + .15, f"{n-k} place{'s' * (n - k > 1)}", ha="left", va="center", fontsize=10, color=INK)
    for s in range(n): node(a, s, -3.75, s)
    c = sum(1 for _ in placements(n)); assert c == math.factorial(n - 1)
    a.text(2, -4.3, f"4 × 3 × 2 × 1 = {c} ways to choose one place on every rail", ha="center", va="top", fontsize=10, color=INK)
    a.set_xlim(-1.8, 5.6); a.set_ylim(-4.9, .6); a.axis("off"); a.set_title("One rail for each length; an arc only moves along its own rail", fontsize=11.5, color=INK); save(F, "rail")
def placement():
    bad = (2, 0, 0); good = (1, 0, 0); assert not treeline(bad) and treeline(good); F, ax = fig(2, 8.6, 3.2)
    line(ax[0], I(4), arcs(good), {}, {}, "A tree placement", "one tree, every slot used"); line(ax[1], I(4), arcs(bad), {1: Y1}, {e: RED for e in arcs(bad)}, "A placement that is not a tree", "a closed loop, and node 1 is left out", capcol=RED); save(F, "placement")
def slide():
    n = 5
    for p in placements(n):
        if not treeline(p): continue
        ok = [k for k in range(2, n) if p[k - 1] + k < n - 1 and treeline(p[:k - 1] + (p[k - 1] + 1,) + p[k:])]; no = [k for k in range(2, n) if p[k - 1] + k < n - 1 and not treeline(p[:k - 1] + (p[k - 1] + 1,) + p[k:])]
        if ok and no: break
    k, j = ok[0], no[0]; q = p[:k - 1] + (p[k - 1] + 1,) + p[k:]; r = p[:j - 1] + (p[j - 1] + 1,) + p[j:]; g = lambda p, k: {(p[k - 1], p[k - 1] + k): 1}
    F, ax = fig(3, 13, 3.6); line(ax[0], I(n), arcs(p), {}, {(p[k - 1], p[k - 1] + k): GREEN, (p[j - 1], p[j - 1] + j): RED}, "Before")
    line(ax[1], I(n), arcs(q), {}, {(q[k - 1], q[k - 1] + k): GREEN}, "Legal right slide", f"the arc of length {k} went one step to the right:\nstill a tree"); line(ax[2], I(n), arcs(r), {}, {(r[j - 1], r[j - 1] + j): RED}, "Not legal", f"the arc of length {j} went one step to the right:\nno longer a tree", capcol=RED); save(F, "slide")
def right_slides():
    # from the star to a caterpillar by legal right slides, every line on the way a tree
    n = 5; star = (0,) * (n - 1); par = {star: None}; q = [star]
    for p in q:
        for k in range(1, n):
            r = p[:k - 1] + (p[k - 1] + 1,) + p[k:]
            if p[k - 1] + k < n - 1 and treeline(r) and r not in par: par[r] = p; q.append(r)
    path = next(p for p in q if max(deg(arcs(p), x) for x in range(n)) == 2); way = []
    while path: way.append(path); path = par[path]
    way = way[::-1]; assert len(way) - 1 == sum(way[-1]); show_ = way if len(way) <= 5 else way[:2] + way[-2:]
    F, ax = fig(len(show_), 3.6 * len(show_), 3.3)
    for i, (a, p) in enumerate(zip(ax, show_)):
        ch = [k for k in range(1, n) if i and p[k - 1] != show_[i - 1][k - 1]]
        line(a, I(n), arcs(p), {}, {(p[k - 1], p[k - 1] + k): GREEN for k in ch}, "The star" if not i else f"length {', '.join(map(str, ch))} slides right", "now a path" if i == len(show_) - 1 else "")
    save(F, "right_slides")
def _build(E, root=None):
    for f in lines(E, {} if root is None else {root: 0}):
        A = [tuple(sorted((f[a], f[b]))) for a, b in E]; o = growth_order(A)
        if o: yield f, o
def growth():
    E = spider(2, 2, 2); f, o = next(_build(E, 0)); N = 6; F, ax = fig(4, 17, 3.6)
    for a, k in zip(ax, (1, 3, 5, 6)):
        e2 = o[:k]; used = {x for e in e2 for x in e}; assert is_tree(e2, sorted(used)); line(a, {s: s for s in used} | {N: N, 0: 0}, e2, {0: ROOT}, {o[k - 1]: GREEN}, f"arc{'s' * (k > 1)} {N}" + (f" to {N-k+1}" if k > 1 else ""), top=N, h=N * .45 + .75); ghost(a, N, used)
    save(F, "growth", "Longest arc first: at every moment one connected tree")
def anchor():
    E = spider(6); E = [(i, i + 1) for i in range(6)]; A = [x for x in range(7) if next(_build(E, x), None)]; assert A == [0, 1, 5, 6]
    f, o = next(_build(E, 1)); F, ax = fig(2, 11, 4.0, [1, 1.3]); tree(ax[0], E, None, {x: GREEN if x in A else "white" for x in range(7)}, None, "Path of 7 nodes", "green: anchors\nwhite: never at the start of a growth placement", pos={i: (i * .8, 0) for i in range(7)}, pad=.9)
    line(ax[1], f, E, {1: GREEN}, {}, "The second node at the start", "longest arc first, this is one tree at every moment"); save(F, "anchor")
def runs():
    E = spider(2, 2, 2, 2); N = 8
    def rn(u): return sum(1 for s in range(N + 1) if s not in u and (s == 0 or s - 1 in u))
    best = min(((max(rn({x for e in o[:k] for x in e}) for k in range(1, N + 1)), i, f, o) for i, (f, o) in enumerate(_build(E))), key=lambda t: t[:2]); m, _, f, o = best; assert m == 2
    F, ax = fig(1, 8, 5.2); a = ax[0]; u = set()
    for k, e in enumerate(o):
        new = set(e) - u; u |= set(e); r = rn(u); tape(a, -k * .8, N, u, new, lab=f"arc {N-k}: {min(e)}–{max(e)}"); a.text(N + .8, -k * .8, f"{r} run{'s' * (r != 1)}", va="center", fontsize=10, color=INK)
    a.set_xlim(-3.2, N + 2.2); a.set_ylim(-N * .8 - .6, .7); a.axis("off"); a.set_title("The tape: which slots are used after each arc", fontsize=11.5, color=INK)
    a.text(N / 2, -N * .8 + .05, "blue: used.  green: just filled.  white: unused.  A run is a stretch of white", ha="center", va="top", fontsize=10, color=INK); save(F, "runs")
def slide_island():
    n = 7; T = {p for p in placements(n) if treeline(p)}; left = set(T); C = []
    while left:
        st = [left.pop()]; c = set(st)
        while st:
            p = st.pop()
            for k in range(1, n):
                for d in (-1, 1):
                    q = p[:k - 1] + (p[k - 1] + d,) + p[k:]
                    if q in left: left.discard(q); c.add(q); st.append(q)
        C.append(c)
    assert len(C) == 5 and len(T) == 164 and max(map(len, C)) == 148; c = min(C, key=len); assert len(c) == 2; p, q = sorted(c); k = next(k for k in range(1, n) if p[k - 1] != q[k - 1])
    F, ax = fig(2, 11, 4.0)
    for a, r, t in ((ax[0], p, "This line ..."), (ax[1], q, "... and this one")): line(a, I(n), arcs(r), {}, {(r[k - 1], r[k - 1] + k): GREEN}, t, "" if r == q else f"only the arc of length {k} can slide, to the other line and back")
    save(F, "slide_island", "An island of two lines (7 nodes; 5 islands in all, the star's has 148 of the 164 lines)")
def gap_split():
    # open a gap, new node x, joined to y, takes one of y's arcs
    E = parse("(()(())(()))"); n = len(E) + 1
    for f, o in _build(E):
        for g in range(1, n):
            for y in f:
                for z in nbrs(E, y):
                    h = {a: s + (s >= g) for a, s in f.items()}; h["x"] = g; E2 = [e for e in E if set(e) != {y, z}] + [("x", z), (y, "x")]
                    if deg(E, y) >= 2 and deg(E, z) > 1 and graceful(h, E2) and growth_order([tuple(sorted((h[a], h[b]))) for a, b in E2]): break
                else: continue
                break
            else: continue
            break
        else: continue
        break
    else: raise AssertionError
    F, ax = fig(2, 11, 4.2); line(ax[0], f, E, {y: BLUE, z: Y1}, {(y, z): AMBER}, "Before", "orange: the arc of the blue node that will change hands", gaps=[(g, GREEN, "gap")], top=n)
    line(ax[1], h, E2, {y: BLUE, z: Y1, "x": GREEN}, {("x", z): AMBER, (y, "x"): GREEN}, "After: new node in the gap", "the new green node hangs on blue\nand has taken over blue's arc to yellow"); save(F, "gap_split")
def _deal(legs, zig):
    m = sum(legs)
    def go(k, tips, left, used, H):
        if k == 0: yield H; return
        for i in range(len(legs)):
            if not left[i]: continue
            for d in (1, -1):
                t = tips[i] + d * k
                if not 0 < t <= m or t in used: continue
                if zig and H and any(j == i for j, *_ in H) and d == [dd for j, _, dd, _ in H if j == i][-1]: continue
                yield from go(k - 1, tips[:i] + (t,) + tips[i + 1:], left[:i] + (left[i] - 1,) + left[i + 1:], used | {t}, H + [(i, k, d, t)])
    yield from go(m, (0,) * len(legs), tuple(legs), {0}, [])
def deal():
    F, ax = fig(2, 12.5, 4.0); lg = (3, 2, 1)
    zz = lambda H: all(a != b for i in range(3) for a, b in zip([d for j, _, d, _ in H if j == i], [d for j, _, d, _ in H if j == i][1:]))
    Z = next(_deal(lg, True)); D = next((H for H in _deal(lg, False) if not zz(H)), None)
    if D is None: lg = (4, 2, 1); Z = next(_deal(lg, True)); D = next(H for H in _deal(lg, False) if not zz(H))
    assert zz(Z)
    for a, H, t in ((ax[0], Z, "A zigzag deal: every leg goes up, down, up, ..."), (ax[1], D, "A deal that is not a zigzag")):
        cs = [BLUE, GREEN, AMBER]; tip = [0, 0, 0]; f = {0: 0}; E = []; ec = {}
        for i, k, d, s in H: f[s] = s; E.append((tip[i], s)); ec[(tip[i], s)] = cs[i]; tip[i] = s
        assert graceful(f, E) and growth_order([tuple(sorted(e)) for e in E]) and same_tree(E, spider(*lg))
        txt = "\n".join(f"{nm} leg:  0 " + " ".join(f"{'+' if d > 0 else '−'} {k}" for i, k, d, _ in H if i == j) + "   visits " + ", ".join(str(s) for i, _, _, s in H if i == j) for j, nm in enumerate(["blue", "green", "orange"]))
        line(a, f, E, {0: ROOT}, ec, t, txt)
    save(F, "deal")
def fattening():
    S = [(0, 1)]; TT = [(0, 2), (2, 1)]; m, n, k = 1, 2, 3; d = lambda x: -x - m if x <= 0 else m + 1 - x; par = {2: (0, 0), 1: (2, 1)}; E = list(S); col = {}
    for l, (p, j) in par.items():
        for i in range(-m, m + 1):
            o = i
            for _ in range(j): o = d(o)
            me = k * l + o; q = 0
            if p:
                q = k * p + i if j == 1 else None
            E.append((q, me)); col[(q, me)] = [BLUE, GREEN, AMBER][i + 1]
    f = I(m + k * n + 1); assert graceful(f, E) and growth_order([tuple(sorted(e)) for e in E]) and same_tree(E, spider(1, 2, 2, 2))
    F, ax = fig(3, 15, 4.2, [.5, .7, 1.7]); line(ax[0], I(2), S, {0: ROOT}, {}, "S"); line(ax[1], I(3), TT, {0: ROOT}, {}, "T"); line(ax[2], f, E, {0: ROOT}, col, "S and three copies of T on one root", "blue, green, orange: the three copies"); save(F, "fattening")
def seam():
    for name in ["(((()))((()())))", "(((()()))((()())))", "(((()))((()))((()())))", "(((()))((()()()))) "]:
        E = parse(name.strip()); mids = nbrs(E, 0); hub = {next(y for y in nbrs(E, x) if y): x for x in mids}; m = len(E)
        for f, o in _build(E, 0):
            for p in range(max(f[h] for h in hub), m):
                top = [L(f, e) for e in E if max(f[e[0]], f[e[1]]) > p]; tau = min(top) - 1
                if len(top) != m - tau: continue
                assert p - tau == len(mids) - sum(f[x] <= p for x in mids)
                for h in hub:
                    if f[h] == p - tau and f[hub[h]] > p: break
                else: continue
                break
            else: continue
            break
        else: continue
        break
    else: raise AssertionError
    g = {x: s + (s > p) for x, s in f.items()}; g["n"] = p + 1; E2 = E + [(h, "n")]; assert graceful(g, E2) and growth_order([tuple(sorted((g[a], g[b]))) for a, b in E2])
    nc = {0: ROOT, **{x: BLUE for x in hub}}; F, ax = fig(2, 14, 4.6)
    line(ax[0], f, E, nc, {e: AMBER for e in E if L(f, e) > tau}, "A seam", f"orange: the arcs that end to the right of the seam;\nthey are exactly the arcs longer than {tau}", gaps=[(p + 1, GREEN, "seam")], top=m + 1)
    line(ax[1], g, E2, {**nc, "n": GREEN}, {(h, "n"): GREEN, **{e: AMBER for e in E if L(f, e) > tau}}, "One new leaf put in at the seam", "the orange arcs grow by one, the others stay"); save(F, "seam")
def debt():
    o = [(6, 0), (1, 6), (1, 5), (5, 2), (1, 3), (3, 4)]; assert growth_order([tuple(sorted(e)) for e in o]) and same_tree(o, spider(2, 2, 2))
    u = {x for e in o[:5] for x in e}; miss = [s for s in range(7) if s not in u]; assert miss == [4] and not 1 < 4 < 3; bet = [s for s in u if 1 < s < 3]; assert len(bet) == 1
    F, ax = fig(1, 7.6, 4.4); a = ax[0]; line(a, {s: s for s in u}, o[:5], {2: Y1}, {(1, 3): AMBER}, "A build, just after the arc of length 2", "slot 4 is still empty and not under the orange arc: its debt is 1\n(one used node, yellow, lies between its feet)"); ghost(a, 6, u); save(F, "debt")
def one_band():
    E = parse("(()(())(()))"); V = nodes(E); n = len(V)
    for q in itertools.permutations(range(n)):
        f = dict(zip(V, q)); s = [L(f, e) for e in E]; miss = set(range(1, n)) - set(s)
        if f[0] == 0 and len(miss) == 1 and set(s) <= set(range(1, n)) and max(s) == n - 1:
            M = miss.pop(); D = next(d for d in s if s.count(d) == 2)
            if M == D + 1 and D >= 2: break
    else: raise AssertionError
    dd = [e for e in E if L(f, e) == D]; assert len(dd) == 2 and sorted(s) == sorted([d for d in range(1, n) if d != M] + [D])
    F, ax = fig(1, 6.8, 4.0); line(ax[0], f, E, {}, {e: AMBER for e in dd}, "A one-band line", f"length {D} comes twice (orange), length {M} is missing"); save(F, "one_band")
def skolem():
    J = 4; g = {}
    def go(k, used, H):
        if k == 0: yield dict(H); return
        for a in range(1, 2 * J - k + 1):
            if a not in used and a + k not in used: yield from go(k - 1, used | {a, a + k}, H + [(k, a)])
    S = next(H for H in go(J, set(), [])); assert sorted(x for k, a in S.items() for x in (a, a + k)) == list(range(1, 2 * J + 1))
    F, ax = fig(1, 7, 3.4); a = ax[0]; cs = [BLUE, GREEN, AMBER, INK]
    for k, s in S.items(): arc(a, s, s + k, cs[k - 1], 2.3)
    for s in range(1, 2 * J + 1):
        a.add_patch(FancyBboxPatch((s - .42, -.72), .84, .6, boxstyle="round,pad=0,rounding_size=0.08", fc="white", ec=GREY)); a.text(s, -.42, s, ha="center", va="center", fontsize=10.5, color=INK)
    a.text(4.5, -1, "cells 1 to 8, each used once; one arc of each length 1, 2, 3, 4", ha="center", va="top", fontsize=10, color=INK); a.set_xlim(.3, 8.7); a.set_ylim(-1.5, 2.4); a.set_aspect("equal"); a.axis("off"); a.set_title("A Skolem sequence of order 4", fontsize=11.5, color=INK); save(F, "skolem")
def spare_label():
    E = [(i, i + 1) for i in range(6)]; r = 3; P = parent_map(E, r); order = list(P); N = 7
    assert next(_build(E, r), None) is None
    def go(i, f):
        if i == len(order): yield dict(f); return
        x = order[i]
        for s in range(N + 1):
            if s in f.values(): continue
            d = abs(s - f[P[x]]); ds = [abs(f[y] - f[P[y]]) for y in f if y != r]
            if d in ds or (P[x] != r and d > abs(f[P[x]] - f[P[P[x]]])): continue
            f[x] = s; yield from go(i + 1, f); del f[x]
    f = next(go(1, {r: 0})); free = [s for s in range(N + 1) if s not in f.values()]; assert len(free) == 1 and len({L(f, e) for e in E}) == 6
    F, ax = fig(1, 8, 4.8); line(ax[0], f, E, {r: ROOT}, {}, "Path of 7 nodes from its middle node, with one spare label", "all lengths differ and get shorter along every way out from the root;\nwithout the empty slot the middle node cannot do this", top=N); ghost(ax[0], N, set(f.values())); save(F, "spare_label")
def shift_closed():
    # sequence 3,2,2,2,1: a graph on 0..4 with these degrees, closed under (i,j) -> (i-1,j-1)
    M, ds = 5, (3, 2, 2, 2, 1); al = list(itertools.combinations(range(M), 2))
    for E in itertools.combinations(al, sum(ds) // 2):
        if all(sum(x in e for e in E) == ds[x] for x in range(M)) and all(i == 0 or (i - 1, j - 1) in E for i, j in E): break
    else: raise AssertionError
    F, ax = fig(1, 6.4, 3.8); line(ax[0], I(M), list(E), {}, {}, "A shift-closed graph (not a tree)", "every arc can be pushed one slot to the left and lands\non another arc, until it starts at 0.  Neighbours: 3, 2, 2, 2, 1"); save(F, "shift_closed")
if __name__ == "__main__": run([slot_arc, rail, placement, slide, right_slides, growth, anchor, runs, slide_island, gap_split, deal, fattening, seam, debt, one_band, skolem, spare_label, shift_closed])
