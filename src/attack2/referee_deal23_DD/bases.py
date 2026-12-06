"""Base placements. Families typed in coord_allj.py / coord_m1.py (repo, allowed) are copied by exec
of their `fam` source; Theorem 20.3 formulas for J=3,6 typed here from README."""
import re, os
R = '/home/user/graceful/src/attack2/explore/'
def _load(path, stop):
    src = open(path).read()
    src = src[:src.index(stop)]
    ns = {}
    exec(src, ns)
    return ns
_A = _load(R + 'allJ/coord_allj.py', 'def ok(')
_M = _load(R + 'm1hook/coord_m1.py', 'def ok(')
def thm203(J, M):
    if J == 3:
        m = 3*M+6
        return [(m, 2, [7+3*t for t in range(M)]),
                (m-1, 4, [5+3*t for t in range(M)]),
                (m-3, 3, [1] + [6+3*t for t in range(M-1)])]
    if J == 6:
        m = 6*M+12; r = range(1, M+1)
        return [(m, 5, [1]+[9+6*t for t in range(1, M)]),
                (m-1, 7, [7+6*t for t in r]),
                (m-2, 8, [4+6*t for t in r]),
                (m-3, 4, [5+6*t for t in r]),
                (m-4, 9, [6]+[8+6*t for t in range(1, M)]),
                (m-6, 3, [2]+[6+6*t for t in range(1, M)])]
def base(J, M):
    """centre-0 growth placement of S(J,2,M) of the type used in the report; None if the README has none."""
    if J == 3 or J == 6: return thm203(J, M)
    if J % 4 in (0, 1): return _A['stems'](J, M)
    if M >= 2: return _A['stems'](J, M)           # Theorem 20.7 hooked
    e, f = _M['fam'](J)                            # Lemma 20.10 / Thm 20.11, M=1
    return [(J + e[h], h, [f[h]]) for h in sorted(e)]
def seams(stems):
    """all seams (p,tau) with every hub <= p ; returns list of (p,tau,offset,q)"""
    J = len(stems)
    edges = []
    for mid, hub, lv in stems:
        edges += [(0, mid), (mid, hub)] + [(hub, l) for l in lv]
    m = len(edges)
    maxhub = max(h for _, h, _ in stems)
    out = []
    for p in range(maxhub, m + 1):
        inner = sorted(abs(a-b) for a, b in edges if max(a, b) <= p)
        tau = len(inner)
        if inner == list(range(1, tau + 1)):
            q = sum(1 for mid, _, _ in stems if mid <= p)
            out.append((p, tau, p - tau, q))
    return out
def shifts(stems, p, tau):
    c = p - tau
    return sorted(h - c for _, h, _ in stems)
