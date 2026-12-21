# tightA.py: referee A. The lines of section 3 for F(2; 1, b): static claims for all b up to BMAX by the bracket rule T1 (own code),
# trueness of the B-pair, and the chains down.   usage: python3 tightA.py BMAX [DOWN]
import sys, itertools
sys.setrecursionlimit(100000)
def line(b):
    n = b + 7; h = n // 2
    P = dict([(2*h, 0), (2*h-1, 0), (2*h-4, 0), (2*h-2, 2*h), (2, 2*h), (h, 2)]) if n % 2 else dict([(2*h-2, 0), (2*h-1, 0), (2*h-4, 0), (2*h-3, 2*h-2), (1, 2*h-2), (h-1, 1)])
    B = 2*h-2 if n % 2 else 2*h-3
    if len(P) < 6: return None
    for s in range(1, n): P.setdefault(s, B)
    return n, P, (h if n % 2 else h-1), ((3, h+1) if n % 2 else (2, h)), B
def ok(n, P): return sorted(abs(s-p) for s, p in P.items()) == list(range(1, n))
def cut(n, P, S):
    if any(p in S for s, p in P.items() if s not in S): return None
    f = lambda s: s - sum(q < s for q in S)
    return n - len(S), {f(s): f(p) for s, p in P.items() if s not in S}
if __name__ == '__main__':
    N = int(sys.argv[1]); bad = []
    for b in range(1, N+1):
        L = line(b)
        if L is None: bad.append((b, 'does not fit')); continue
        n, P, x, pr, B = L
        if not ok(n, P): bad.append((b, 'not graceful')); continue
        c = cut(n, P, (x,)); g1 = c and ok(*c); g2 = all(P.get(s) == B for s in pr) and ok(*cut(n, P, pr)); tr = not any(P.get(s) == B and ok(*cut(n, P, (s,))) for s in pr)
        if not (g1 and g2 and tr): bad.append((b, 'x alone', g1, 'pair', g2, 'true pair', tr))
    print('checked b = 1 ..', N, 'exceptions:', bad)
    # the way down, all b: L - x and (L - pair) - x are the caterpillar lines K(n) (b even) or J(n) (b odd); each is graceful, and K(n) - slot 3 = K(n-1), J(n) - slot 2 = J(n-1)
    def KJ(n, even):
        P = {n-1: 0, n-2: 0, n-5: 0, 2: n-1, n-3: n-1} if even else {n-2: 0, n-1: 0, n-4: 0, 1: n-2, n-3: n-2}
        for s in range(1, n): P.setdefault(s, n-3)
        return n, P
    for n in range(9, N+8): assert ok(*KJ(n, 1)) and cut(*KJ(n, 1), (3,)) == KJ(n-1, 1)
    for n in range(7, N+8): assert ok(*KJ(n, 0)) and cut(*KJ(n, 0), (2,)) == KJ(n-1, 0)
    for n0, e, words in ((8, 1, [(3,), (1, 2), (1, 3), (1,)]), (6, 0, [(2,), (1,), (1,), (1,)])):
        c = KJ(n0, e); assert ok(*c)
        for S in words: assert all(s not in c[1].values() for s in S); c = cut(*c, S); assert ok(*c)
        assert c[0] == 2
    for b in [3] + list(range(5, N+1)):
        n, P, x, pr, B = line(b); e = n % 2; assert cut(n, P, (x,)) == KJ(n-1, e)
        m, Q = cut(n, P, pr); y = x - 1; assert Q[y] == (2 if e else 1) and cut(m, Q, (y,)) == KJ(m-1, e)
    print('way down to one edge by K(n), J(n): b = 3 and 5 ..', N, 'all identities hold')
