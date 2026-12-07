"""Referee EE: eventual-periodicity certificate for the spiral classification of (L,2,1).

Independent of mstar.py.  Every spiral deal (a,b,c) solves one of the 324 linear
systems of spiral21.cpp (sides x matching x sign of c-b) with a defect vector in
the box [-3,3] (low/high hole) or [-6,18] (core hole: 2h-m = kappa).  So
(a,b,c) = P m + Q for finitely many (P,Q).  For each (P,Q) and each residue class
rho of m modulo lcm(den,2) on which P m + Q is integral, we evaluate the deal test
SYMBOLICALLY, with every quantity an affine function s*m + t of m.  Each comparison
of two affine functions with different slopes records its crossing point; the
result returned is the one valid for all m beyond the crossing.  So the test
follows one fixed path for all m > B (B = largest crossing on the path), and the
status for all m > B in the class equals the status returned.

The deal test is the Spiral Lemma test (README section 13): shadows of the three
holes equal {a, b, e} with e = |c-b| < b, a, b, e distinct.

Output: the largest crossing point B over all candidates (alive or dead), the
alive candidates (= deal for all large m in their class), and a comparison of
the union of alive classes with the residue formula of Theorem W over a full
period.  With --concrete M0 M1 it also evaluates all candidates concretely for
m in [M0, M1] (using a concrete walk check) and compares with the formula.

Usage: python3 cert.py [--concrete M0 M1]
"""
import sys
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd

BREAK = [F(-10**9)]


class Aff:
    __slots__ = ("s", "t")

    def __init__(self, s, t=0):
        self.s = F(s); self.t = F(t)

    def __add__(self, o):
        o = o if isinstance(o, Aff) else Aff(0, o)
        return Aff(self.s + o.s, self.t + o.t)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, Aff) else Aff(0, o)
        return Aff(self.s - o.s, self.t - o.t)

    def __rsub__(self, o):
        return Aff(0, o) - self


def sign_inf(x):
    """sign of x(m) for all m beyond a recorded crossing point."""
    if x.s != 0:
        BREAK[0] = max(BREAK[0], -x.t / x.s)
        return 1 if x.s > 0 else -1
    return (x.t > 0) - (x.t < 0)


def lt(x, y):
    return sign_inf(y - x) > 0


def le(x, y):
    return sign_inf(y - x) >= 0


def eq(x, y):
    return sign_inf(y - x) == 0


def ssort(v):
    v = list(v)
    for i in range(len(v)):
        for j in range(len(v) - 1 - i):
            if lt(v[j + 1], v[j]):
                v[j], v[j + 1] = v[j + 1], v[j]
    return v


def status(a, b, c, m, nlo):
    """Symbolic Spiral-Lemma deal test.  m: Aff (s=1,t=0); nlo: Aff (size of Lo)."""
    one = Aff(0, 1)
    for h in (a, b, c):
        if lt(h, one) or lt(m, h):
            return False
    if eq(a, b) or eq(a, c) or eq(b, c):
        return False
    e = c - b if lt(b, c) else b - c
    if not lt(e, b):
        return False
    if eq(e, a):
        return False
    hs = ssort([a, b, c])
    sizeX = m - 2

    def xAt(i):                     # i-th element (0-based) of X = {0..m} minus holes
        x = i
        for h in hs:
            if le(h, x):
                x = x + 1
        return x
    maxLo, minHi = xAt(nlo - 1), xAt(nlo)
    nhi = sizeX - nlo
    sh = []
    for h in (a, b, c):
        if lt(h, maxLo):
            j = h - sum(1 for g in hs if lt(g, h))
            if lt(nhi, j):
                return False
            f = xAt(sizeX - j)
            sh.append(f - h)
        elif lt(minHi, h):
            j = m - h - sum(1 for g in hs if lt(h, g))
            f = xAt(j)
            sh.append(h - f)
        else:
            sh.append(h - maxLo)
    s1, s2 = ssort(sh), ssort([a, b, e])
    return all(eq(x, y) for x, y in zip(s1, s2))


def solve3(A, r):
    M = [[F(x) for x in row] + [F(y)] for row, y in zip(A, r)]
    n = 3
    for col in range(n):
        piv = next((i for i in range(col, n) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for i in range(n):
            if i != col and M[i][col] != 0:
                f = M[i][col] / M[col][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[col])]
    return [M[i][3] / M[i][i] for i in range(n)]


def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


def candidates():
    """All (P,Q) from the 324 systems and the defect box (same box as spiral21)."""
    out = set(); dets = set()
    for sides in product(range(3), repeat=3):
        for perm in permutations(range(3)):
            for eps in (-1, 1):
                lenrow = [(1, 0, 0), (0, 1, 0), (0, -eps, eps)]
                A = []; beta = []
                for i in range(3):
                    row = [0, 0, 0]
                    if sides[i] == 0:      # low:  m - 2h + delta = len
                        row[i] = -2; row = [row[k] - lenrow[perm[i]][k] for k in range(3)]; beta.append(-1)
                    elif sides[i] == 1:    # high: 2h - m + delta = len
                        row[i] = 2; row = [row[k] - lenrow[perm[i]][k] for k in range(3)]; beta.append(1)
                    else:                  # core: 2h - m = kappa
                        row[i] = 2; beta.append(1)
                    A.append(row)
                dt = det3(A)
                assert dt != 0, (sides, perm, eps)
                dets.add(abs(dt))
                P = solve3(A, beta)
                boxes = [range(-6, 19) if s == 2 else range(-3, 4) for s in sides]
                # rhs constant: low: -delta ; high: -delta ; core: +kappa
                cols = []
                for i in range(3):
                    e_i = [0, 0, 0]; e_i[i] = 1
                    cols.append(solve3(A, e_i))
                for dv in product(*boxes):
                    g = [(-dv[i] if sides[i] != 2 else dv[i]) for i in range(3)]
                    Q = tuple(sum(cols[i][k] * g[i] for i in range(3)) for k in range(3))
                    out.add((tuple(P), Q))
    return out, dets


def lcm(a, b):
    return a * b // gcd(a, b)


def classes(P, Q):
    D = 1
    for x in P + Q:
        D = lcm(D, x.denominator)
    D2 = lcm(D, 2)
    res = []
    for rho in range(D2):
        if all((p * rho + q).denominator == 1 for p, q in zip(P, Q)):
            res.append(rho)
    return D2, res


def predicted_fail_m(m):
    L = m - 3
    return (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8)
            and L % 13 not in (4, 9))


def concrete_shadow_deal(m, a, b, c):
    """Concrete check from the definition: spiral walk, all lengths once, decreasing."""
    if len({0, a, b, c}) < 4 or min(a, b, c) < 1 or max(a, b, c) > m:
        return False
    e = abs(c - b)
    if not e < b:
        return False
    H = {a, b, c}
    X = [x for x in range(m + 1) if x not in H]
    i, j, up, pos, prev = 1, len(X) - 1, True, 0, m + 1
    used = {a, b, e}
    if len(used) < 3:
        return False
    while i <= j:
        if up:
            nx = X[j]; j -= 1
        else:
            nx = X[i]; i += 1
        d = abs(nx - pos)
        if d >= prev or d in used:
            return False
        used.add(d); prev = d; pos = nx; up = not up
    return len(used) == m


if __name__ == "__main__":
    cands, dets = candidates()
    print("distinct (P,Q) candidates:", len(cands), " |det| values:", sorted(dets))
    Bmax = F(-10**9); alive = []; worst = None; maxmod = 1
    for P, Q in cands:
        D2, rhos = classes(P, Q)
        for rho in rhos:
            BREAK[0] = F(-10**9)
            m = Aff(1, 0)
            nlo = Aff(F(1, 2), -1) if rho % 2 == 0 else Aff(F(1, 2), F(-1, 2))
            a, b, c = (Aff(p, q) for p, q in zip(P, Q))
            st = status(a, b, c, m, nlo)
            if BREAK[0] > Bmax:
                Bmax = BREAK[0]; worst = (P, Q, rho, D2, st)
            if st:
                alive.append((P, Q, D2, rho, BREAK[0]))
                maxmod = lcm(maxmod, D2)
    print("largest crossing point B over all candidate classes: m >", float(Bmax))
    print("  attained by", worst)
    print("alive candidate classes:", len(alive), " distinct (P,Q):", len({(x[0], x[1]) for x in alive}))
    print("lcm of alive class moduli (in m):", maxmod)
    for P, Q, D2, rho, B in sorted(alive, key=lambda x: (x[2], x[3])):
        print("  P=%s Q=%s  m = %d (mod %d)  valid beyond m > %s" %
              ([str(x) for x in P], [str(x) for x in Q], rho, D2, float(B)))
    # union of alive classes vs formula, over one full period beyond Bmax
    PER = lcm(maxmod, 90090)
    start = int(Bmax) + 1
    bad = []
    for m in range(start, start + PER):
        covered = any(m % D2 == rho for _, _, D2, rho, _ in alive)
        if covered == predicted_fail_m(m):
            bad.append(m)
    print("period checked: m in [%d, %d), mismatches with Theorem W formula: %d" % (start, start + PER, len(bad)), bad[:10])
    if len(sys.argv) > 1 and sys.argv[1] == "--concrete":
        M0, M1 = int(sys.argv[2]), int(sys.argv[3])
        allc = []
        for P, Q in cands:
            den = 1
            for x in P + Q:
                den = lcm(den, x.denominator)
            allc.append((den, tuple(int(p * den) for p in P), tuple(int(q * den) for q in Q)))
        mism = []
        for mm in range(M0, M1 + 1):
            found = False
            seen = set()
            for den, Pn, Qn in allc:
                num = [p * mm + q for p, q in zip(Pn, Qn)]
                if any(x % den for x in num):
                    continue
                v = tuple(x // den for x in num)
                if v in seen or min(v) < 1 or max(v) > mm:
                    continue
                seen.add(v)
                if concrete_shadow_deal(mm, *v):
                    found = True; break
            if found == predicted_fail_m(mm) and mm - 3 >= 33:
                mism.append(mm)
        print("concrete m in [%d,%d]: mismatches (L>=33):" % (M0, M1), mism)
