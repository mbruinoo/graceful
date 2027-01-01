"""Checks the bookkeeping of the proof on real trees: for a shift and a length d, goes through all numberings,
(1) sum of f = avoid(T) - avoid(T') counted twice; (2) the reversal sends every 'minus' numbering with a harmless junction to a 'plus' one;
(3) no plus numbering is hit more often than the proof says (2 if x and y both inside their paths, 1 if one is at an end), after the x,y swap rule.
python3 bijection.py n [every k-th shift]"""
import sys, os
from itertools import permutations
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
def run(g, x, y, d):
    n = len(g)
    dist = {x: None}; st = [x]
    for v in st:
        for w in g[v]:
            if w not in dist: dist[w] = v; st.append(w)
    P = [y]
    while P[-1] != x: P.append(dist[P[-1]])
    U = {w for w in g[x] if w not in P}; V = {w for w in g[y] if w not in P}
    Pe = {frozenset(e) for e in zip(P, P[1:])}
    rest = {frozenset((a, b)) for a in range(n) for b in g[a] if x not in (a, b) and y not in (a, b)}
    comp = [list(range(r, n, d)) for r in range(d)]
    where = {p: (c, i) for c, C in enumerate(comp) for i, p in enumerate(C)}
    nb = [[q for q in (p - d, p + d) if 0 <= q < n] for p in range(n)]
    def ok(at, E): return all(frozenset((at[p], at[p + d])) not in E for p in range(n - d))
    def f(at, px, py):
        X = {at[q] for q in nb[px]}; Y = {at[q] for q in nb[py]}
        return -(bool(X & U) - bool(Y & U)) * (bool(X & V) - bool(Y & V))
    tot = 0; hits = Counter(); T = Ts = 0; loss = plus = minus = 0
    allE = {frozenset((a, b)) for a in range(n) for b in g[a]}
    shE = {e for e in allE if not (y in e and (set(e) & V))} | {frozenset((x, v)) for v in V}
    for at in permutations(range(n)):
        T += ok(at, allE); Ts += ok(at, shE)
        if not (ok(at, rest) and ok(at, Pe)): continue
        px, py = at.index(x), at.index(y); s = f(at, px, py); tot += s
        plus += s > 0; minus += s < 0
        if s >= 0: continue
        (c1, i), (c2, j) = where[px], where[py]
        if c1 == c2:                                                        # same path: reverse everything between x and y
            a, b = sorted((i, j)); C = comp[c1]; new = list(at); seg = [at[C[k]] for k in range(a + 1, b)][::-1]
            for k, w in zip(range(a + 1, b), seg): new[C[k]] = w
            imgs = [tuple(new)]; need = None
        else:
            A, B = comp[c1], comp[c2]; imgs = []
            tx = [t for t in (A[:i][::-1], A[i + 1:]) if t]; ty = [t for t in (B[:j][::-1], B[j + 1:]) if t]
            for X in tx:
                for Y in ty:
                    if frozenset((at[X[-1]], at[Y[-1]])) in rest: continue
                    slots = X + Y[::-1]; new = list(at)
                    for p, w in zip(slots, [at[p] for p in slots][::-1]): new[p] = w
                    imgs.append(tuple(new))
            v = len(imgs); need = len(tx) * len(ty) // 2
            assert v >= 1 or len(tx) * len(ty) == 2
            loss += max(0, need - v) / need
        for im in imgs:
            if not ok(im, Pe):
                im = tuple(y if w == x else x if w == y else w for w in im)
            assert ok(im, rest) and ok(im, Pe) and f(im, im.index(x), im.index(y)) == 1
            hits[im] += 1
    for im, h in hits.items():
        (c1, i), (c2, j) = where[im.index(x)], where[im.index(y)]
        inner = 0 < i < len(comp[c1]) - 1 and 0 < j < len(comp[c2]) - 1
        assert h <= (2 if c1 != c2 and inner else 1), (im, h)
    assert tot == 2 * (T - Ts), (tot, T, Ts)
    assert plus >= minus - loss
    return T - Ts, plus, minus, loss
if __name__ == "__main__":
    from check12 import shifts
    n = int(sys.argv[1]); every = int(sys.argv[2]) if len(sys.argv) > 2 else 1; k = c = 0; L = 0
    seen = set()
    for s in all_trees(n)[n]:
        for x, y, h in shifts(tree(s)):
            t = canon(h)
            if t == s or (s, t) in seen: continue
            seen.add((s, t)); k += 1
            if k % every: continue
            for d in range(1, n):
                r = run(tree(s), x, y, d); L += r[3]; c += 1
    print("n=%d: %d (shift, length) cases, every step of the bookkeeping holds; total loss used %.1f" % (n, c, L))
