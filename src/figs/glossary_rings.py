#!/usr/bin/env python3
"""Glossary pictures: README 32 to 36 (towers, steps, cores, rings, spines, arms). Found by search, asserted.
Usage, from the top folder: python3 src/figs/glossary_rings.py [picture ...]"""
from gloss_lib import *
from glossary_lemmas import _grow, RED

def zigzag_():
    n = 7; z = zigzag(n); f = dict(enumerate(z)); E = [(i, i + 1) for i in range(n - 1)]; assert graceful(f, E) and len(list(lines(E, {0: 0}))) == 1
    F, ax = fig(2, 12, 4.2, [1.1, 1]); line(ax[0], f, E, {0: ROOT}, {}, "The zigzag: far end, near end, far end, ...")
    pos = {i: (i, 0) for i in range(n)}; tree(ax[1], E, f, {0: ROOT}, title="The same path", cap="root at one end of a path: the zigzag\nis the only graceful line there is", pos=pos)
    save(F, "zigzag")

def zigzag_trap():
    E = spider(4, 1); tip = 4; Z = None; O = None; T = 0
    for f in lines(E, {0: 0}):
        k = len(_grow(f, E, tip, 6)) - 1; t = throat(f, E); special = t and f[tip] in (t - 1, t); assert (k == 6) == bool(special) and (k == 6 or k <= 2); T += 1
        if special: Z = f
        else: O = O or (f, k)
    assert Z and O; f, k = O; F, ax = fig(2, 11, 4.0); leg = {(i, i + 1) for i in range(1, 4)} | {(0, 1)}
    line(ax[0], Z, E, {0: ROOT, tip: GREEN}, {e: BLUE for e in leg}, "On the zigzag", "the blue leg can go on growing for ever\nat its tip (green)", GREEN)
    line(ax[1], f, E, {0: ROOT, tip: GREEN}, {e: BLUE for e in leg}, "Off the zigzag: the trap", ("the leg takes no further node at its tip" if k == 0 else f"the leg takes only {k} more node{'s' if k > 1 else ''} at its tip") + ",\nwhatever gap is tried", RED)
    save(F, "zigzag_trap")

def tower():
    E = parse("(()(())(()))")
    def down(f, E):
        if all(0 in e for e in E): return [(f, E)]
        for y in leaves(E):
            if nbrs(E, y)[0] != 0 and alone(f, E, y):
                r = down(*remove(f, E, [y]))
                if r: return r + [(f, E)]
        for y, z in itertools.combinations([l for l in leaves(E) if nbrs(E, l)[0] != 0], 2):
            if true_pair(f, E, y, z):
                r = down(*remove(f, E, [y, z]))
                if r: return r + [(f, E)]
    c = max((c for c in (down(f, E) for f in lines(E, {0: 0})) if c), key=len); k = len(c); F, ax = fig(k, 3.2 * k + 2, 3.9, [len(g) + .5 for g, _ in c])
    for i, (a, (g, E2)) in enumerate(zip(ax, c)):
        new = set(g) - set(c[i - 1][0]) if i else set(); assert graceful(g, E2) and g[0] == 0
        line(a, g, E2, {0: ROOT, **{x: GREEN for x in new}}, {e: GREEN for e in E2 if new & set(e)}, "Start: a star" if i == 0 else f"{len(g)} nodes", h=3.2)
    F.text(.5, .02, "each floor adds one leaf (or a true pair), nothing else moves, the root stays on slot 0", ha="center", fontsize=11, color=INK); save(F, "tower")

def two_bracket_step():
    # the recipe of README 33: mu = smallest slot not joined to v, a = node whose arc towards v has length mu, x = node whose arc has length a
    E = None
    for name in ["(()(())(()))", "(()(()())(()))", "((())(()))", "(()((())))"]:
        E = parse(name)
        for f in lines(E, {0: 0}):
            P = parent_map(E, 0); at = {s: x for x, s in f.items()}; own = {L(f, (x, P[x])): x for x in f if x}; mu = next(s for s in range(1, len(f)) if P[at[s]] != 0)
            A = own[mu]; X = own[f[A]]; br = below(E, X); E2 = [e for e in E if e not in ((P[X], X), (X, P[X]))] + [(0, A)]
            if A not in br:
                m = min(f[y] for y in br); E2 = [e for e in E2 if e not in ((P[A], A), (A, P[A]))] + [(at[m - mu], at[m])]
            assert graceful(f, E2) and is_tree(E2) and deg(E2, 0) > deg(E, 0)
            if A not in br and mu > 1: hit = (f, E, E2, P, A, X, mu); break
        else: continue
        break
    f, E, E2, P, A, X, mu = hit; ch = [e for e in E if tuple(sorted(e)) not in {tuple(sorted(q)) for q in E2}]; nw = [e for e in E2 if tuple(sorted(e)) not in {tuple(sorted(q)) for q in E}]; assert len(ch) == 2
    F, ax = fig(2, 11, 4.2); c1 = {e: (GREEN if L(f, e) == L(f, ch[0]) else AMBER) for e in ch + nw}
    line(ax[0], f, E, {0: ROOT}, c1, f"Before: the root has {deg(E, 0)} neighbours", f"the arcs of length {L(f, ch[0])} and {L(f, ch[1])} will move")
    line(ax[1], f, E2, {0: ROOT}, c1, f"After: the root has {deg(E2, 0)} neighbours", "still a tree, still graceful, one step nearer to the star"); save(F, "two_bracket_step")

def _placements(n):
    """all tree placements on slots 0..n-1: one arc of each length, forming a tree"""
    for c in itertools.product(*[range(n - k) for k in range(1, n)]):
        E = [(p, p + k) for k, p in enumerate(c, 1)]
        if is_tree(E, list(range(n))): yield c, E
def kotzig_graph():
    P = list(_placements(4)); assert len(P) == 4; adj = [(i, j) for i, j in itertools.combinations(range(4), 2) if sum(a != b for a, b in zip(P[i][0], P[j][0])) == 1]
    seen = {0}
    for _ in P: seen |= {y for e in adj for y in e if set(e) & seen}
    assert len(seen) == 4
    F, a = plt.subplots(figsize=(9.6, 6)); C = [(0, 3.6), (6, 3.6), (6, 0), (0, 0)]
    # order the four round the square so that joined ones are neighbours when possible
    o = next((o for o in itertools.permutations(range(4)) if all(abs(o.index(i) - o.index(j)) in (1, 3) for i, j in adj)), range(4)); at = {o[i]: C[i] for i in range(4)}
    for i, j in adj:
        k = next(k for k in range(3) if P[i][0][k] != P[j][0][k]) + 1; (x1, y1), (x2, y2) = at[i], at[j]
        a.plot([x1 + 1.5, x2 + 1.5], [y1 + .5, y2 + .5], color=B1, lw=9, zorder=0); a.text((x1 + x2) / 2 + 1.5, (y1 + y2) / 2 + .5, f"arc {k} jumps", ha="center", va="center", fontsize=10.5, color=BLUE, zorder=6, bbox=dict(fc="white", ec=BLUE, boxstyle="round,pad=0.3"))
    for i, (c, E) in enumerate(P):
        x, y = at[i]; a.add_patch(FancyBboxPatch((x - .5, y - .5), 4, 2.5, boxstyle="round,pad=0.05,rounding_size=0.2", fc="white", ec=GREY, zorder=1)); a.plot([x - .3, x + 3.3], [y, y], color=GREY, lw=1, zorder=1)
        for u, w in E: arc(a, x + u, x + w, y0=y)
        for s in range(4): node(a, x + s, y, s, s=300, fs=10)
    a.set_xlim(-1, 10); a.set_ylim(-1, 6.2); a.set_aspect("equal"); a.axis("off"); a.set_title("All 4 graceful lines of trees on slots 0 to 3; two are joined when one arc can jump from one to the other", fontsize=11.5, color=INK); save(F, "kotzig_graph")

def jump():
    for c, E in _placements(6):
        for k in range(3):
            for p in range(5 - k):
                d = c[:k] + (p,) + c[k + 1:]; E2 = [(q, q + i) for i, q in enumerate(d, 1)]
                if abs(p - c[k]) >= 2 and k == 1 and is_tree(E2, list(range(6))) and not same_tree(E, E2) and deg(E, 0) == 3: hit = (E, E2, k); break
            else: continue
            break
        else: continue
        break
    E, E2, k = hit; f = {s: s for s in range(6)}; assert graceful(f, E) and graceful(f, E2); F, ax = fig(2, 10.5, 3.9)
    line(ax[0], f, E, {}, {E[k]: BLUE}, "Before"); line(ax[1], f, E2, {}, {E2[k]: BLUE}, f"The arc of length {k+1} has jumped", "same length, new place: still graceful, still a tree\n(another tree)"); save(F, "jump")

def j_step():
    E = parse("(()(()())(()))"); S = list(lines(E, {0: 0})); arcs = lambda f: {tuple(sorted((f[a], f[b]))) for a, b in E}
    f, g = next((f, g) for f in S for g in S if len(arcs(f) - arcs(g)) == 2 and f[1] == g[1]); D = arcs(f) - arcs(g); D2 = arcs(g) - arcs(f); F, ax = fig(3, 14, 4.2, [.7, 1.2, 1.2])
    tree(ax[0], E, None, {0: ROOT}, title="The tree (it does not change)"); ec = lambda f, D: {e: AMBER for e in E if tuple(sorted((f[e[0]], f[e[1]]))) in D}
    line(ax[1], f, E, {0: ROOT}, ec(f, D), "One graceful line of it"); line(ax[2], g, E, {0: ROOT}, ec(g, D2), "Another, one 2-step away", "same tree, root still on slot 0,\n2 arcs (orange) have changed place"); save(F, "j_step")

# ---- cores and rings: rows of README 34 / src/escape, legs 5,2 -> 8,2.  digits: nodes of the growing leg, v root, y and x the other leg (v - y - x)
ROWS = ["vx|25413|y", "vx|254613|y", "vx|264513|y", "vx|425613|y", "vx|4275613|y", "vx|4265713|y", "vx|42865713|y", "vx|46278315|y", "vx|26478513|y"]
def _row(r):
    s = r.replace("|", ""); f = {c: i for i, c in enumerate(s)}; k = max(int(c) for c in s if c.isdigit())
    E = [("v", "y"), ("y", "x"), ("v", "1")] + [(str(i), str(i + 1)) for i in range(1, k)]; return f, E, k
def _core(f, E, S):
    """S: the last m nodes of the leg; checks the definition of a core, returns its depth"""
    m = len(S); sl = sorted(f[x] for x in S); assert sl == list(range(sl[0], sl[0] + m))
    j = [e for e in E if len(set(e) & S) == 1]; assert len(j) == 1 and L(f, j[0]) == m
    for e in E:
        if not set(e) & S: assert min(f[e[0]], f[e[1]]) < sl[0] and max(f[e[0]], f[e[1]]) > sl[-1]
    w = [x for x in j[0] if x not in S][0]; return (sl[0] - f[w] - 1 if f[w] < sl[0] else f[w] - sl[-1] - 1), w, sl
def core():
    f, E, k = _row(ROWS[0]); assert graceful(f, E); S = set("12345"); t, w, sl = _core(f, E, S); assert t == 1 and w == "v"
    F, ax = fig(1, 8.6, 5.2); a = ax[0]; a.add_patch(FancyBboxPatch((sl[0] - .42, -.38), 4.84, .76, boxstyle="round,pad=0.05,rounding_size=0.2", fc=G1, ec="none", zorder=.5))
    line(a, f, E, {"v": ROOT, **{x: "white" for x in S}, "3": Y1}, {e: GREEN for e in E if set(e) <= S} | {("v", "1"): BLUE}, "A core (green): the last 5 nodes of a leg, on 5 neighbouring slots",
         "blue: the arc of length 5 that joins the core to the rest\nevery other arc from outside passes over the whole core\nyellow: 1 slot lies between the edge of the core and\nits first node (the one the blue arc ends on): depth 1"); save(F, "core")
def ring():
    # README 34, ring at depth t = 1 round an inner core H of 3 nodes: M = m + 2t = 5, ring 1, 5, 0, then H mirrored on 2..4
    h = next(f for f in lines([(0, 1), (1, 2)]) if f[0] == 1); m, t = 3, 1; M = m + 2 * t; seq = [1, 5, 0] + [M - t - h[i] for i in range(3)]
    n = 8; f = {"v": 0, "w": 1}; f.update({str(i + 1): s + 2 for i, s in enumerate(seq)}); # v hangs the leg over one slot (w), w is a leaf-neighbour outside
    # outside: v on 0 and y on the last slot, v-y-w as in the core picture; mirrored so that the core's side matches
    for flip in (0, 1):
        g = {"v": 0, "x": 1, "y": 8}; g.update({str(i + 1): 2 + (s if not flip else M - s) for i, s in enumerate(seq)}); E = [("v", "y"), ("y", "x"), ("v", "1")] + [(str(i), str(i + 1)) for i in range(1, 6)]
        if graceful(g, E): break
    assert graceful(g, E); t1, w1, s1 = _core(g, E, set("123456")); t2, w2, s2 = _core(g, E, set("456")); assert t1 == t2 == 1
    F, ax = fig(1, 9.2, 5.4); a = ax[0]; a.add_patch(FancyBboxPatch((s1[0] - .42, -.38), len(s1) - .16, .76, boxstyle="round,pad=0.05,rounding_size=0.2", fc=B1, ec="none", zorder=.4)); a.add_patch(FancyBboxPatch((s2[0] - .4, -.3), len(s2) - .2, .6, boxstyle="round,pad=0.03,rounding_size=0.2", fc=G1, ec="none", zorder=.5))
    line(a, g, E, {"v": ROOT, "1": B1, "2": B1, "3": B1}, {("v", "1"): BLUE, ("1", "2"): BLUE, ("2", "3"): BLUE, ("3", "4"): GREEN, ("4", "5"): GREEN, ("5", "6"): GREEN}, "A ring (blue nodes) round a smaller core (green)",
         "the first 3 nodes of the big core lie round the last 3;\nthe small core has the same depth, 1, as the big one"); save(F, "ring")
def turn():
    prev = None; kinds = []
    for r in ROWS:
        f, E, k = _row(r); assert graceful(f, E) and f["v"] == 0
        if prev:
            pf, pE, pk = prev
            if k == pk + 1: assert alone(f, E, str(k)); kinds.append(f"leaf {k} added")
            else:
                A = lambda f, E: {tuple(sorted((f[a], f[b]))) for a, b in E}; d = len(A(f, E) - A(pf, pE)); assert k == pk and d <= 3; kinds.append(f"{d} arc{'s' * (d > 1)} move{'s' * (d == 1)}")
        else: kinds.append("start: core of 5")
        prev = (f, E, k)
    f, E, k = prev; t, w, sl = _core(f, E, set("45678")); assert t == 1 and w == "3"; f0, E0, _ = _row(ROWS[0]); t0, _, s0 = _core(f0, E0, set("12345"))
    # same shape, mirrored: node i of the first core <-> node i+3 of the last
    assert all(f0[str(i)] - s0[0] == sl[-1] - f[str(i + 3)] for i in range(1, 6))
    F, a = plt.subplots(figsize=(9.6, 7.4))
    for i, r in enumerate(ROWS):
        f, E, k = _row(r); y = -i
        for c, s in f.items():
            fc = ROOT if c == "v" else PALE if c in "xy" else "white"
            if i == 0 and c.isdigit(): fc = G1
            if i == len(ROWS) - 1 and c.isdigit(): fc = B1 if c in "123" else G1
            node(a, s, y, c, fc, s=300, fs=10.5)
        a.text(-.8, y, kinds[i], ha="right", va="center", fontsize=10.5, color=GREEN if "leaf" in kinds[i] else INK)
    a.text(5, -len(ROWS) + .1, "each row: who sits on slots 0, 1, 2, ...  1 to 8 are the nodes of the growing leg, v the root, x and y the rest.\nEnd of the turn: 1, 2, 3 are a ring (blue), 4 to 8 a core of the same shape, mirrored (green). Then the same again, inside.", ha="center", va="top", fontsize=10, color=INK)
    a.set_xlim(-3.6, 11); a.set_ylim(-len(ROWS) - .9, .7); a.axis("off"); a.set_title("One turn at depth 1: three leaves and five 3-steps, and the core is back", fontsize=12, color=INK); save(F, "turn")

def depth():
    E = parse("((())(()()))"); f, t = next((f, throat(f, E)) for f in lines(E) if throat(f, E) and throat(f, E) in (3, 4)); n = len(f)
    d = {x: (t - f[x] if f[x] < t else f[x] - t + 1) for x in f}; D = abs(t - (n - t)); assert 2 * sum((2 - deg(E, x)) * d[x] for x in f) == n + 2 + D * D
    F, ax = fig(1, 8, 5.4); inv = {s: x for x, s in f.items()}; row = [d[inv[s]] - 1 for s in range(n)]
    line(ax[0], f, E, {}, {}, "Depth: how many slots lie between a node and the throat", "\n\ngreen numbers: the depth of each node", gaps=[(t, GREEN, "")])
    for s in range(n): ax[0].text(s, -.62, row[s], ha="center", va="top", fontsize=12, color=GREEN)
    save(F, "depth")
def depth_law():
    c = 0
    for name in ["((())(()()))", "(()(())(()))", "((())(()))", "(()()(()()))"]:
        E = parse(name)
        for f in lines(E):
            t = throat(f, E)
            if t is None: continue
            n = len(f); q = lambda x: t - f[x] if f[x] < t else f[x] - t + 1; assert 2 * sum((2 - deg(E, x)) * q(x) for x in f) == n + 2 + (2 * t - n) ** 2; c += 1
            if name == "((())(()()))" and t in (3, 4): keep = (f, E, t)
    f, E, t = keep; n = len(f); inv = {s: x for x, s in f.items()}; q = lambda s: t - s if s < t else s - t + 1; tot = [(2 - deg(E, inv[s])) * q(s) for s in range(n)]
    F, ax = fig(1, 9, 5.8); a = ax[0]; line(a, f, E, {}, {}, "The depth law on a line with a throat", "\n\n\n\n\n\n" + f"sum of the last row: {sum(tot)}  =  (n + 2 + D²)/2  =  ({n} + 2 + {(2*t-n)**2})/2\nn = number of nodes, D = difference of the two sides ({t} and {n-t} nodes)", gaps=[(t, GREEN, "")], room=1.05)
    for j, (nm, v) in enumerate([("distance to the throat", [q(s) for s in range(n)]), ("2 minus number of neighbours", [2 - deg(E, inv[s]) for s in range(n)]), ("product", tot)]):
        a.text(-.6, -.62 - .42 * j, nm, ha="right", va="top", fontsize=9.5, color=GREEN)
        for s in range(n): a.text(s, -.62 - .42 * j, v[s], ha="center", va="top", fontsize=11, color=GREEN)
    a.set_xlim(-4, n); save(F, "depth_law"); print("depth law checked on", c, "throat lines")

def _spine_tree(w):
    E, k, p = [], 0, None; sp = []
    for c in w:
        if p is not None: E.append((p, k))
        p = k; sp.append(k); k += 1
        for _ in range(int(c)): E.append((p, k)); k += 1
    return E, sp
def word():
    w = "0201"; E, sp = _spine_tree(w); assert "".join(str(sum(1 for y in nbrs(E, s) if y not in sp)) for s in sp) == w
    pos = {s: (1.6 * i, 0) for i, s in enumerate(sp)}
    for i, s in enumerate(sp):
        l = [y for y in nbrs(E, s) if y not in sp]
        for j, y in enumerate(l): pos[y] = (1.6 * i + (j - (len(l) - 1) / 2) * .8, -1)
    F, ax = fig(1, 7.4, 3.6); a = ax[0]; tree(a, E, None, {y: GREEN for y in E and nodes(E) if y not in sp}, {(p, q): "#475569" for p, q in zip(sp, sp[1:])}, pos=pos, title="The word 0201", cap="count the leaves on each spine node, first node first")
    for i, c in enumerate(w): a.text(1.6 * i, .42, c, ha="center", fontsize=14, color=GREEN, fontweight="bold")
    a.set_ylim(-1.9, 1); save(F, "word")
def spine_theorem():
    # spine of 4 nodes carrying: a path of 2, two leaves, nothing, one leaf  (each piece at most 3 further nodes)
    E = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (1, 6), (1, 7), (3, 8)]; pieces = {s: below(E, s, 0) - (below(E, s + 1, 0) if s < 3 else set()) - {s} for s in range(4)}; assert all(len(p) <= 3 for p in pieces.values())
    f = next(lines(E)); assert graceful(f, E); F, ax = fig(2, 12.5, 4.6, [.85, 1.25])
    pos = {0: (0, 0), 1: (1.7, 0), 2: (3.4, 0), 3: (5.1, 0), 4: (0, -1), 5: (0, -2), 6: (1.3, -1), 7: (2.1, -1), 8: (5.1, -1)}
    tree(ax[0], E, f, {x: G1 for x in range(4, 9)}, {(0, 1): "#475569", (1, 2): "#475569", (2, 3): "#475569"}, pos=pos, title="A spine with small pieces (green)", cap="at most 3 further nodes at each spine node,\nany shapes, any order, any length of spine")
    line(ax[1], f, E, {x: G1 for x in range(4, 9)}, {}, "Such a tree is graceful: here one line"); save(F, "spine_theorem")
def any_slot():
    w = "0101010"; E, sp = _spine_tree(w); col = lambda x: _dist(E, 0, x) % 2; side = [x for x in nodes(E) if col(x) == 0]; got = {}
    for f in lines(E):
        t = throat(f, E)
        if t is None: continue
        s = f[0] if f[0] < t else len(f) - 1 - f[0]
        if s not in got: got[s] = f if f[0] < t else {x: len(f) - 1 - v for x, v in f.items()}
    o = len(side); mid = {(o - 1) / 2}; print("first node on slots", sorted(got), "of", o); assert set(range(o)) - set(got) <= mid
    ks = sorted(got)[:4]; F, ax = fig(4 if len(ks) > 3 else len(ks), 15.5, 4.0)
    for a, s in zip(ax, ks):
        f = got[s]; t = throat(f, E); assert f[0] == s and graceful(f, E); line(a, f, E, {0: ROOT}, {}, f"first spine node on slot {s}", gaps=[(t, GREEN, "throat")])
    F.text(.5, .02, f"one arm, word {w}: its first node (orange) can stand on every slot of its side of the throat" + (f"; the exact middle, slot {o//2}, fails here" if set(range(o)) - set(got) else ""), ha="center", fontsize=11, color=INK); save(F, "any_slot")
def _dist(E, a, b):
    d = {a: 0}; q = [a]
    for x in q:
        for y in nbrs(E, x):
            if y not in d: d[y] = d[x] + 1; q.append(y)
    return d[b]
def hanging_rule():
    # src/hub/WRITEUP.md, section 2: root v with arm a = 010, then arm b = 010 goes into the throat
    f = {s: i for i, s in enumerate(["a2", "v", "a1", "a3", "a2'"])}; E = [("v", "a1"), ("a1", "a2"), ("a2", "a3"), ("a2", "a2'")]; assert graceful(f, E); t = throat(f, E); assert t == 2
    g = {s: i for i, s in enumerate(["a2", "v", "b2", "b3", "b2'", "b1", "a1", "a3", "a2'"])}; E2 = E + [("v", "b1"), ("b1", "b2"), ("b2", "b3"), ("b2", "b2'")]; assert graceful(g, E2); t2 = throat(g, E2)
    dp = lambda f, t: t - f["v"] - 1; assert dp(f, t) == 0 and dp(g, t2) == 1; new = {x for x in g if x[0] == "b"}; F, ax = fig(2, 13, 5.0, [1, 1.7])
    line(ax[0], f, E, {"v": ROOT}, {}, "The root with one arm: depth 0", names={x: x for x in f}, gaps=[(t, GREEN, "throat")])
    line(ax[1], g, E2, {"v": ROOT, **{x: G1 for x in new}}, {e: GREEN for e in E2 if set(e) & new}, "A second arm hung in the throat: the root is now at depth 1", "the old arcs pass over the new arm and grow by its 4 nodes;\none node of the new arm (b2) lies between the root and the new throat", names={x: x for x in g}, gaps=[(t2, GREEN, "throat")]); save(F, "hanging_rule")
def swap():
    # src/leg3: v with leaves on 1..4, q the leaf on slot x = 4, a = 1: leg q - a - (x-a) - (x-2a)
    f = {s: s for s in range(5)}; E = [(0, s) for s in range(1, 5)]; x, a_ = 4, 1; A, B, C = a_, x - a_, x - 2 * a_; assert len({A, B, C, x}) == 4
    E2 = [(0, 4), (4, A), (A, B), (B, C)] + [(0, 5), (0, 6), (0, 7)]; g = {s: s for s in range(8)}; assert graceful(f, E) and graceful(g, E2)
    F, ax = fig(2, 12.5, 4.6, [1, 1.45]); line(ax[0], f, E, {0: ROOT, 4: BLUE, **{s: Y1 for s in (1, 2, 3)}}, {(0, s): AMBER for s in (1, 2, 3)}, "Before: leaves of the root on slots 1, 2, 3", "the three yellow leaves hold lengths 1, 2, 3")
    line(ax[1], g, E2, {0: ROOT, 4: BLUE, 1: G1, 2: G1, 3: G1, 5: Y1, 6: Y1, 7: Y1}, {(4, 1): GREEN, (1, 3): GREEN, (3, 2): GREEN, **{(0, s): AMBER for s in (5, 6, 7)}}, "After: a leg of 3 hangs on the blue node", "the yellow leaves moved to the top slots 5, 6, 7;\nthe new leg 4-1-3-2 has the lengths 3, 2, 1 they gave up"); save(F, "swap")
def inside_out():
    E = parse("((())(()()))"); f, t = next((f, throat(f, E)) for f in lines(E) if throat(f, E) in (3, 4)); n = len(f); g = {x: (t - 1 - s if s < t else n - 1 - (s - t)) for x, s in f.items()}; assert graceful(g, E) and throat(g, E) == t and all(L(g, e) == n - L(f, e) for e in E)
    F, ax = fig(2, 12, 4.6); line(ax[0], f, E, {}, {}, "A line with a throat", gaps=[(t, GREEN, "throat")]); line(ax[1], g, E, {}, {}, "Inside out: each side reversed", f"every length L has become {n} - L", gaps=[(t, GREEN, "throat")]); save(F, "inside_out")

if __name__ == "__main__": run([zigzag_, zigzag_trap, tower, two_bracket_step, kotzig_graph, jump, j_step, core, ring, turn, depth, depth_law, word, spine_theorem, any_slot, hanging_rule, swap, inside_out])
