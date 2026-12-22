#!/usr/bin/env python3
"""Glossary pictures: candidates (README 28 to 32, src/w3, src/count, src/home, src/pdmine) and building.
Usage, from the top folder: python3 src/figs/glossary_candidates.py [picture ...]
Each picture is found by search from the definition, and the property it shows is asserted before drawing."""
from gloss_lib import *

def status(f, E):
    """leaf -> 'alone', partner of a true pair, or None"""
    out = {}
    for y in leaves(E):
        if alone(f, E, y): out[y] = "alone"; continue
        q = [z for z in leaves(E) if z != y and true_pair(f, E, y, z)]
        out[y] = q[0] if q else None
    return out
def leafcol(f, E, v=0):
    st = status(f, E); nc, ec = {}, {}
    for y, t in st.items():
        if y == v or t is None: continue
        c = GREEN if t == "alone" else AMBER; nc[y] = c; ec[(nbrs(E, y)[0], y)] = c
    return st, nc, ec
def kind(E, y, v=0):
    """the leaf y up to symmetries that keep v: the rooted tree with y marked"""
    def f(x, p): return ("*" if x == y else "") + "(" + "".join(sorted(f(z, x) for z in nbrs(E, x) if z != p)) + ")"
    return f(v, None)
def is_pd(f, E, v=0):
    st = status(f, E); ok = {}
    for y in leaves(E):
        if y != v: ok[kind(E, y, v)] = ok.get(kind(E, y, v), False) or st[y] is not None
    return all(ok.values())

def _pd(name, want):
    E = parse(name)
    for f in lines(E, {0: 0}):
        st = status(f, E)
        if is_pd(f, E) and all(st.values()) and sum(t != "alone" for t in st.values()) == want: return E, f
def pd():
    for name in ["(()()(()()))", "((()())(())())", "(()()(())(()()))", "(()()()(()()))", "(()(())(())(()()))", "(()(())((()())))", "(()()((()())))"]:
        E = parse(name)
        if max(deg(E, x) for x in nodes(E)) != deg(E, 0): continue
        r = _pd(name, 2)
        if r: break
    E, f = r; st, nc, ec = leafcol(f, E); assert is_pd(f, E)
    F, ax = fig(2, 10.5, 4.2, [1, 1.9]); tree(ax[0], E, f, {**nc, 0: ROOT}, ec, "The tree, root of largest degree")
    line(ax[1], f, E, {**nc, 0: ROOT}, ec, "A PD line: every leaf comes off", "green: comes off alone.  orange: the two come off as a true pair"); save(F, "pd")
def pd4():
    name = "((()()()())()()())"; E = parse(name); assert deg(E, 0) == 4 and max(deg(E, x) for x in nodes(E)) == 5
    for f in lines(E, {0: 0}):
        st = status(f, E)
        if is_pd(f, E) and all(st[y] for y in leaves(E)): break
    else: raise AssertionError
    st, nc, ec = leafcol(f, E)
    F, ax = fig(2, 11.5, 4.6, [1, 1.7]); tree(ax[0], E, f, {**nc, 0: ROOT}, ec, "Root with 4 neighbours, not the largest")
    line(ax[1], f, E, {**nc, 0: ROOT}, ec, "Still a PD line", "green: comes off alone" + (".  orange: a true pair" if AMBER in nc.values() else "")); save(F, "pd4")
def e():
    E = parse("((())(())(()()))"); ks = {}
    for y in leaves(E): ks.setdefault(kind(E, y), y)
    assert deg(E, 0) == 3 == max(deg(E, x) for x in nodes(E)) and len(ks) == 2
    F, ax = fig(3, 15, 4.3, [.8, 1.3, 1.3]); cs = [GREEN, AMBER]; ys = list(ks.values())
    tree(ax[0], E, None, {0: ROOT, ys[0]: GREEN, ys[1]: AMBER}, None, "Two kinds of leaf (green, orange)")
    for i, y in enumerate(ys):
        f = next(f for f in lines(E, {0: 0}) if alone(f, E, y))
        line(ax[1 + i], f, E, {0: ROOT, y: cs[i]}, {(nbrs(E, y)[0], y): cs[i]}, f"A line for the {['green','orange'][i]} leaf", "here it comes off alone")
    save(F, "e")
def hub3():
    E = parse("((()()())(()))"); w = next(x for x in nodes(E) if sum(deg(E, y) == 1 for y in nbrs(E, x)) == 3); own = [y for y in nbrs(E, w) if deg(E, y) == 1]
    for f in lines(E):
        pr = [c for c in itertools.combinations(own, 2) if clean(f, E, c)]
        if pr and not any(clean(f, E, [y]) for y in own): D = pr[0]; break
    else:
        for f in lines(E):
            s = [y for y in own if clean(f, E, [y])]
            if s: D = s[:1]; break
    assert clean(f, E, D); d = [L(f, (w, y)) for y in D]
    F, ax = fig(2, 10.5, 4.6, [1, 1.7]); nc = {w: BLUE, **{y: Y1 for y in own}, **{y: GREEN for y in D}}
    tree(ax[0], E, f, nc, None, "Blue node: 3 leaves of its own")
    line(ax[1], f, E, nc, {(w, y): GREEN for y in D}, "HUB3: among them a clean " + ("single" if len(D) == 1 else "pair") + " (green)", "every longer arc passes over the green " + ("leaf" if len(D) == 1 else "leaves") + ",\nevery shorter arc over none" if all(sum(over(f, e, f[y]) for y in D) in (0, len(D)) for e in E if L(f, e) not in range(min(d), max(d) + 1)) else ""); save(F, "hub3")
def ready0(f, E, p): return [s for s in ready_slots(f, E, p) if s]   # opening slot 0 would push the root off it
def r_star():
    E = parse("(((()()))(())())"); p = [y for y in nbrs(E, 0) if deg(E, y) == 1][0]; c = 0
    for f in lines(E, {0: 0}): c += 1; assert not ready0(f, E, p)
    w = next(x for x in nodes(E) if x and sum(deg(E, y) == 1 for y in nbrs(E, x)) == 2)
    # every other place except leaves of T' is served
    for q in nodes(E):
        if q and deg(E, q) > 1: assert any(ready0(f, E, q) for f in lines(E, {0: 0}))
    F, ax = fig(1, 5.6, 4.4); tree(ax[0], E, None, {0: ROOT, p: "#dc2626", w: BLUE}, None, "The exception R* leaves out",
        f"no new leaf can go on the red node:\nnone of the {c} lines with the root on 0 is ready there\n(red is itself a leaf, and the blue node has two leaves)"); save(F, "r_star")
def ready_share():
    E = parse("(()()(()))"); u = next(x for x in nbrs(E, 0) if deg(E, x) == 2); p = next(x for x in nbrs(E, u) if x)
    al = {}
    for f in lines(E, {0: 0}): al.setdefault(tuple(sorted(tuple(sorted((f[a], f[b]))) for a, b in E)), f)
    fs = sorted(al.values(), key=lambda f: not ready0(f, E, p)); assert len(fs) == 2; r = [bool(ready0(f, E, p)) for f in fs]; assert r == [True, False]
    F, ax = fig(3, 13, 3.6, [.8, 1, 1]); tree(ax[0], E, None, {0: ROOT, p: BLUE}, None, "New leaf wanted on blue")
    for a, f, t in zip(ax[1:], fs, ["Line 1: ready at blue", "Line 2: not ready"]): line(a, f, E, {0: ROOT, p: BLUE}, {}, t, "share of ready lines: 1 of 2" if t[5] == "1" else "")
    save(F, "ready_share")
def home():
    # all pictures (arc sets) of one rooted tree, joined when at most 2 arcs change place
    E = parse("(()(())(()()))"); al = {}
    for f in lines(E, {0: 0}): al.setdefault(frozenset(tuple(sorted((f[a], f[b]))) for a, b in E), f)
    K = list(al)
    def comps(j):
        left, out = set(K), []
        while left:
            st = [left.pop()]; c = set(st)
            while st:
                x = st.pop()
                for y in [y for y in left if len(x - y) <= j]: left.discard(y); c.add(y); st.append(y)
            out.append(c)
        return sorted(out, key=len, reverse=True)
    j = max(j for j in range(1, 6) if len(comps(j)) > 1); C = comps(j); n = len(K); assert len(C[0]) > n / 2
    F, ax = fig(1, 8, 4.6); a = ax[0]; a.axis("off"); a.set_aspect("equal"); import math
    pos = {}; m = len(C[0])
    for i, x in enumerate(sorted(C[0], key=sorted)): pos[x] = (2.6 * math.cos(6.283 * i / m), 2.0 * math.sin(6.283 * i / m))
    for i, x in enumerate(y for c in C[1:] for y in c): pos[x] = (4.4 + 1.1 * (i % 2), 1.2 - 1.1 * (i // 2))
    for x, y in itertools.combinations(K, 2):
        if len(x - y) <= j: a.plot([pos[x][0], pos[y][0]], [pos[x][1], pos[y][1]], color=GREY, lw=1.3, zorder=1)
    for x in K: node(a, *pos[x], "", G1 if x in C[0] else "white", 260)
    a.set_xlim(-3.2, 6.2); a.set_ylim(-3.4, 2.8); a.set_title(f"All {n} lines of one tree, root on 0. Each circle is a whole line", fontsize=11.5, color=INK)
    a.text(1.5, -2.5, f"joined: at most {j} arc{'s' * (j > 1)} change place.  Green: the largest piece, home ({m} lines)", ha="center", va="top", fontsize=10, color=INK); save(F, "home")
def alpha():
    for name in ["((())(()()))", "((())(()))"]:
        E = parse(name)
        for f in lines(E):
            t = throat(f, E)
            if t == 3: break
        else: continue
        break
    lo = {x: B1 if f[x] < t else Y1 for x in f}; assert all(lo[a] != lo[b] for a, b in E) and max(f[x] for x in f if lo[x] == B1) < min(f[x] for x in f if lo[x] == Y1)
    F, ax = fig(2, 10.5, 4.2, [1, 1.7]); tree(ax[0], E, f, lo, None, "Colour the nodes in turn, blue and yellow")
    line(ax[1], f, E, lo, {}, "All blue numbers are below all yellow ones", "so every arc crosses the same gap: the throat", gaps=[(t, GREEN, "")]); save(F, "alpha")
def chain():
    # a line that comes apart leaf by leaf; the four stages with 2, 4, 5, 6 nodes
    E = parse("(()(())(()))")
    def down(f, E):
        if len(f) == 2: return [(f, E, None)]
        for y in leaves(E):
            if y != 0 and alone(f, E, y):
                r = down(*remove(f, E, [y]))
                if r: return r + [(f, E, y)]
    for f in lines(E, {0: 0}):
        r = down(f, E)
        if r: break
    r = r[1:]; F, ax = fig(4, 17, 4.0, [.7, .9, 1.1, 1.3])
    for a, (g, H, y) in zip(ax, r[-4:]): assert graceful(g, H); line(a, g, H, {0: ROOT, y: GREEN}, {(nbrs(H, y)[0], y): GREEN}, f"{len(g)} nodes")
    save(F, "chain")
def last_leaf():
    # README 28: UL: a leaf on slot 0 from which every other leaf comes off
    for name in ["(((())(())))", "((()(())))", "(((())(()())))"]:
        E = parse(name); assert deg(E, 0) == 1
        for f in lines(E, {0: 0}):
            st = status(f, E)
            if all(st[y] for y in leaves(E) if y): break
        else: continue
        break
    st, nc, ec = leafcol(f, E); assert f[0] == 0 and deg(E, 0) == 1 and all(st[y] for y in leaves(E) if y); F, ax = fig(1, 7, 4.2); line(ax[0], f, E, {**nc, 0: Y1}, ec, "A leaf (yellow) on slot 0; every other leaf comes off",
        "green: alone" + (".  orange: as a true pair" if AMBER in nc.values() else "")); save(F, "ul")
def two_ended():
    # one node per step from the centre; each new arc the longest or the shortest left; unused slots in at most two blocks
    E = spider(2, 2, 2); N = len(E); P = parent_map(E, 0)
    def blocks(u): return sum(1 for s in range(N + 1) if s not in u and (s == 0 or s - 1 in u))
    def go(f, lo, hi, H):
        if len(f) == N + 1: return H
        for x in P:
            if x in f or P[x] not in f: continue
            for d in {lo, hi}:
                for s in (f[P[x]] - d, f[P[x]] + d):
                    if 0 <= s <= N and s not in f.values():
                        g = {**f, x: s}
                        if blocks(set(g.values())) > 2: continue
                        r = go(g, lo + (d == lo and lo != hi), hi - (d == hi), H + [(x, d)])
                        if r: return r
    H = go({0: 0}, 1, N, []); assert H and len(H) == N
    f = {0: 0}; fs = []
    # rebuild with positions
    def replay(f, H):
        if not H: return [f]
        x, d = H[0]
        for s in (f[P[x]] - d, f[P[x]] + d):
            if 0 <= s <= N and s not in f.values():
                r = replay({**f, x: s}, H[1:])
                if r: return [f] + r
    fs = replay(f, H); assert graceful(fs[-1], E); k = next((k for k in range(3, N) if any(d == min(set(range(1, N + 1)) - {q for _, q in H[:i]}) and d < 3 for i, (_, d) in enumerate(H[:k]))), 4)
    F, ax = fig(2, 11, 4.1)
    for a, g, t in ((ax[0], fs[k], f"After {k} steps"), (ax[1], fs[-1], "Finished")):
        e2 = [e for e in E if e[0] in g and e[1] in g]; used = {L(g, e) for e in e2}; left = [d for d in range(1, N + 1) if d not in used]
        line(a, g, e2, {0: ROOT}, {e: BLUE for e in e2}, t, "lengths used, in order: " + ", ".join(str(d) for _, d in H[:len(e2)]) + (f"\nleft: {', '.join(map(str, left))}: one block" if left else "\neach the longest or the shortest left"), top=N, h=N * .45 + .75)
        for s in range(N + 1):
            if s not in g.values(): node(a, s, 0, s, "white", ec=GREY, ls="--")
    save(F, "two_ended")
def block():
    for name in ["(()((())))", "((())((())))", "(()(()(())))", "((())(()(())))"]:
        E = parse(name)
        for f in lines(E, {0: 0}):
            for x in nodes(E):
                B = below(E, x)
                if x == 0 or not 3 <= len(B) <= 4 or 0 in B: continue
                sl = sorted(f[y] for y in B)
                if sl[-1] - sl[0] == len(B) - 1 and sl[-1] < len(f) - 1 and all((min(f[a], f[b]) < sl[0] and max(f[a], f[b]) > sl[-1]) for a, b in E if a not in B and b not in B): break
            else: continue
            break
        else: continue
        break
    B = set(B); assert all(min(f[a], f[b]) < sl[0] and max(f[a], f[b]) > sl[-1] for a, b in E if a not in B and b not in B) and {L(f, e) for e in E if set(e) <= B} | {L(f, next(e for e in E if len(set(e) & B) == 1))} == set(range(1, len(B) + 1))
    F, ax = fig(1, 7.5, 4.4); a = ax[0]; a.add_patch(FancyBboxPatch((sl[0] - .42, -.38), len(B) - .16, .76, boxstyle="round,pad=0.05,rounding_size=0.2", fc=G1, ec="none", zorder=.5))
    line(a, f, E, {0: ROOT}, {e: GREEN for e in E if set(e) & B}, "A block: a whole branch on neighbouring slots", f"every arc outside the branch passes over all of it;\nthe green arcs have the lengths 1 to {len(B)}"); save(F, "block")
if __name__ == "__main__": run([pd, pd4, e, hub3, r_star, ready_share, home, alpha, chain, last_leaf, two_ended, block])
