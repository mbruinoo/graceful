#!/usr/bin/env python3
"""Expand an AP fat deal into an ordinary deal, and check deals from the definition.

A group of width k has legs indexed by the centred set C_k = {-(k-1)/2, ..., (k-1)/2}
(half-integers when k is even).  Its data per level j: number centre N_j, number step d_j,
label centre P_j, label step e_j, sign eps_j (P_j = P_{j-1} + eps_j N_j), with N_1 = P_1,
d_1 = e_1.  Leg i gets number N_j + d_j r_j(i) and lands on label P_j + e_j q_j(i), where
q_1 = r_1 = identity and, for (a, b, c) = (e_{j-1}, d_j, e_j):
   c = a + b : q_j = q,   r_j = eps q
   c = a - b : q_j = q,   r_j = -eps q
   c = b - a : q_j = -q,  r_j = -eps q
   a = b = c : q_j = delta(q), r_j = eps (delta(q) - q)      (k odd; delta of Theorem 13)
"""
from fractions import Fraction as F


def delta(x, t):
    return -x - t if x <= 0 else t + 1 - x


def expand(groups):
    """groups: list of (k, levels) with levels = [(N, d, P, e), ...] (N, P may be Fractions / halves).
    Returns list of legs, each a list of (number, label)."""
    legs = []
    for k, lev in groups:
        t = F(k - 1, 2)
        C = [-t + i for i in range(k)]
        for i in C:
            q = i
            N, d, P, e = lev[0]
            assert N == P and d == e
            leg = [(N + d * i, P + e * i)]
            for j in range(1, len(lev)):
                a = lev[j - 1][3]
                Nj, b, Pj, c = lev[j]
                if Pj == lev[j - 1][2] + Nj:
                    eps = 1
                elif Pj == lev[j - 1][2] - Nj:
                    eps = -1
                else:
                    raise ValueError("centre walk broken")
                if c == a + b:
                    qn, r = q, eps * q
                elif c == a - b:
                    qn, r = q, -eps * q
                elif c == b - a:
                    qn, r = -q, -eps * q
                elif a == b == c and k % 2 == 1:
                    qn = delta(q, t); r = eps * (qn - q)
                else:
                    raise ValueError("step triple not allowed")
                q = qn
                leg.append((Nj + b * r, Pj + c * q))
            legs.append([(int(x), int(y)) for x, y in leg])
    return legs


def check(legs, lo=1):
    """Valid deal on numbers and labels [lo, lo+m-1], centre 0, from the definition."""
    m = sum(len(l) for l in legs)
    nums = sorted(w for l in legs for w, _ in l)
    labs = sorted(x for l in legs for _, x in l)
    rng = list(range(lo, lo + m))
    if nums != rng:
        return "numbers wrong"
    if labs != rng:
        return "labels wrong"
    for l in legs:
        prev, pw = 0, None
        for i, (w, x) in enumerate(l):
            if abs(x - prev) != w:
                return "move length wrong"
            if i == 0 and x != w:
                return "first move not up"
            if pw is not None and w >= pw:
                return "numbers not decreasing"
            prev, pw = x, w
    return None
