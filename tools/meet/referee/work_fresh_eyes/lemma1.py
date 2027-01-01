"""Lemma 1: the written construction, step by step, for every pair, every m up to a bound."""
import sys, collections
from common import is_graceful

def stairs(L, marks, stop_len=1):
    """staircase [0,L] shrinking through the intervals in marks; edges of lengths L..stop_len"""
    x, y = 0, L; E = [(x, y)]
    targets = list(marks)
    while y - x > stop_len:
        while targets and targets[0] == (x, y): targets.pop(0)
        if targets:
            a, b = targets[0]
            if x < a: x += 1
            else: assert y > b; y -= 1
        else:
            x += 1
        E.append((x, y))
    return E

def construct(L, P, Q):
    (a, b), (c, d) = P, Q
    p, q = b - a, d - c
    assert q < p
    if a <= c and d <= b:
        return "1", stairs(L, [(a, b), (c, d)])
    mirrored = False
    if not c < a:
        a, b, c, d = L - b, L - a, L - d, L - c; mirrored = True
    assert c < a and d < b
    step, E = None, None
    if d != a:
        M = b - c; E = [(c, b)]
        for x in range(1, M):
            E.append((c + x, b) if x in (p, M - p) and x == p else (c + x, c))
        # "c + p is joined to b instead, as is c + (M - p) = a"
        E = [(c, b)] + [((c + x, b) if x in (p, M - p) else (c + x, c)) for x in range(1, M)]
        E += [(i, c) for i in range(b + 1, L + 1)] + [(i, L) for i in range(c)]
        step = "3"
    elif c > 0:
        E = stairs(L, [(c - 1, c + p)], p + 1)
        assert E[-1] == (c - 1, c + p)
        E += [(a, b), (c, a)] + [(x, c) for x in range(c + 1, c + p) if x != a]
        step = "4"
    elif b == L:
        return "exc", None
    elif a >= 2:
        E = [(0, l) for l in range(1, L + 1) if l not in (1, p, b)] + [(1, b + 1), (a, b), (p, p + 1)]
        step = "5"
    else:
        E = [(0, l) for l in range(1, L + 1) if l not in (p, p + 1)] + [(1, p + 1)]
        z = L - 1 - p
        if z >= p: E.append((p, 2 * p + 1)); step = "6a"
        elif z >= 2:
            E.remove((0, z)); E += [(z, L), (p - z, p)]; step = "6b"
        else:
            return "exc", None
    if mirrored: E = [(L - x, L - y) for x, y in E]
    return step + ("m" if mirrored else ""), E

def exceptional(L, P, Q):
    S = {P, Q}
    if any(S == {(0, e), (e, L)} for e in range(1, L)): return True
    return S == {(0, 1), (1, L - 1)} or S == {(1, L - 1), (L - 1, L)}

N = int(sys.argv[1])
first = {}; total = 0
for m in range(2, N + 1):
    L = m - 1
    pairs = [(a, b) for a in range(m) for b in range(a + 1, m)]
    for P in pairs:
        for Q in pairs:
            if Q[1] - Q[0] >= P[1] - P[0]: continue
            step, E = construct(L, P, Q)
            if step == "exc":
                assert exceptional(L, P, Q), (m, P, Q); continue
            assert not exceptional(L, P, Q), (m, P, Q)
            E = [tuple(sorted(e)) for e in E]
            assert P in E and Q in E and is_graceful(E, list(range(m))), (m, P, Q, step, E)
            first.setdefault(step.rstrip("m"), (m, P, Q)); total += 1
print("all pairs built to m =", N, "cases", total)
print("smallest m each step occurs:", first)
