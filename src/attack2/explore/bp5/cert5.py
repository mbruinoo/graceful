# cert5.py: second, independent certificate that a linear block family solves the index problem of
# bp4 Lemma F / section 3 for EVERY K = K0 + D*i, i >= 0.  Does not use prove.py or idx.py.
#
# Argument.  Every end point that matters (the end points of the intervals of U, V_o, V_e, D_o, D_e,
# and the first point and one-past-last point of every block piece) is a linear function c + s*i.
# Let I0 be the largest real crossing point of two non-identical such functions (0 if none).  For
# integer i > I0 the order pattern of all these functions is fixed, and the parity pattern (each
# function mod 2) has period 2 in i.  Whether the pieces tile each set at a given i is decided by the
# order pattern and the parity pattern alone (the covering count is constant between consecutive end
# points, and a step-2 piece lies in the right residue class iff its start does).  So an exact check
# at every i = 0 .. floor(I0) + 2 covers all i >= 0.
import sys, json
from fractions import Fraction
from collections import Counter


def sets(K):
    U = Counter([0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3)))
    Vo = Counter([3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4)))
    Ve = Counter(list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3)))
    Do = Counter(d for d in range(-K, K + 2) if d not in (1, 2 - K))
    De = Counter(d for d in range(-K, K + 1) if d not in (0, -3, K - 2))
    return U, Vo, Ve, Do, De


def exact(fam, K0, D, i):
    K = K0 + D * i
    U, Vo, Ve, Do, De = sets(K)
    u_, v_ = Counter(), {"o": Counter(), "e": Counter()}; d_ = {"o": Counter(), "e": Counter()}
    for p, s, v, n, a, b, c in fam:
        s, v, n = s + a * i, v + b * i, n + c * i
        if n < 1: return False
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            u_[u] += 1; v_[p][w] += 1; d_[p][w - u] += 1
    return u_ == U and v_["o"] == Vo and v_["e"] == Ve and d_["o"] == Do and d_["e"] == De


def crossing_bound(fam, K0, D):
    Kf = (K0, D)
    lin = lambda c, s=0: (c, s)
    F = set()
    # set end points (start, one past end), K = K0 + D i
    for (ca, ka), (cb, kb) in [((0, 0), (1, 0)), ((4, 0), (3, 1)), ((4, 1), (3, 3)), ((4, 3), (3, 4)),
                               ((3, 0), (5, 0)), ((2, 1), (2, 2)), ((6, 2), (4, 3)),
                               ((5, 0), (1, 1)), ((2, 2), (5, 2)),                       # V_e
                               ((0, -1), (2, 1)), ((1, 0), (2, -1)),                     # D_o and its holes
                               ((0, -1), (1, 1)), ((0, 0), (-3, 0)), ((-2, 1), (-2, 1))]:  # D_e and its holes
        for e in (-2, -1, 0, 1, 2, 3):   # neighbours too (conservative: more functions, larger I0)
            F.add((ca + e + ka * K0, ka * D)); F.add((cb + e + kb * K0, kb * D))
    for p, s, v, n, a, b, c in fam:
        F.add((s, a)); F.add((s + n, a + c)); F.add((v, b)); F.add((v + n, b + c))
        d0, ds = v - s - n + 1, b - a - c
        F.add((d0, ds)); F.add((d0 + 2 * n, ds + 2 * c))
    I0 = Fraction(0)
    F = list(F)
    for x in range(len(F)):
        for y in range(x + 1, len(F)):
            (c1, s1), (c2, s2) = F[x], F[y]
            if s1 != s2: I0 = max(I0, Fraction(c2 - c1, s1 - s2))
    return I0


if __name__ == "__main__":
    Fm = json.load(open(sys.argv[1])); fam = [tuple(b) for b in Fm["blocks"]]
    I0 = crossing_bound(fam, Fm["K0"], Fm["D"])
    top = int(I0) + 2
    bad = [i for i in range(top + 1) if not exact(fam, Fm["K0"], Fm["D"], i)]
    print(f"K0={Fm['K0']} D={Fm['D']} blocks={len(fam)} I0={I0} checked i=0..{top} bad={bad}",
          "=> valid for all i >= 0" if not bad else "=> FAILS")
