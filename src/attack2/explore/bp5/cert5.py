# cert5.py: second, independent certificate that a linear block family solves the index problem
# (kind J3: bp4 Lemma F / section 3; kind J2: bp5 frame E, REPORT section 4) for EVERY K = K0 + D*i,
# i >= 0.  Does not use prove.py, idx.py or kinds.py.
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


def sets(K, kind):
    """The five index sets written out again from the section formulas (bp4 section 3 for J3,
    bp5 section 4 for J2); deliberately not imported from idx.py / kinds.py."""
    if kind == "J3":
        U = Counter([0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3)))
        Vo = Counter([3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4)))
        Ve = Counter(list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3)))
        Do = Counter(d for d in range(-K, K + 2) if d not in (1, 2 - K))
        De = Counter(d for d in range(-K, K + 1) if d not in (0, -3, K - 2))
    else:
        U = Counter([0] + list(range(4, K + 2)) + list(range(K + 3, 4 * K - 1)) + [4 * K, 4 * K + 1])
        Vo = Counter(list(range(K + 3, 2 * K + 2)) + list(range(3 * K + 1, 4 * K)))
        Ve = Counter(list(range(3, K + 2)) + list(range(2 * K + 2, 3 * K)) + [4 * K, 4 * K + 1])
        Do = Counter(d for d in range(2 - K, K + 2) if d not in (0, 1))
        De = Counter(d for d in range(-K - 1, K + 1) if d not in (0, -3, K - 1))
    return U, Vo, Ve, Do, De


def exact(fam, K0, D, i, kind):
    K = K0 + D * i
    U, Vo, Ve, Do, De = sets(K, kind)
    u_, v_ = Counter(), {"o": Counter(), "e": Counter()}; d_ = {"o": Counter(), "e": Counter()}
    for p, s, v, n, a, b, c in fam:
        s, v, n = s + a * i, v + b * i, n + c * i
        if n < 1: return False
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            u_[u] += 1; v_[p][w] += 1; d_[p][w - u] += 1
    return u_ == U and v_["o"] == Vo and v_["e"] == Ve and d_["o"] == Do and d_["e"] == De


def endpoints(K, kind):
    """start and one-past-end of every maximal run of each set at this K."""
    out = []
    for S in sets(K, kind):
        xs = sorted(S)
        for a, b in zip([None] + xs, xs + [None]):
            if a is None or b is None or b != a + 1:
                if a is not None: out.append(a + 1)
                if b is not None: out.append(b)
    return out


def crossing_bound(fam, K0, D, kind):
    # Set end points: the run boundaries at K0+2D and K0+3D, paired in order, give linear functions
    # (the run structure is the same for all K >= K0 here; checked by comparing the counts at 4 K's).
    E = [endpoints(K0 + D * j, kind) for j in range(2, 6)]
    assert len({len(e) for e in E}) == 1, "run structure changes"
    F = set()
    for x2, x3, x4, x5 in zip(*E):
        a = x3 - x2; c = x2 - 2 * a
        assert x4 == c + 4 * a and x5 == c + 5 * a, "set end point not linear"
        for e in (-2, -1, 0, 1, 2, 3): F.add((c + e, a))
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
    kind = Fm.get("kind", "J3")
    I0 = crossing_bound(fam, Fm["K0"], Fm["D"], kind)
    top = max(int(I0) + 2, 5)    # >= 5: the set end points were read off at i = 2..5
    bad = [i for i in range(top + 1) if not exact(fam, Fm["K0"], Fm["D"], i, kind)]
    print(f"{kind} K0={Fm['K0']} D={Fm['D']} blocks={len(fam)} I0={I0} checked i=0..{top} bad={bad}",
          "=> valid for all i >= 0" if not bad else "=> FAILS")
