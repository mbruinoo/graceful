#!/usr/bin/env python3
"""Glossary pictures: lemmas and rules of README 27 to 36. Every example is found by search and asserted.
Usage, from the top folder: python3 src/figs/glossary_lemmas.py [picture ...]"""
from gloss_lib import *
RED = "#dc2626"

def outer_bracket():
    E = parse("(()(())(()))"); f = next(f for f in lines(E, {0: 0}))
    top = [e for e in E if L(f, e) == len(f) - 1]; assert sorted(f[x] for x in top[0]) == [0, len(f) - 1]
    F, ax = fig(1, 6.6, 4.2); line(ax[0], f, E, {0: ROOT}, {top[0]: BLUE}, "The outer bracket: the longest arc", "it joins the two end slots and passes over everything else")
    save(F, "outer_bracket")

def fixed_end():
    # chains of single peels from a line with v on slot 0 down to one edge
    def chains(f, E):
        if len(f) == 2: yield [(f, E)]; return
        for y in leaves(E):
            if alone(f, E, y):
                for c in chains(*remove(f, E, [y])): yield c + [(f, E)]
    hit = None
    for name in ["(()(()))", "((()()))", "((()))", "(()(()()))", "((())(()))", "(()()(()))", "(((()))())"]:
        E = parse(name)
        for f in lines(E, {0: 0}):
            cs = list(chains(f, E))
            bad = [c for c in cs if sum(0 not in g for g, _ in c) >= 2]
            good = [c for c in cs if all(0 in g and g[0] == 0 for g, _ in c)]
            if bad:
                assert good
                if len(f) == 5 and not hit: hit = (bad[0], good[0])
    F, ax = fig(4, 13.5, 6.4, [2.5, 3.5, 4.5, 5.5], rows=2)
    for r, c in enumerate(hit):
        for i, (g, E2) in enumerate(c): line(ax[r][i], g, E2, {0: ROOT}, {}, f"{len(g)} nodes", "" if 0 in g else "v is not here yet", h=2.7)
    F.tight_layout(rect=(0, 0, 1, .93), h_pad=4)
    F.text(.03, .955, "A chain in which the root v (orange) arrives late:", fontsize=12.5, color=INK)
    F.text(.03, .475, "A chain to the same line, with v on slot 0 from the first edge on:", fontsize=12.5, color=INK)
    F.savefig("figures/gloss_fixed_end.png", dpi=150, bbox_inches="tight", facecolor="white"); plt.close(F); print("fixed_end")

def _grow(f, E, p, k):
    """largest number of nodes (up to k) of a bare path that can be hung on p by sorted-gap inserts, with one such chain"""
    best = [(f, E)]
    if k == 0: return best
    for s in range(len(f) + 1):
        new = 100 + len(f); g, E2 = insert(f, E, p, s, new)
        if graceful(g, E2):
            c = [(f, E)] + _grow(g, E2, new, k - 1)
            if len(c) > len(best): best = c
            if len(best) == k + 1: break
    return best
def path_law():
    E = parse("(()(()())())")
    for f in lines(E, {0: 0}):
        o = {p: len(_grow(f, E, p, 5)) - 1 for p in f}
        end = [p for p in f if f[p] in (0, len(f) - 1)]
        assert all(v <= 2 or v == 5 for v in o.values()) and all(o[p] == 5 for p in end)
        mid = [p for p in f if o[p] == 2 or o[p] == 1]
        if mid: break
    bad = max(mid, key=lambda p: o[p]); good = [p for p in end if p != 0][0]; F, ax = fig(3, 14, 7.6, [1, 1.35, 1.35], rows=2)
    A, B = _grow(f, E, good, 3), _grow(f, E, bad, 5)
    col = {100 + len(f) + i: GREEN for i in range(6)}; ec = lambda E2: {e: GREEN for e in E2 if e[1] >= 100}
    for r, (c, p, t) in enumerate([(A, good, "End node: the path grows for ever"), (B, bad, f"Inside node: at most {len(B)-1} here, then stuck")]):
        pick = [c[0], c[-1]] if r else [c[0], c[1], c[3]]
        for i in range(3):
            if i < len(pick): line(ax[r][i], pick[i][0], pick[i][1], {p: BLUE, **col}, ec(pick[i][1]), t if i == 0 else f"{len(pick[i][0]) - len(f)} path node{'s' if len(pick[i][0]) - len(f) > 1 else ''} added")
            else:
                ax[r][i].axis("off"); ax[r][i].text(.5, .5, "stuck: no gap takes\nthe next path node\n(law: never more than 2\nat such a node)", ha="center", va="center", fontsize=11, color=RED, transform=ax[r][i].transAxes)
    save(F, "path_law")

def _throat_line(E, r=0):
    return next(f for f in lines(E, {r: 0}) if throat(f, E))
def throat_lemma():
    E = parse("(()(()()))"); f = _throat_line(E); t = throat(f, E); w = next(x for x in f if f[x] == t - 1)
    if w == 0: w = next(x for x in f if f[x] == t)
    g, E2 = insert(f, E, w, t, 50); assert graceful(g, E2) and alone(g, E2, 50); t2 = throat(g, E2); assert t2 and abs(g[w] - g[50]) == 1
    for l in leaves(E):
        if l != w and alone(f, E, l): assert alone(g, E2, l)
    F, ax = fig(2, 10.5, 4.3, [1, 1.15])
    line(ax[0], f, E, {0: ROOT, w: BLUE}, {}, "Before: a throat, blue node beside it", gaps=[(t, GREEN, "throat")])
    line(ax[1], g, E2, {0: ROOT, w: BLUE, 50: GREEN}, {(w, 50): GREEN}, "After: a leaf of the blue node in the throat", gaps=[(t2, GREEN, "a throat again")])
    save(F, "throat_lemma")

def _glue(f, E, H, w, h, EH):
    """glue the line h (root w' = node 0 of EH on slot 0) into the throat of f at w (beside the throat)"""
    t = throat(f, E); m = len(h) - 1; lo = f[w] == t - 1; assert lo or f[w] == t
    g = {x: s + (m if s >= t else 0) for x, s in f.items()}
    if lo: k = {x: t - 1 + s for x, s in h.items()}
    else: k = {x: t + m - s for x, s in h.items()}
    assert k[0] == g[w]
    ren = {x: (w if x == 0 else 200 + x) for x in h}; g.update({ren[x]: s for x, s in k.items()})
    return g, E + [(ren[a], ren[b]) for a, b in EH], ren
def gluing():
    E = parse("(()(()))"); f = _throat_line(E); t = throat(f, E); w = next(x for x in f if f[x] == t - 1 and x != 0) if f[0] != t - 1 else next(x for x in f if f[x] == t)
    EH = parse("(()(()))"); h = next(x for x in lines(EH, {0: 0}) if any(alone(x, EH, l) for l in leaves(EH))); g, E2, ren = _glue(f, E, None, w, h, EH)
    assert graceful(g, E2) and is_tree(E2)
    for l in leaves(EH): assert alone(h, EH, l) == alone(g, E2, ren[l])
    for l in leaves(E):
        if l != w: assert alone(f, E, l) == alone(g, E2, l)
    F, ax = fig(3, 15, 4.3, [1, .85, 1.7]); new = {ren[x] for x in h if x}
    line(ax[0], f, E, {w: BLUE}, {}, "A line with a throat", gaps=[(t, GREEN, "throat")])
    line(ax[1], h, EH, {0: BLUE, **{x: G1 for x in h if x}}, {e: GREEN for e in EH}, "A second line, blue node on slot 0")
    line(ax[2], g, E2, {w: BLUE, **{x: G1 for x in new}}, {e: GREEN for e in E2 if e[0] in new or e[1] in new}, "Glued at the blue node: graceful", f"the second line sits in the throat unchanged;\neach old arc passes over it and grows by {len(h)-1}")
    save(F, "gluing_lemma")

def two_stars():
    E = parse("(()(()())(()()))"); A, B = [3, 4], [6, 7]; assert sorted(leaves(E)) == [1] + A + B
    n = 0; keep = None
    for f in lines(E, {0: 0}):
        a, b = any(alone(f, E, x) for x in A), any(alone(f, E, x) for x in B); n += 1; assert not (a and b)
        if a or b: keep = keep or (f, a)
    f, a = keep; S = A if a else B; O = B if a else A
    F, ax = fig(2, 10.5, 4.2, [.8, 1.2]); nc = {0: ROOT, **{x: GREEN for x in S if alone(f, E, x)}, **{x: "#fecaca" for x in O}}
    tree(ax[0], E, f, nc, title="The root with two stars", cap="green: comes off alone\npink: leaves of the other star, neither does")
    line(ax[1], f, E, nc, {(nbrs(E, x)[0], x): GREEN for x in S if alone(f, E, x)}, "One graceful line with the root on slot 0", f"in none of the {n} graceful lines of this tree (root on 0)\ndo both stars have a leaf that comes off alone")
    save(F, "two_stars")

def survival():
    ok = None
    for name in ["(()()(()))", "(()(())(()))", "(()()(()()))", "(()(()())(()))", "(()()(()())(()))", "(()()((())()))", "(()()(()()())(()))"]:
        E = parse(name)
        for f in lines(E, {0: 0}):
            al = [l for l in leaves(E) if alone(f, E, l)]
            for w in f:
                if w == 0: continue
                for s in ready_slots(f, E, w):
                    if not 0 < s < len(f): continue
                    g, E2 = insert(f, E, w, s, 50); r = {}
                    for l in al:
                        if l == w: continue
                        a = s in range(min(f[x] for x in (l, nbrs(E, l)[0])) + 1, max(f[x] for x in (l, nbrs(E, l)[0])) + 1); b = over(g, (w, 50), g[l])
                        assert alone(g, E2, l) == (a != b); r[l] = a != b
                    if len(set(r.values())) == 2 and not ok: ok = (f, E, w, s, g, E2, r)
        if ok: break
    f, E, w, s, g, E2, r = ok; F, ax = fig(2, 12, 4.7, [1, 1.12])
    nc = {0: ROOT, w: BLUE, **{l: Y1 for l in r}}; nd = {0: ROOT, w: BLUE, 50: GREEN, **{l: (Y1 if v else "#fecaca") for l, v in r.items()}}
    line(ax[0], f, E, nc, {}, "Before: the yellow leaves come off alone", gaps=[(s, GREEN, "gap")])
    line(ax[1], g, E2, nd, {(w, 50): GREEN, **{(nbrs(E, l)[0], l): (AMBER if v else RED) for l, v in r.items()}}, "After: a new leaf (green) went in",
         "yellow still comes off alone; pink no longer does.\nA leaf survives if exactly one holds: the gap was under its arc,\nor it lies under the new arc")
    save(F, "survival_rule")

def _circ(a, cs, title="", cap="", hl=None):
    x = 0
    import math
    for c in cs:
        k = len(c); R = 0 if k == 1 else 0.42 + 0.17 * k; x += R + 0.5
        P = [(x + R * math.sin(2 * math.pi * i / k), R * math.cos(2 * math.pi * i / k)) for i in range(k)]
        if k == 1: a.annotate("", xy=(x + .16, .24), xytext=(x - .16, .24), arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=-1.9", color=INK, lw=1.4))
        for i in range(k):
            if k > 1: a.annotate("", xy=P[(i + 1) % k], xytext=P[i], arrowprops=dict(arrowstyle="->", color=INK, lw=1.4, shrinkA=11, shrinkB=11, connectionstyle="arc3,rad=-0.18"))
            node(a, *P[i], c[i], (hl or {}).get(c[i], "white"), s=330)
        x += R + 0.5
    a.set_xlim(-.1, x + .1); a.set_ylim(-2.1, 1.7); a.set_aspect("equal"); a.axis("off"); a.set_title(title, fontsize=11.5, color=INK)
    if cap: a.text(x / 2, -1.25, cap, ha="center", va="top", fontsize=10, color=INK)
def permutation():
    E, f = next((E, f) for E in map(parse, ["((()())((())))"]) for f in lines(E, {0: 0})
                if sorted(map(len, cycles(pi(f, E, 0)))) in ([1, 2, 3], [2, 4], [1, 1, 4], [1, 1, 2, 2])); p = pi(f, E, 0)
    assert sorted(p.values()) == sorted(p); P = parent_map(E, 0); cs = cycles(p); pal = [B1, Y1, G1]; hl = {s: pal[i] for i, c in enumerate(cs) for s in c}
    F, ax = fig(2, 12.5, 4.6, [1.15, 1])
    line(ax[0], f, E, {0: ROOT, **{x: hl[f[x]] for x in f if x}}, {}, "Each node owns the arc that leads to the root", "\n".join(["node: " + "  ".join(str(s) for s in sorted(p)), "its arc: " + "  ".join(str(p[s]) for s in sorted(p))]))
    _circ(ax[1], cs, "The loops: go from a node to the number of its arc", "every number occurs once as a node and once as an arc,\nso the arrows close up into loops", hl)
    save(F, "permutation")

def loop_move():
    E = parse("(()(()())(()))")
    for f in lines(E, {0: 0}):
        p = pi(f, E, 0); c = [c for c in cycles(p) if len(c) == 2]
        if c and max(map(len, cycles(p))) < 5: break
    c = c[0]; P = parent_map(E, 0); Z = [x for x in f if f[x] in c]; E2 = [(0, x) if x in Z else (P[x], x) for x in f if x]; assert graceful(f, E2) and is_tree(E2)
    for r in range(1, 5):       # exactly when: any set of nodes, folded, stays graceful iff it is a union of loops
        for S in itertools.combinations([x for x in f if x], r):
            G = [(0, x) if x in S else (P[x], x) for x in f if x]; assert graceful(f, G) == ({f[x] for x in S} == {p[f[x]] for x in S})
    F, ax = fig(3, 15, 4.3, [1.25, .55, 1.25])
    line(ax[0], f, E, {0: ROOT, **{x: Y1 for x in Z}}, {(P[x], x): AMBER for x in Z}, "Before", f"node {c[0]} owns arc {c[1]}, node {c[1]} owns arc {c[0]}")
    _circ(ax[1], [c], "Their loop", "", {s: Y1 for s in c})
    line(ax[2], f, E2, {0: ROOT, **{x: Y1 for x in Z}}, {(0, x): AMBER for x in Z}, "Folded: both hang on the root", "the same two lengths, exchanged: still graceful.\nBackwards it is called an unfold")
    save(F, "loop_move")

def _tape(a, f, y, N, nc, extra=()):
    for s in range(N + 1): node(a, s, y, s if s in f.values() else "", nc.get(next((x for x in f if f[x] == s), None), "white") if s in f.values() else PALE, s=230, fs=9, ec=INK if s in f.values() else GREY)
def closed_build():
    # one node per step from v on 0, unused labels one block and unused lengths one block after every step
    E = parse("(()(()())(()))"); N = len(E)
    def ok(S):
        S = sorted(S); return not S or S[-1] - S[0] == len(S) - 1
    def go(f, ln):
        if len(f) == N + 1: yield [dict(f)]; return
        for x in nodes(E):
            if x in f: continue
            for p in nbrs(E, x):
                if p not in f: continue
                for s in range(N + 1):
                    d = abs(s - f[p])
                    if s in f.values() or d in ln or d == 0: continue
                    g = {**f, x: s}; l2 = ln | {d}
                    if ok(set(range(N + 1)) - set(g.values())) and ok(set(range(1, N + 1)) - l2):
                        for c in go(g, l2): yield [dict(f)] + c
    c = next(c for c in go({0: 0}, frozenset()) if any({1, N} <= {L(g, e) for e in E if e[0] in g and e[1] in g} for g in c[2:5])); pick = [c[2], c[4], c[-1]]
    F, ax = fig(3, 14.5, 4.3)
    for a, f in zip(ax, pick):
        E2 = [e for e in E if e[0] in f and e[1] in f]; assert graceful(c[-1], E); fl = sorted(set(range(N + 1)) - set(f.values())); ul = sorted(set(range(1, N + 1)) - {L(f, e) for e in E2}); assert ok(fl) and ok(ul) and len(fl) == len(ul)
        a.plot([-.4, N + .4], [0, 0], color=GREY, lw=1)
        for e in E2: arc(a, *sorted((f[e[0]], f[e[1]])))
        for x, s in f.items(): node(a, s, 0, s, ROOT if x == 0 else "white")
        for s in fl: node(a, s, 0, "", PALE, ec=GREY)
        b = lambda S: "none" if not S else ", ".join(map(str, S)); a.set_xlim(-.7, N + .7); a.set_ylim(-1.7, N * .45 + .7); a.set_aspect("equal"); a.axis("off")
        a.text(N / 2, -.5, f"free slots (grey): {b(fl)}\nfree lengths: {b(ul)}", ha="center", va="top", fontsize=10.5, color=GREEN); a.set_title(f"After {len(E2)} arcs", fontsize=11.5, color=INK)
    save(F, "closed_build")

def two_stacks():
    # chain in which every new leaf goes in right beside the one before; it comes off again in reverse order
    f, E = {0: 0, 1: 1}, [(0, 1)]; st = [(f, E)]; import random; rnd = random.Random(4)
    while len(st[-1][0]) < 6:
        g, E2 = st[-1]; k = len(g); last = k - 1; o = []
        for p in g:
            for s in ready_slots(g, E2, p):
                h, E3 = insert(g, E2, p, s, k)
                if abs(h[k] - h[last]) == 1 and h[0] == 0: o.append((h, E3))
        st.append(o[-1] if k in (3, 5) else o[0])
    for g, E2 in st[1:]: assert graceful(g, E2) and alone(g, E2, len(g) - 1) and g[0] == 0
    F, ax = fig(4, 15, 3.9, [3.4, 4.4, 5.4, 6.4])
    for a, (g, E2) in zip(ax, st[1:]):
        k = len(g) - 1; line(a, g, E2, {0: ROOT, k: GREEN, k - 1: G1}, {E2[-1]: GREEN}, f"{k+1} nodes", h=3.3)
    F.text(.5, .02, "dark green: the new leaf, always right beside the one before it (pale). Every stage is graceful, and the newest leaf comes off alone.", ha="center", fontsize=11, color=INK)
    save(F, "two_stacks")

def transfer():
    # Hrnciar-Haviar: move leaves a, b from u to w when a + b = u + w (slots); here the smallest useful case
    E = parse("((()()())())"); out = None
    for name in ["((()()())())", "((()())())", "(((()()())))", "((()()))"]:
        E = parse(name)
        for f in lines(E):
            for u, w in itertools.permutations(f, 2):
                lv = [l for l in leaves(E) if nbrs(E, l) == [u] and l != w]
                for a, b in itertools.combinations(lv, 2):
                    if f[a] + f[b] == f[u] + f[w]:
                        E2 = [e for e in E if a not in e and b not in e] + [(w, a), (w, b)]
                        assert graceful(f, E2) and is_tree(E2)
                        if not same_tree(E, E2) and out is None: out = (f, E, u, w, a, b, E2)
        if out: break
    f, E, u, w, a, b, E2 = out; F, ax = fig(2, 11, 4.2); nc = {u: BLUE, w: ROOT, a: GREEN, b: GREEN}
    line(ax[0], f, E, nc, {(u, a): GREEN, (u, b): GREEN}, f"Before: green leaves on node {f[u]} (blue)", f"{f[a]} + {f[b]} = {f[u]} + {f[w]}")
    line(ax[1], f, E2, nc, {(w, a): GREEN, (w, b): GREEN}, f"After: both moved to node {f[w]} (orange)", "no slot changes; the two green lengths change places")
    save(F, "transfer")

if __name__ == "__main__": run([outer_bracket, fixed_end, path_law, throat_lemma, gluing, two_stars, survival, permutation, loop_move, closed_build, two_stacks, transfer])
