#!/usr/bin/env python3
"""Glossary pictures: putting a leaf in, taking leaves off (README 24 to 29).
Usage, from the top folder: python3 src/figs/glossary_moves.py [picture ...]
Each picture is found by search from the definition, and the property it shows is asserted before drawing."""
from gloss_lib import *

def bracket_rule():
    E = parse("(()(())(()))"); y = None
    for f in lines(E, {0: 0}):
        for y in leaves(E):
            d = L(f, (y, nbrs(E, y)[0]))
            if 2 <= d <= 3 and alone(f, E, y) and deg(E, nbrs(E, y)[0]) > 1 and nbrs(E, y)[0] != 0: break
        else: continue
        break
    d = L(f, (y, nbrs(E, y)[0])); own = (nbrs(E, y)[0], y)
    big = [e for e in E if L(f, e) > d]; small = [e for e in E if L(f, e) < d]
    assert all(over(f, e, f[y]) for e in big) and not any(over(f, e, f[y]) for e in small)
    # and a leaf of the same tree that does not come off alone
    for g in lines(E, {0: 0}):
        bad = [z for z in leaves(E) if z != y and not alone(g, E, z) and nbrs(E, z)[0] != 0]
        if bad: break
    z = bad[0]; dz = L(g, (z, nbrs(E, z)[0]))
    wrong = [e for e in E if z not in e and (L(g, e) > dz) != over(g, e, g[z])]; assert wrong
    F, ax = fig(2, 11, 4.0)
    line(ax[0], f, E, {0: ROOT, y: GREEN}, {**{e: BLUE for e in big}, **{e: AMBER for e in small}, own: GREEN, own[::-1]: GREEN},
         "Yes: the green leaf comes off alone", f"blue: longer than {d}, passes over the leaf\norange: shorter than {d}, stays clear of it")
    line(ax[1], g, E, {0: ROOT, z: GREEN}, {**{e: "#dc2626" for e in wrong}, (nbrs(E, z)[0], z): GREEN},
         "No: this one does not", "red: breaks the rule\n(too long and not over it, or too short and over it)")
    save(F, "bracket_rule")

def sorted_gap_insert():
    E = parse("(()(())())"); 
    for f in lines(E, {0: 0}):
        c = [(g, p) for g in range(2, len(f)) for p in f if g in ready_slots(f, E, p) and p != 0 and 2 <= len(shadow(f, E, g)) <= 3]
        if c: break
    g, p = c[0]; sh = shadow(f, E, g); k = len(sh); n = len(f); assert sorted_gap(f, E, g)
    h, E2 = insert(f, E, p, g, 9); assert graceful(h, E2) and L(h, (p, 9)) == n - k
    F, ax = fig(2, 11, 3.9)
    line(ax[0], f, E, {0: ROOT, p: BLUE}, {e: BLUE for e in sh}, "Before: a sorted gap", f"over the gap lie the {k} longest arcs, and no other", top=n, gaps=[(g, GREEN, "gap")])
    line(ax[1], h, E2, {0: ROOT, p: BLUE, 9: GREEN}, {**{e: BLUE for e in sh}, (p, 9): GREEN}, "After: slot opened, leaf put in",
         f"the {k} blue arcs grow by one,\nthe new arc gets the length that is now free: {n-k}")
    save(F, "sorted_gap_insert")

def _word(f, E, y, z):
    a, b = sorted((y, z), key=lambda x: L(f, (x, nbrs(E, x)[0]))); d1, d2 = (L(f, (x, nbrs(E, x)[0])) for x in (a, b))
    k = {L(f, e): over(f, e, f[a]) + over(f, e, f[b]) for e in E if a not in e and b not in e}
    ok = all(k[v] == 0 for v in k if v < d1) and all(k[v] == 2 for v in k if v > d2)
    w = "".join(str(k[v]) for v in range(d1 + 1, d2)); t = w
    while t and ok:
        if t[0] == "1": t = t[1:]
        elif t[:2] == "02": t = t[2:]
        else: ok = False
    return ok, w, k, a, b, d1, d2
def pair_rule():
    # smallest tree with a pair whose word has a block 02; the rule is checked against the definition on the way
    best = None
    for name in ["((())(()))", "(()(())(()))", "((()())(()))", "((())(())(()))", "((()())(()()))", "(((())())(()))", "(()(()())(()))", "((())(()())(()))"]:
        E = parse(name)
        for f in lines(E):
            for y, z in itertools.combinations(leaves(E), 2):
                ok, w, *_ = _word(f, E, y, z); assert ok == together(f, E, [y, z])
                if ok and "02" in w and best is None: best = (f, E, y, z)
        if best: break
    f, E, y, z = best; ok, w, k, a, b, d1, d2 = _word(f, E, y, z)
    g, E2 = remove(f, E, [a, b]); assert graceful(g, E2)
    col = {0: AMBER, 1: INK, 2: BLUE}
    F, ax = fig(2, 11, 4.4, [1.25, 1])
    ec = {e: col[k[L(f, e)]] for e in E if a not in e and b not in e}
    for x in (a, b): ec[(nbrs(E, x)[0], x)] = GREEN
    line(ax[0], f, E, {a: GREEN, b: GREEN}, ec, f"Two green leaves, arcs {d1} and {d2}",
         "blue passes over both leaves (2), orange over none (0)\nlengths between " + f"{d1} and {d2}, in order: {', '.join(str(v) for v in range(d1+1, d2))} give the word {' '.join(w)}")
    line(ax[1], g, E2, {}, {e: col[k[L(f, e)]] for e in E2}, "Both off, gaps closed: graceful", "\n".join([f"block 02: arc {v-1} keeps its length,\narc {v} loses two" for v in range(d1+2, d2) if k[v] == 2 and k[v-1] == 0][:1]))
    save(F, "pair_rule")

def true_pair_():
    for name in ["((())(()))", "(()(())(()))", "((()())(()))", "((())(())(()))"]:
        E = parse(name)
        hit = [(f, y, z) for f in lines(E, {0: 0}) for y, z in itertools.combinations(leaves(E), 2) if 0 not in (y, z) and true_pair(f, E, y, z)]
        if hit: break
    f, y, z = hit[0]; F, ax = fig(4, 14.5, 3.7, [1.25, 1.1, 1.1, 1])
    line(ax[0], f, E, {0: ROOT, y: GREEN, z: GREEN}, {(nbrs(E, x)[0], x): GREEN for x in (y, z)}, "The line, two green leaves")
    for a, q in zip(ax[1:3], (y, z)):
        g, E2 = remove(f, E, [q]); ls = [L(g, e) for e in E2]; dup = [d for d in set(ls) if ls.count(d) > 1]; assert dup and not graceful(g, E2)
        line(a, g, E2, {0: ROOT, (z if q == y else y): GREEN}, {e: "#dc2626" for e in E2 if L(g, e) in dup}, f"Only leaf {f[q]} off", f"not graceful:\nlength {dup[0]} twice", "#dc2626")
    g, E2 = remove(f, E, [y, z]); assert graceful(g, E2)
    line(ax[3], g, E2, {0: ROOT}, {}, "Both off", "graceful again", GREEN)
    save(F, "true_pair")

def clean_set():
    for name in ["(()(()()))", "(()(()())())", "(()(()()()))", "((())(()()()))", "(()(()()()()))"]:
        E = parse(name); hit = []
        for f in lines(E, {0: 0}):
            for y, z in itertools.combinations(leaves(E), 2):
                if 0 in (y, z) or nbrs(E, y) != nbrs(E, z) or nbrs(E, y)[0] == 0: continue
                if clean(f, E, [y, z]) and not alone(f, E, y) and not alone(f, E, z): hit.append((f, y, z))
        if hit: break
    f, y, z = hit[0]; w = nbrs(E, y)[0]; assert together(f, E, [y, z])
    # clone: each copy beside its original, on the side away from w
    g, E2, new = dict(f), list(E), 50
    for x in (y, z):
        s = g[x] + (1 if g[x] > g[w] else 0); g, E2 = insert(g, E2, w, s, new); new += 1
    assert graceful(g, E2) and clean(g, E2, [50, 51]) and clean(g, E2, [y, z])
    F, ax = fig(2, 12.5, 4.6, [1, 1.3])
    line(ax[0], f, E, {0: ROOT, w: BLUE, y: GREEN, z: GREEN}, {(w, y): GREEN, (w, z): GREEN}, "A clean pair on the blue node",
         "every arc passes over as many green leaves\nas there are green arcs shorter than it")
    line(ax[1], g, E2, {0: ROOT, w: BLUE, y: GREEN, z: GREEN, 50: G1, 51: G1}, {(w, y): GREEN, (w, z): GREEN, (w, 50): "#65a30d", (w, 51): "#65a30d"}, "Clone lemma: each green leaf doubled in place",
         "each copy (pale) stands right beside its original,\non the side away from the blue node: still graceful")
    save(F, "clone_lemma")

def sibling_lemma():
    E = parse("(()(()())(()))")
    for f in lines(E, {0: 0}):
        c = [y for y in leaves(E) if nbrs(E, y)[0] != 0 and alone(f, E, y)]
        if len(c) >= 2: break
    y = c[0]; w = nbrs(E, y)[0]; s = f[y] + (1 if f[y] > f[w] else 0); g, E2 = insert(f, E, w, s, 50)
    assert graceful(g, E2) and alone(g, E2, y) and alone(g, E2, 50) and all(alone(g, E2, x) for x in c)
    F, ax = fig(2, 11.5, 4.3, [1, 1.12]); oth = [x for x in c if x != y]
    line(ax[0], f, E, {0: ROOT, w: BLUE, y: GREEN, **{x: Y1 for x in oth}}, {(w, y): GREEN}, "Before: the green leaf comes off alone", "yellow: another leaf that comes off alone")
    line(ax[1], g, E2, {0: ROOT, w: BLUE, y: GREEN, 50: G1, **{x: Y1 for x in oth}}, {(w, y): GREEN, (w, 50): "#65a30d"}, "After: a twin (pale) put in beside it",
         "graceful, both twins come off alone,\nand the yellow leaf still does")
    save(F, "sibling_lemma")

def port():
    E = parse("(()(())(()))")
    for f in lines(E, {0: 0}):
        c = [(p, s) for p in f if p != 0 and deg(E, p) > 1 for s in ready_slots(f, E, p) if 1 < s < len(f)]
        if c: break
    p, s = c[0]; st = [(f, E, s)]; g, E2 = f, E
    for i in range(2):
        g, E2 = insert(g, E2, p, s, 50 + i); assert graceful(g, E2)
        s = g[50 + i] + (1 if g[50 + i] > g[p] else 0); assert s in ready_slots(g, E2, p); st.append((g, E2, s))
    F, ax = fig(3, 14.5, 4.2, [1, 1.15, 1.3])
    for i, (a, (g, E3, t)) in enumerate(zip(ax, st)):
        line(a, g, E3, {0: ROOT, p: BLUE, 50: GREEN, 51: GREEN}, {(p, 50): GREEN, (p, 51): GREEN}, ["A port of the blue node", "One leaf in: beside it, a port again", "Two leaves in: a port again"][i], gaps=[(t, GREEN, "port")])
    save(F, "port")

def spare():
    E = parse("(()()(()(())))"); f = next(lines(E, {0: 0})); sp = [x for x in leaves(E) if nbrs(E, x) == [0]]; assert len(sp) == 2 and graceful(f, E)
    F, ax = fig(2, 9.5, 4.1, [0.8, 1.3])
    tree(ax[0], E, f, {0: ROOT, **{x: GREEN for x in sp}}, title="The tree", cap="orange: the root v\ngreen: its two spares")
    line(ax[1], f, E, {0: ROOT, **{x: GREEN for x in sp}}, {(0, x): GREEN for x in sp}, "A graceful line with v on slot 0", "a spare's arc is as long as its slot number")
    assert all(L(f, (0, x)) == f[x] for x in sp); save(F, "spare")

def near_miss():
    # README 25: hang the leaf one short of where the sorted-gap rule wants it (one length doubled, one missing), then repair
    def bands(f, E):
        ls = [L(f, e) for e in E]; n = len(f); return [d for d in range(1, n) if ls.count(d) == 2], [d for d in range(1, n) if d not in ls]
    out = None
    for name in ["((()))", "(()(()))", "((())(()))", "(()(())(()))", "((())(())(()))"]:
        E = parse(name)
        for f in lines(E, {0: 0}):
            for g in range(1, len(f)):
                if not sorted_gap(f, E, g): continue
                for p in f:
                    h, E2 = insert(f, E, p, g, 50)
                    if L(h, (p, 50)) != len(f) - len(shadow(f, E, g)) - 1: continue
                    D, M = bands(h, E2)
                    if len(D) != 1 or len(M) != 1: continue
                    for q in E and list(h):
                        for s in range(1, len(h)):
                            k, E3 = insert(h, E2, q, s, 51)
                            if graceful(k, E3) and q not in (50,) and not ready_slots(f, E, p) and not ready_slots(f, E, q): out = (f, E, p, g, h, E2, D[0], M[0], q, k, E3); break
                        if out: break
                    if out: break
                if out: break
            if out: break
        if out: break
    f, E, p, g, h, E2, D, M, q, k, E3 = out; assert graceful(f, E) and not graceful(h, E2) and graceful(k, E3)
    F, ax = fig(3, 14.5, 4.2, [1, 1.12, 1.25])
    line(ax[0], f, E, {0: ROOT}, {}, "A graceful line, a sorted gap", gaps=[(g, GREEN, "gap")])
    line(ax[1], h, E2, {0: ROOT, 50: GREEN}, {**{e: "#dc2626" for e in E2 if L(h, e) == D}, }, "Halfway: the leaf hangs one too short", f"length {D} twice, length {M} missing:\na one-band line", "#dc2626")
    line(ax[2], k, E3, {0: ROOT, 50: GREEN, 51: GREEN}, {(p, 50): GREEN, (q, 51): GREEN}, "Repaired by a second leaf", "graceful again", GREEN)
    save(F, "near_miss")

if __name__ == "__main__": run([bracket_rule, sorted_gap_insert, pair_rule, true_pair_, clean_set, sibling_lemma, port, spare, near_miss])
