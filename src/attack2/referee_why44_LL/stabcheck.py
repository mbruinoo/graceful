"""Referee LL: independent empirical check of Lemma 3.3 / 3.4 / C2 of why44/PROOF.md.

* Builds the candidate list (P,Q) itself (own Gaussian elimination, own encoding of the
  324 systems, tight box of Lemma 3.2), independently of cert2.py.
* For every candidate and every residue class of m (mod lcm(denominators, 2)) on which
  P m + Q is integral, evaluates a CONCRETE spiral test (Spiral Lemma, holes indexed
  arithmetically) at every m in the class in (88, 88 + 6*D2] and at 8 large m (up to 1e7),
  and reports classes whose outcome is not constant over those m (that would refute
  the stabilisation threshold B = 88) and the list of classes that are alive at all of them.
* Compares that alive list with the 44 classes printed by cert2.py (results file).
* Option --deals FILE: FILE has lines "m a b c" (every spiral deal for some range of m,
  from enum or spiralall); checks each with m > 88 lies on an alive class.

Usage: python3 -B stabcheck.py [--deals FILE]
"""
import sys
from fractions import Fraction as Fr
from itertools import permutations, product
from math import gcd


def lcm(x, y):
    return x * y // gcd(x, y)


def solve3(M, r):
    """Gaussian elimination over Q; returns None if singular."""
    A = [[Fr(x) for x in row] + [Fr(rr)] for row, rr in zip(M, r)]
    n = 3
    for col in range(n):
        piv = next((i for i in range(col, n) if A[i][col] != 0), None)
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        for i in range(n):
            if i != col and A[i][col] != 0:
                f = A[i][col] / A[col][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[col])]
    return [A[i][n] / A[i][i] for i in range(n)]


def candidates():
    # unknowns (a, b, c); hole i in {0:a, 1:b, 2:c}; lengths: 0 -> a, 1 -> b, 2 -> e
    out = set()
    nsing = 0
    for sides in product("LCH", repeat=3):
        for pi in permutations(range(3)):
            for eps in (1, -1):
                def lenvec(t):
                    return [(1, 0, 0), (0, 1, 0), (0, -eps, eps)][t]
                # each equation: coef . (a,b,c) = alpha*m + beta(defect)
                rows, alph = [], []
                for i in range(3):
                    unit = [0, 0, 0]
                    unit[i] = 1
                    lv = lenvec(pi[i])
                    if sides[i] == "L":      # m - 2h + d = len  ->  2h + len = m + d
                        rows.append([2 * unit[k] + lv[k] for k in range(3)]); alph.append(1)
                    elif sides[i] == "H":    # 2h - m + d = len  ->  2h - len = m - d
                        rows.append([2 * unit[k] - lv[k] for k in range(3)]); alph.append(1)
                    else:                    # 2h - m = kappa -> 2h = m + kappa
                        rows.append([2 * unit[k] for k in range(3)]); alph.append(1)
                P = solve3(rows, alph)
                if P is None:
                    nsing += 1
                    continue
                boxes = [range(-1, 4) if s == "L" else range(-2, 3) if s == "H" else range(-2, 4) for s in sides]
                for dv in product(*boxes):
                    beta = [dv[i] if sides[i] in "LC" else -dv[i] for i in range(3)]
                    Q = solve3(rows, beta)
                    out.add((tuple(P), tuple(Q)))
    return out, nsing


def is_spiral_deal(m, a, b, c):
    if len({0, a, b, c}) < 4 or min(a, b, c) < 1 or max(a, b, c) > m:
        return False
    e = abs(c - b)
    if not (e < b) or e == a:
        return False
    H = sorted((a, b, c))
    nX = m - 2
    nlo = (nX + 1) // 2

    def x_(j):  # j-th element (0-indexed) of X
        x = j
        for h in H:
            if h <= x:
                x += 1
        return x
    maxLo, minHi = x_(nlo - 1), x_(nlo)
    sh = []
    for h in H:
        r = h - sum(1 for g in H if g < h)
        if h < maxLo:
            f = x_(nX - r)        # r-th largest of X  (r elements of Lo below h)
        elif h > minHi:
            f = x_(nX - r)        # j = #X above h = nX - r ; faces x_j
        else:
            f = maxLo
        sh.append(abs(h - f))
    return sorted(sh) == sorted((a, b, e))


def main():
    cands, nsing = candidates()
    print("own candidate list: %d distinct (P,Q); singular systems: %d" % (len(cands), nsing))
    alive, unstable, nclasses = set(), [], 0
    for P, Q in cands:
        den = 1
        for x in P + Q:
            den = lcm(den, x.denominator)
        D2 = lcm(den, 2)
        for rho in range(D2):
            if any((p * rho + q).denominator != 1 for p, q in zip(P, Q)):
                continue
            nclasses += 1
            ms = [mm for mm in range(89, 89 + 6 * D2 + 1) if mm % D2 == rho]
            for big in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 3 * 10 ** 6 + 17, 5 * 10 ** 5 + 3, 777777):
                mm = big - (big % D2) + rho
                ms.append(mm)
            res = set()
            for mm in ms:
                a, b, c = (int(p * mm + q) for p, q in zip(P, Q))
                res.add(is_spiral_deal(mm, a, b, c))
            if len(res) > 1:
                unstable.append((P, Q, rho, D2))
            elif True in res:
                alive.add((P, Q, rho, D2))
    print("integral classes:", nclasses, " unstable beyond 88:", len(unstable), unstable[:5])
    print("alive classes:", len(alive), " alive (P,Q):", len({(x[0], x[1]) for x in alive}))
    # compare with cert2's printed list
    printed = set()
    for line in open(sys.path[0] + "/../explore/why44/results/certificates.txt"):
        if line.strip().startswith("(a,b,c) ="):
            s = line.split("=", 1)[1]
            Ps = s[s.index("(") + 1:s.index(")")]
            rest = s[s.index(")") + 1:]
            Qs = rest[rest.index("(") + 1:rest.index(")")]
            mm = rest.split("m =")[1].split(",")[0].split("mod")
            printed.add((tuple(Fr(x) for x in Ps.split(",")), tuple(Fr(x) for x in Qs.split(",")),
                         int(mm[0]), int(mm[1])))
    print("cert2 printed classes:", len(printed), " identical to own alive list:", printed == alive)
    if len(sys.argv) > 2 and sys.argv[1] == "--deals":
        bad, n = [], 0
        for line in open(sys.argv[2]):
            m, a, b, c = map(int, line.split())
            if m <= 88:
                continue
            n += 1
            ok = any(m % D2 == rho and tuple(p * m + q for p, q in zip(P, Q)) == (a, b, c)
                     for P, Q, rho, D2 in alive)
            if not ok:
                bad.append((m, a, b, c))
        print("spiral deals with m > 88 checked: %d; not on an alive class: %d %s" % (n, len(bad), bad[:5]))
    # also: is every alive class disjoint from the failing set?  (period comparison, own code)
    PER = 1
    for _, _, _, D2 in alive:
        PER = lcm(PER, D2)
    PER = lcm(PER, 45045 * 2)
    mism = 0
    for mm in range(89, 89 + PER):
        L = mm - 3
        fail = (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8) and L % 13 not in (4, 9))
        cov = any(mm % D2 == rho for _, _, rho, D2 in alive)
        if cov == fail:
            mism += 1
    print("own period comparison m in [89, %d): mismatches %d" % (89 + PER, mism))


if __name__ == "__main__":
    main()
