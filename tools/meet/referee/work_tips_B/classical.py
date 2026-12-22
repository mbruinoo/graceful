# classical.py one | two a | leg a top : (1) every tree of section 3 built with the gluing lemma of Huang, Kotzig and Rosa (1982) alone, v wherever it lands;
# (3) 'leg a top': paths: least number m for which leg a - v - path of m nodes has v on 0, a gap under all arcs, q beside it (then all larger m), and the same with a good tip.
from core import *
import sys, random
from collections import Counter
sys.setrecursionlimit(10000)
def pathlab(a, m, want):                 # path: end of leg a ... v ... q ; v on 0 ; want(E, s, q) decides
    n = a+m+1; seq = [('m', i) for i in range(1, m+1)]+[('a', i) for i in range(1, a+1)]; res = []
    odd = lambda u: u[1] % 2
    c = 1+sum(1-odd(u) for u in seq); s = {0: 0}; E = [((0 if i == 1 else (k, i-1)), (k, i)) for k, i in seq]; used = {0}; L = set()
    def go(j):
        if j == len(seq): return want(E, s, ('m', m))
        u = seq[j]; p = E[j][0]
        for x in (range(c, n) if odd(u) else range(1, c)):
            d = abs(x-s[p])
            if x in used or d in L: continue
            used.add(x); L.add(d); s[u] = x
            if go(j+1): return True
            used.discard(x); L.discard(d); del s[u]
        return False
    return (E, dict(s)) if go(0) else None
def tip_ok(E, s, q, a):
    y = ('a', a); c = cut(E, s); return alone_rule(E, s, y) and not (s[q] < s[y] < c or c <= s[y] < s[q])
if __name__ == '__main__':
    if sys.argv[1] == 'leg':
        a = int(sys.argv[2]); top = int(sys.argv[3])
        z = [m for m in range(1, top-a) if pathlab(a, m, lambda E, s, q: depth(E, s, q) == 0)]
        w = [m for m in range(1, top-a) if pathlab(a, m, lambda E, s, q: depth(E, s, q) == 0 and tip_ok(E, s, q, a))]
        print('leg', a, 'm to', top-a-1, ': v on 0 and q beside the gap for m in', z, '; with the good tip too:', w); sys.exit()
    memo = {}
    if sys.argv[1] == 'two':
        # two bare legs a, b on v: path a-v-b with v on 0 (alpha), turned so that v is beside the gap; then the path to q grown there one node at a time; leaves: see below
        bad = N = 0; rnd = random.Random(3)
        def two(a, b, m, L, K):
            s = memo.setdefault((a, b), 0) or memo.__setitem__((a, b), pathlab(a, b, lambda E, s, q: True)) or memo[a, b]
            if s is None: return None
            E, s = s; c = cut(E, s); n = len(s); s = {u: (c-1-x if x < c else n-1-(x-c)) for u, x in s.items()}            # v = 0 goes to c-1
            # glue in the caterpillar "v with L leaves, path of m nodes to q", v on its 0, q beside its gap: zigzag 0, m, 1, m-1, ... and the leaves on m+1..m+L
            F = []; pos = {0: 0}; lo, hi = 1, m; p = 0
            for i in range(1, m+1):
                x = hi if i % 2 else lo; hi -= i % 2; lo += 1-i % 2; u = ('q', i); pos[u] = x; F.append((p, u)); p = u
            for j in range(L): pos[('L', j)] = m+1+j; F.append((0, ('L', j)))
            M = m+L; s = {u: x+(M if x >= c else 0) for u, x in s.items()}; base = s[0]
            for u, x in pos.items(): s[u] = base+x
            E = E+F; q = p; assert graceful(E, s) and cut(E, s) and depth(E, s, q) == 0
            E, s, _w = fill(E, s, q, nest(K, 0)); return E, s, q
        for a in range(int(sys.argv[2]), int(sys.argv[2])+1):
            for b in range(2, a+1):
                for m in list(range(1, 15))+[60]:
                    for L in (1, 2, 7):
                        for K in (1, 2, 3, 10, 77):
                            r = two(a, b, m, L, K)
                            if r is None: assert (a, b) == (2, 2); continue
                            E, s, q = r; d = Counter(x for e in E for x in e); N += 1; bad += not (graceful(E, s) and d[0] == 3+L and d[q] == K+1)
        print('two bare legs a =', a, '>= b >= 2 on v, all but (2,2), by gluing only:', N, 'trees, wrong', bad)
    if sys.argv[1] == 'one':
        bad = N = 0
        for a in range(1, 12):               # one bare leg: the rest is a caterpillar with q at an end of its spine -> 0 -> turned to sit beside the gap (Rosa 1967)
            for m in range(1, 12):
                for L in (1, 2, 5):
                    for K in (1, 2, 9, 50):
                        E = []; sp = [('q', m-i) for i in range(m)]+[0]+[('a', i) for i in range(1, a+1)]      # spine from q
                        E = list(zip(sp, sp[1:])); lo, hi, s = 0, a+m+L, {}; side = 0
                        for u in sp:
                            if side == 0: s[u] = lo; lo += 1
                            else: s[u] = hi; hi -= 1
                            if u == 0:
                                for j in range(L):
                                    w = ('L', j); E.append((0, w))
                                    if side == 0: s[w] = hi; hi -= 1
                                    else: s[w] = lo; lo += 1
                            side ^= 1
                        q = sp[0]; c = cut(E, s); n = len(s); s = {u: (c-1-x if x < c else n-1-(x-c)) for u, x in s.items()}
                        assert graceful(E, s) and depth(E, s, q) == 0
                        E, s, _w = fill(E, s, q, nest(K, 0)); N += 1; bad += not graceful(E, s)
        print('one bare leg, by gluing only:', N, 'trees, wrong', bad)
