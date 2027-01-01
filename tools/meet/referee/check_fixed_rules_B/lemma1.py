"""Lemma 1: build the tree written in the proof, step by step, for every pair of pairs (m <= 40);
for m <= 10 compare with all graceful trees (exceptions really are missing, nothing else is)."""
from itertools import combinations
from common import *

def staircase(L, stops, last):
    """staircase for the lengths L..last; stops = {length: left foot wanted at that length}"""
    E = []; x = 0
    for l in range(L, last - 1, -1):
        left = [k for k in stops if k <= l]
        if l < L and left and x < stops[max(left)]: x += 1
        E.append((x, x + l))
    for k, v in stops.items(): assert (v, v + k) in E
    return E

def build(m, P, Q):
    L = m - 1
    if P[1] - P[0] < Q[1] - Q[0]: P, Q = Q, P
    (a, b), (c, d) = P, Q; p = b - a; q = d - c
    if a <= c and d <= b:                                    # step 1
        return staircase(L, {p: a, q: c}, 1)
    if not c < a:                                            # step 2: mirror
        M_ = build(m, (L - b, L - a), (L - d, L - c))
        return None if M_ is None else [(L - y, L - x) for x, y in M_]
    assert d < b
    if d != a:                                               # step 3
        M = b - c
        E = [(c, b)]
        for x in range(1, M):
            n = c + x
            E.append((n, b) if x in (p, M - p) else (c, n))
        E += [(c, y) for y in range(b + 1, L + 1)]
        E += [(x, L) for x in range(c)]
        return E
    if c > 0:                                                # step 4
        E = staircase(L, {p + 1: c - 1}, p + 1)
        assert E[-1] == (c - 1, c + p)
        return E + [P, Q] + [(c, n) for n in range(c + 1, c + p) if n != a]
    if b == L: return None                                   # the exception {0,a},{a,L}
    if a >= 2:                                               # step 5
        return [(0, l) for l in range(1, L + 1) if l not in (1, p, b)] + [(1, b + 1), P, (p, p + 1)]
    z = L - 1 - p                                            # step 6
    E = [(0, l) for l in range(1, L + 1) if l not in (p, p + 1)] + [P]
    if z >= p: return E + [(p, 2 * p + 1)]
    if z >= 2:
        E.remove((0, z)); return E + [(z, L), (p - z, p)]
    assert z == 1
    return None

built = 0
for m in range(3, 41):
    for P, Q in combinations(pairs_of(m), 2):
        if P[1] - P[0] == Q[1] - Q[0]: continue
        T = build(m, P, Q)
        if exceptional(m, P, Q):
            # a mirrored or direct exception must not be built
            assert T is None, (m, P, Q, T)
        else:
            assert T is not None and graceful(T, m) and P in T and Q in T, (m, P, Q, T)
            built += 1
print("lemma1: construction right for every pair, m<=40;", built, "trees")
for m in range(3, 11):
    seen = set()
    for E in all_graceful(m):
        seen.update(combinations(sorted(E), 2))
    for P, Q in combinations(pairs_of(m), 2):
        if P[1] - P[0] != Q[1] - Q[0]:
            assert ((P, Q) not in seen) == exceptional(m, P, Q), (m, P, Q)
print("lemma1: exceptional list equals the missing pairs in all graceful trees, m<=10")
