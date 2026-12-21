# check.py: separate check, sharing no code with the C++ programs.  A line = frozenset of brackets (a, b), a < b, v on slot 0.
# 1. survival rule, nested rule and throat lemma on every graceful tree line (buildable or not) with 4 to MAXM dots.   2. further arguments j,b: F(j; 1, b), how many universal lines come by one move from a universal line.   usage: python3 check.py 8 2,6 3,6
import itertools, sys
from functools import lru_cache
M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
def nb(L):
    A = {}
    for a, b in L: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    return A
def out(L, S):
    f = lambda s: s - sum(q < s for q in S); n = len(L) + 1 - len(S); R = [(f(a), f(b)) for a, b in L if a not in S and b not in S]
    return frozenset(R) if sorted(b - a for a, b in R) == list(range(1, n)) else None
def leaves(L): return [x for x, q in nb(L).items() if len(q) == 1 and x]
@lru_cache(None)
def build(L):
    if len(L) == 1: return True
    return any(build(z) for z, _ in moves(L))
@lru_cache(None)
def moves(L):   # (smaller line, leaves taken out), class A, slot 0 kept
    lv = leaves(L); one = {y: out(L, (y,)) for y in lv}; R = [(z, (y,)) for y, z in one.items() if z]
    if len(L) > 2: R += [(z, p) for p in itertools.combinations(lv, 2) if not one[p[0]] and not one[p[1]] for z in [out(L, p)] if z]
    return R
def form(L, mark=None, c=0, p=None, A=None):
    A = A or nb(L); return ('*' if c == mark else '') + '(' + ''.join(sorted(form(L, mark, y, c, A) for y in A[c] if y != p)) + ')'
@lru_cache(None)
def univ(L):
    if len(L) == 1: return True
    A = nb(L); g = {y for z, S in moves(L) if build(z) for y in S}; need = {form(L, y) for y in leaves(L) if A[y] != [0]}; return need <= {form(L, y) for y in g}
def lines(m):    # every graceful tree line on m dots
    for c in itertools.product(*[range(m - d) for d in range(1, m)]):
        L = [(a, a + d) for d, a in enumerate(c, 1)]; r = list(range(m)); ok = True
        def f(x):
            while r[x] != x: x = r[x]
            return x
        for a, b in L:
            a, b = f(a), f(b)
            if a == b: ok = False; break
            r[a] = b
        if ok: yield frozenset(L)
over = lambda br, s: min(br) < s < max(br)
ns = nn = nt = bad = 0
for m in range(4, M + 1):
    for L in lines(m):
        A = nb(L); one = [y for y in leaves(L) if out(L, (y,))]; br = {y: (y, A[y][0]) for y in one}; ln = lambda y: abs(br[y][0] - br[y][1])
        for a, b in itertools.permutations(one, 2):
            if ln(a) > ln(b): nn += 1; bad += not (over(br[a], b) and not over(br[b], a))
        for y in one:      # L = z + y
            z = out(L, (y,)); f = lambda s: s - (s > y); w = A[y][0]
            for l in leaves(L):
                if l == y: continue
                b0 = (l, A[l][0]); ns += 1
                if out(z, (f(l),)): bad += (over(b0, y) != over((y, w), l)) != bool(out(L, (l,)))
            if abs(y - w) == 1:
                nt += 1; bad += not all(a < y - .5 * (y > w) + .5 * (y < w) < b for a, b in L if (a, b) != tuple(sorted((y, w))))
                for l in leaves(L):
                    if l != y and out(z, (f(l),)) and not out(L, (l,)): bad += 1
                for p in itertools.combinations([l for l in leaves(L) if l != y], 2):
                    if not out(z, (f(p[0]),)) and not out(z, (f(p[1]),)) and out(z, (f(p[0]), f(p[1]))) and not out(L, p): bad += 1
print('lines to', M, 'dots: survival cases', ns, ' nested pairs', nn, ' throat steps', nt, ' bad', bad)
def F(j, b):
    n = 1 + j + 1 + 1 + 1 + 1 + b; U = B = 0; came = []; rng = range(1, n)
    for c, a in itertools.permutations(rng, 2):
        for x in rng:
            if x in (c, a) or len({c, abs(a - c), abs(x - a)}) < 3: continue
            for h in rng:
                e = {c, abs(a - c), abs(x - a), abs(h - c)}
                if h in (c, a, x) or len(e) < 4: continue
                rest = [s for s in rng if s not in (c, a, x, h)]
                for sp in itertools.combinations([s for s in rest if s not in e], j):
                    if len(e | set(sp) | {abs(h - s) for s in rest if s not in sp}) != n - 1: continue
                    L = frozenset(tuple(sorted(p)) for p in [(0, c), (c, a), (a, x), (c, h)] + [(0, s) for s in sp] + [(h, s) for s in rest if s not in sp])
                    if build(L):
                        B += 1
                        if univ(L): U += 1; A = nb(L); came += [any(A[y] != [0] for y in S) for z, S in moves(L) if build(z) and univ(z)]
    print('F(%d;1,%d), %d dots: buildable lines' % (j, b, n), B, 'universal', U, 'universal steps', len(came), 'with a non-spare', sum(came), flush=True)
for a in sys.argv[2:]: F(*map(int, a.split(',')))
