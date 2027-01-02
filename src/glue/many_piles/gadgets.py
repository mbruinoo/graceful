#!/usr/bin/env python3
"""Local solutions ('gadgets') of notes/zero_many_piles.md. Everything is mod P and up to sign. Given: some nodes with known forms,
new nodes with unknown numbers, edges. Wanted: new numbers so that the lengths, up to sign, are exactly the listed numbers, with a
free parameter. Brute force over all ways to match lengths with numbers, with signs; exact linear algebra."""
import itertools, sys
from fractions import Fraction as F
def solve(known, new, edges, cover, base):
    """known: name->vector over base; new: names; edges: pairs; cover: names (known or new) to be covered. Yields (free names, sol)."""
    nb = len(base); nn = len(new); ix = {x: i for i, x in enumerate(new)}
    def form(x):                                   # vector: unknowns then base
        v = [F(0)]*(nn+nb)
        if x in ix: v[ix[x]] = F(1)
        else:
            for i, c in enumerate(known[x]): v[nn+i] = F(c)
        return v
    L = [[a-b for a, b in zip(form(x), form(y))] for x, y in edges]; C = [form(x) for x in cover]; seen = set()
    assert len(L) == len(C)
    for pi in itertools.permutations(range(len(C))):
        for sg in itertools.product((1, -1), repeat=len(C)):
            M = [[l-s*c for l, c in zip(L[i], C[pi[i]])] for i, s in enumerate(sg)]
            piv = []; r = 0
            for c in range(nn-1, -1, -1):          # first unknowns stay free
                k = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
                if k is None: continue
                M[r], M[k] = M[k], M[r]; p = M[r][c]; M[r] = [x/p for x in M[r]]
                for i in range(len(M)):
                    if i != r and M[i][c] != 0: q = M[i][c]; M[i] = [x-q*y for x, y in zip(M[i], M[r])]
                piv.append(c); r += 1
            if any(any(row[nn:]) for row in M[r:]): continue
            free = [c for c in range(nn) if c not in piv]; sol = {}
            for c in free: sol[new[c]] = tuple(F(int(c == f)) for f in free)+(F(0),)*nb
            for row, c in zip(M, piv): sol[new[c]] = tuple(-row[f] for f in free)+tuple(-x for x in row[nn:])
            key = tuple(sorted(sol.items()))
            if key in seen: continue
            seen.add(key)
            nums = [sol[x] for x in new]+[(F(0),)*len(free)+tuple(F(c) for c in v) for k, v in known.items() if k in cover]
            if any(not any(v) for v in nums): continue
            cl = {max(v, tuple(-x for x in v)) for v in nums}
            if len(cl) < len(nums): continue
            yield [new[c] for c in free], sol
def show(title, known, new, edges, cover, base, want=3, minfree=1):
    S = [s for s in solve(known, new, edges, cover, base) if len(s[0]) >= minfree]
    S.sort(key=lambda s: (-len(s[0]), max(c.denominator for v in s[1].values() for c in v), sum(abs(c) for v in s[1].values() for c in v)))
    print('%s: %d solutions' % (title, len(S)))
    for fr, sol in S[:want]:
        nm = fr+base
        print('    '+', '.join('%s = %s' % (x, ' '.join('%+s%s' % (c, n) for c, n in zip(sol[x], nm) if c)) for x in new))
    return S
G = {'g': (1, 0), 'k': (0, 1)}; B = ['g', 'k']
def check_table():
    """the table FORM of build.py: lengths = numbers up to sign, as forms in g, x, y; the numbers different up to sign and from g"""
    import build
    V = lambda a, b, c: L3((F(a), F(b), F(c)))
    class L3(tuple):
        def __add__(s, o): return L3(a+b for a, b in zip(s, o))
        def __sub__(s, o): return L3(a-b for a, b in zip(s, o))
        def __neg__(s): return L3(-a for a in s)
        def __rmul__(s, k): return L3(k*a for a in s)
    c = lambda v: max(v, L3(-a for a in v))
    T = {'11': [(0, 1), (0, 2)], '12': [(0, 1), (1, 2), (0, 3)], '222': [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6)], '1+1': [(0, 1), (1, 2), (2, 3)],
         '1+2': [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5)]}
    for k, f in build.FORM.items():
        v = [V(1, 0, 0)]+f(V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)); n = [c(x) for x in v]
        assert len(set(n)) == len(n) and sorted(n[1:]) == sorted(c(v[i]-v[j]) for i, j in T[k]) and all(any(x[1:]) for x in v[1:]), k
    print('table of', len(build.FORM), 'free solutions: each one checked as linear forms')
if __name__ == '__main__':
    check_table()
    ch = lambda g, x, u: [(g, x), (x, u)]
    show('one chain of 2 at g', G, ['x', 'u'], ch('g', 'x', 'u'), ['x', 'u'], B, 9, 0)
    show('two chains of 2 at g (fifths are among them)', G, ['x', 'u', 'y', 'w'], ch('g', 'x', 'u')+ch('g', 'y', 'w'), ['x', 'u', 'y', 'w'], B, 0, 0)
    show('arm: s1 = g with one branch b left over, s2 = s with one branch c left over, then p', G, ['b', 's', 'c'], [('g', 'b'), ('g', 's'), ('s', 'c')], ['g', 'b', 'c'], B, 6, 0)
