"""Theorem B: (i) every hand step for the left-over sizes and step 2; (ii) listing of all rules, small m."""
from itertools import combinations
from common import *

def length(P): return P[1] - P[0]

# step 2: exceptional links form disjoint paths; the only 3-set with two classes and all cross links
for m in range(6, 41):
    L = m - 1; V = pairs_of(m)
    nb = {P: set() for P in V}
    for P, Q in combinations(V, 2):
        if length(P) != length(Q) and exceptional(m, P, Q): nb[P].add(Q); nb[Q].add(P)
    assert max(len(s) for s in nb.values()) == 2
    chain = [(1, L), (0, 1), (1, L - 1), (L - 1, L), (0, L - 1)]
    assert all(b in nb[a] for a, b in zip(chain, chain[1:]))
    assert sum(len(s) for s in nb.values()) // 2 == 4 + sum(1 for e in range(2, L - 1) if 2 * e != L)
    mixed = set()
    for mid in V:
        for x, y in combinations(nb[mid], 2):
            if length(x) == length(y): mixed.add(frozenset((mid, x, y)))
    assert mixed == {frozenset([(0, 1), (1, L - 1), (L - 1, L)])}
print("step 2 graph: disjoint paths, one mixed triple, m=6..40")

# s = 0: the two staircases
for m in range(4, 41):
    L = m - 1
    S1 = [(0, L), (0, L - 1)] + [(1, 1 + l) for l in range(L - 2, 0, -1)]
    S2 = sorted((L - b, L - a) for a, b in S1)
    assert graceful(S1, m) and graceful(S2, m)
    assert [e for e in S1 if e[0] == 0 and length(e) < L] == [(0, L - 1)]
    assert all(b < L for a, b in S1 if (a, b) != (0, L))
    assert [e for e in S2 if e[1] == L and length(e) < L] == [(1, L)]
    assert all(a > 0 for a, b in S2 if (a, b) != (0, L))
print("s=0 staircases, m=4..40")

# left-over sizes: distance counts R and the witnesses
for m, s in [(6, 1), (7, 1), (9, 2)]:
    N = m + s
    for miss in combinations(range(N), s):
        A = [y for y in range(N) if y not in miss]
        R = {d: sum(1 for y in A if y + d in A) for d in range(1, s + 3)}
        for d in R: assert R[d] >= m - s - d
        assert R[1] >= 4
        if s == 2: assert R[2] >= 4 and R[3] >= 4
        if (m, s) == (7, 1): assert R[2] >= 4
for m, phi, P, Q in [(6, [1, 0, 3, 4, 5, 6], (1, 2), (0, 3)), (7, [1, 0, 3, 4, 5, 6, 7], (1, 2), (0, 3)),
                     (9, [2, 1, 0, 5, 6, 7, 8, 9, 10], (2, 3), (0, 5))]:
    new = lambda e: abs(phi[e[0]] - phi[e[1]])
    assert len(set(phi)) == m and new(P) == new(Q) and length(P) != length(Q) and not exceptional(m, P, Q)
print("left-over sizes: counts and witnesses")

# middle gap at the wall
for m in range(3, 41):
    s = (m - 1) // 2; t = m // 2
    phi = [x if x < t else x + s for x in range(m)]
    new = lambda e: abs(phi[e[0]] - phi[e[1]])
    for P, Q in combinations(pairs_of(m), 2):
        if length(P) != length(Q) and not exceptional(m, P, Q):
            # not a proof for trees, but no two compatible edges that cross/do not cross collide
            if (P[0] < t <= P[1]) != (Q[0] < t <= Q[1]): assert new(P) != new(Q)
print("middle gap: crossing and non-crossing edges never collide, m<=40")

def rules(m, s):
    """all phi keeping lengths different in every graceful tree; compatibility from all trees (m<=10)
    or from Lemma 1 (checked in lemma1.py)"""
    V = pairs_of(m); N = m + s
    if m <= 10:
        comp = set()
        for E in all_graceful(m):
            comp.update(combinations(sorted(E), 2))
        ok = lambda P, Q: tuple(sorted((P, Q))) in comp
    else:
        ok = lambda P, Q: length(P) != length(Q) and not exceptional(m, P, Q)
    clash = {(P, Q) for P in V for Q in V if P != Q and ok(P, Q)}
    phi = []; byl = [[] for _ in range(N)]; out = []
    def rec(x):
        if x == m:
            out.append(tuple(phi)); return
        for v in range(N):
            if v in phi: continue
            added = []; good = True
            for y in range(x):
                l = abs(v - phi[y])
                if any((Q, (y, x)) in clash for Q in byl[l]): good = False; break
                byl[l].append((y, x)); added.append(l)
            if good:
                phi.append(v); rec(x + 1); phi.pop()
            for l in added: byl[l].pop()
    rec(0)
    return out

import sys
M = int(sys.argv[1]) if len(sys.argv) > 1 else 12
for m in range(3, M + 1):
    for s in range((m - 1) // 2 + 1):
        N = m + s
        want = {tuple(c + x for x in range(m)) for c in range(s + 1)} | {tuple(c - x for x in range(m)) for c in range(m - 1, N)}
        got = set(rules(m, s))
        assert want <= got
        if s < (m - 1) // 2 or s == 0: assert got == want, (m, s, len(got - want))
        else: assert got != want, (m, s)
    print("m", m, "rules: only shifts and mirrors for s <", (m - 1) // 2, "; others at it", flush=True)
