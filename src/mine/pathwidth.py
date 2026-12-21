#!/usr/bin/env python3
"""pathwidth.py: stdin trees "0-1 1-2 ..", one per line -> "pathwidth<TAB>tree".   pathwidth.py sep K: the smallest trees of pathwidth 2..K.   pathwidth.py test: self-check by brute force.
Vertex separation = pathwidth (Kinnersley 1992); tree labelling after Ellis, Sudborough, Turner 1994: a k-critical dot has two child branches of value k."""
import sys, itertools, random
sys.setrecursionlimit(100000)
def pw(E):
    A = {}
    for a, b in E: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    def lab(u, p, cut):                       # (value, critical dot or None) of the branch at u, with the branches in cut removed
        L = [lab(y, u, cut) + (y,) for y in A[u] if y != p and y not in cut]
        if not L: return 0, None
        k = max(t[0] for t in L); M = [t for t in L if t[0] == k]
        if k == 0: return 1, None                      # a star
        if len(M) > 2: return k + 1, None
        if len(M) == 2: return (k + 1, None) if any(t[1] is not None for t in M) else (k, u)
        x = M[0][1]
        if x is None: return k, None
        if x == u: return k, x
        r = lab(u, p, cut | {x})
        return (k + 1, None) if r[0] >= k else (k, x)
    return lab(next(iter(A)), None, frozenset())[0]
def sep(k):
    E, n = [(0, 1)], 2
    for _ in range(k - 1): E, n = [e for c in range(3) for e in [(a + 1 + c * n, b + 1 + c * n) for a, b in E] + [(0, 1 + c * n)]], 3 * n + 1
    return E
def brute(E):
    n = len(E) + 1; N = [0] * n
    for a, b in E: N[a] |= 1 << b; N[b] |= 1 << a
    best = {0: 0}
    for S in range(1, 1 << n):
        w = sum(1 for v in range(n) if S >> v & 1 and N[v] & ~S)
        best[S] = max(w, min(best[S & ~(1 << v)] for v in range(n) if S >> v & 1))
    return best[(1 << n) - 1]
if __name__ == '__main__':
    if sys.argv[1:2] == ['sep']:
        for k in range(2, int(sys.argv[2]) + 1): print(' '.join('%d-%d' % e for e in sep(k)))
    elif sys.argv[1:2] == ['test']:
        R = random.Random(1); bad = 0; c = {}
        for i in range(150):
            n = R.randint(2, 12); E = [(R.randrange(max(0, j - R.choice((2, 4, 12))), j), j) for j in range(1, n)]; a, b = pw(E), brute(E); bad += a != b; c[b] = c.get(b, 0) + 1
        print('150 random trees of 2 to 12 dots, wrong:', bad, 'values', c, '| smallest trees:', [(len(sep(k)) + 1, pw(sep(k))) for k in range(1, 8)])
    else:
        for l in sys.stdin:
            if l.strip(): print(pw([tuple(map(int, e.split('-'))) for e in l.split()]), l.strip(), sep='\t')
