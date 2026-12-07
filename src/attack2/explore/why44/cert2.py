"""Independent re-implementation of the spiral-classification certificate for (L,2,1).

Written for PROOF.md section 3, independently of referee EE's cert.py (no code shared).
Differences from cert.py:
  * candidates come from the TIGHT defect box proved in PROOF.md Lemma 3.1
    (low delta in [-1,3], high delta in [-2,2], core kappa = 2h-m in [-2,3]),
    solved by Cramer's rule with integer adjugates;
  * sides and facing labels are computed from counting formulas
    (h low  <=> h - #(holes<h) < |Lo|;  facing label of a low hole = m+1-j-c with
     c = #(holes > it), found as the unique self-consistent c in 0..3; similarly
     for high and core holes), not by indexing X.
Every comparison of two affine functions of m is decided "for all large m" and its
crossing point recorded.  For each candidate (P,Q) and each residue class of m
(mod lcm(denominators,2)) on which P m + Q is integral, the test therefore has one
outcome for every m in the class beyond the largest recorded crossing B.

Output: number of candidates, largest B, the alive (P,Q) and classes, and the
comparison of the union of alive classes with the Theorem W formula over one full
period beyond B.  With --concrete M0 M1: for every m in [M0,M1] and every candidate
integral at m, run a from-the-definition check (spiral walk, all lengths once) and
compare "some candidate is a deal" with the formula.

Usage: python3 -B cert2.py [--concrete M0 M1]
"""
import sys
from fractions import Fraction as Fr
from itertools import permutations, product
from math import gcd

CROSS = [None]


class A:
    """affine function s*m + t of m"""
    __slots__ = ("s", "t")

    def __init__(self, s, t):
        self.s, self.t = Fr(s), Fr(t)

    def __add__(self, o):
        if not isinstance(o, A):
            o = A(0, o)
        return A(self.s + o.s, self.t + o.t)

    def __sub__(self, o):
        if not isinstance(o, A):
            o = A(0, o)
        return A(self.s - o.s, self.t - o.t)

    def neg(self):
        return A(-self.s, -self.t)


def sgn(x):
    """sign of x(m) for every m beyond the recorded crossing point"""
    if x.s != 0:
        r = -x.t / x.s
        if CROSS[0] is None or r > CROSS[0]:
            CROSS[0] = r
        return 1 if x.s > 0 else -1
    return (x.t > 0) - (x.t < 0)


def cmp(x, y):
    return sgn(x - y)


def test(a, b, c, m, nlo):
    """Is (a,b,c) (holes: leaf a, 2-leg 0->b->c) a spiral deal?  Exact, symbolic."""
    H = [a, b, c]
    for h in H:
        if cmp(h, A(0, 1)) < 0 or cmp(h, m) > 0:
            return False
    if cmp(a, b) == 0 or cmp(a, c) == 0 or cmp(b, c) == 0:
        return False
    e = c - b if cmp(c, b) > 0 else b - c
    if cmp(e, b) >= 0 or cmp(e, a) == 0:
        return False

    def nbelow(y):          # number of holes < y
        return sum(1 for h in H if cmp(h, y) < 0)

    def nabove(y):          # number of holes > y
        return sum(1 for h in H if cmp(h, y) > 0)

    def isHole(y):
        return any(cmp(h, y) == 0 for h in H)
    sh = []
    for h in H:
        below = h - nbelow(h)                  # #X elements < h
        side = cmp(below, nlo)
        if side < 0:                           # low hole
            j = below
            sols = []
            for cc in range(4):
                f = m + 1 - j - cc
                if nabove(f) == cc and not isHole(f):
                    sols.append(f)
            assert len(sols) == 1
            sh.append(sols[0] - h)
        elif side > 0:                         # high hole
            j = m - h - nabove(h)
            sols = []
            for cc in range(4):
                f = j + cc
                if nbelow(f) == cc and not isHole(f):
                    sols.append(f)
            assert len(sols) == 1
            sh.append(h - sols[0])
        else:                                  # core hole: faces max Lo = the (nlo-1)-th element
            sols = []
            for cc in range(4):
                f = nlo - 1 + cc
                if nbelow(f) == cc and not isHole(f):
                    sols.append(f)
            assert len(sols) == 1
            sh.append(h - sols[0])
    want = [a, b, e]
    # multiset equality: every shadow equals a distinct wanted length
    for perm in permutations(range(3)):
        if all(cmp(sh[i], want[perm[i]]) == 0 for i in range(3)):
            return True
    return False


def det(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def cramer(M, rhs):
    d = det(M)
    out = []
    for k in range(3):
        Mk = [[rhs[i] if col == k else M[i][col] for col in range(3)] for i in range(3)]
        out.append(Fr(det(Mk), d))
    return out


def candidates():
    """(P,Q) with (a,b,c) = P m + Q, from every side pattern, matching, sign and
    defect vector in the tight box."""
    LEN = {0: (1, 0, 0), 1: (0, 1, 0)}       # len_a = a, len_b = b; len_e = eps (c - b)
    res, dets, nsys = set(), set(), 0
    for sides in product("LHC", repeat=3):
        for pi in permutations(range(3)):
            for eps in (1, -1):
                lens = dict(LEN)
                lens[2] = (0, -eps, eps)
                M, slope = [], []
                for i in range(3):
                    row = [0, 0, 0]
                    if sides[i] == "L":     # m - 2h + d = len  ->  -2h - len = -m - d
                        row[i] = -2
                        row = [row[k] - lens[pi[i]][k] for k in range(3)]
                        slope.append(-1)
                    elif sides[i] == "H":   # 2h - m + d = len  ->  2h - len = m - d
                        row[i] = 2
                        row = [row[k] - lens[pi[i]][k] for k in range(3)]
                        slope.append(1)
                    else:                   # 2h - m = kappa
                        row[i] = 2
                        slope.append(1)
                    M.append(row)
                nsys += 1
                d = det(M)
                assert d != 0
                dets.add(abs(d))
                P = cramer(M, slope)
                ranges = [range(-1, 4) if s == "L" else range(-2, 3) if s == "H" else range(-2, 4)
                          for s in sides]
                for dv in product(*ranges):
                    const = [(-dv[i] if sides[i] != "C" else dv[i]) for i in range(3)]
                    Q = cramer(M, const)
                    res.add((tuple(P), tuple(Q)))
    return res, dets, nsys


def lcm(x, y):
    return x * y // gcd(x, y)


def predicted_fail_m(m):
    L = m - 3
    return (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8)
            and L % 13 not in (4, 9))


def walk_deal(m, a, b, c):
    """from the definition: leaf a, 2-leg 0->b->c, long leg = zigzag of the rest"""
    if len({0, a, b, c}) < 4 or min(a, b, c) < 1 or max(a, b, c) > m:
        return False
    if not abs(c - b) < b:
        return False
    X = [x for x in range(m + 1) if x not in (a, b, c)]
    leg = [0]
    lo, hi = 1, len(X) - 1
    while lo <= hi:
        if len(leg) % 2 == 1:
            leg.append(X[hi]); hi -= 1
        else:
            leg.append(X[lo]); lo += 1
    lens = [abs(leg[i + 1] - leg[i]) for i in range(len(leg) - 1)]
    if any(lens[i + 1] >= lens[i] for i in range(len(lens) - 1)):
        return False
    return sorted(lens + [a, b, abs(c - b)]) == list(range(1, m + 1))


if __name__ == "__main__":
    cands, dets, nsys = candidates()
    print("systems:", nsys, " |det| values:", sorted(dets))
    print("distinct candidates (P,Q) in the tight box:", len(cands))
    Bmax, worst, alive, modall = None, None, [], 1
    for P, Q in cands:
        den = 1
        for x in P + Q:
            den = lcm(den, x.denominator)
        D2 = lcm(den, 2)
        for rho in range(D2):
            if any((p * rho + q).denominator != 1 for p, q in zip(P, Q)):
                continue
            CROSS[0] = None
            m = A(1, 0)
            nlo = A(Fr(1, 2), -1) if rho % 2 == 0 else A(Fr(1, 2), Fr(-1, 2))   # ceil((m-2)/2)
            ok = test(*(A(p, q) for p, q in zip(P, Q)), m, nlo)
            B = CROSS[0] if CROSS[0] is not None else Fr(-10 ** 9)
            if Bmax is None or B > Bmax:
                Bmax, worst = B, (P, Q, rho, D2, ok)
            if ok:
                alive.append((P, Q, D2, rho, B))
                modall = lcm(modall, D2)
    print("largest crossing point over all candidate classes: B =", Bmax, " at", worst)
    print("alive classes:", len(alive), " alive (P,Q):", len({(x[0], x[1]) for x in alive}),
          " lcm of their moduli:", modall)
    for P, Q, D2, rho, B in sorted(alive, key=lambda x: (x[2], x[3], str(x[0]))):
        print("  (a,b,c) = (%s) m + (%s),  m = %d mod %d,  constant beyond m > %s" %
              (", ".join(map(str, P)), ", ".join(map(str, Q)), rho, D2, B))
    start = int(Bmax) + 1
    PER = lcm(modall, 90090)
    bad = [m for m in range(start, start + PER)
           if any(m % D2 == rho for _, _, D2, rho, _ in alive) == predicted_fail_m(m)]
    print("full period m in [%d, %d): mismatches with Theorem W: %d %s" % (start, start + PER, len(bad), bad[:5]))
    if len(sys.argv) > 3 and sys.argv[1] == "--concrete":
        M0, M1 = int(sys.argv[2]), int(sys.argv[3])
        mism = []
        for mm in range(M0, M1 + 1):
            seen, found = set(), False
            for P, Q in cands:
                v = [p * mm + q for p, q in zip(P, Q)]
                if any(x.denominator != 1 for x in v):
                    continue
                v = tuple(int(x) for x in v)
                if v in seen:
                    continue
                seen.add(v)
                if walk_deal(mm, *v):
                    found = True
                    break
            if found == predicted_fail_m(mm):
                mism.append(mm)
        print("concrete m in [%d,%d]: m where 'some candidate is a spiral deal' disagrees with the formula:" % (M0, M1), mism)
