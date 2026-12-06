# certify_pp.py: referee PP's own certificate for bp4 Lemma C, by a different method from prove.py.
#
# Every set and every block piece is an arithmetic progression (step 1 or 2) whose end points are
# linear functions c + a*i of the family step i (K = 13 + 4i).  Write each of the five claims
#   U = sources,  V_o = odd targets,  V_e = even targets,  D_o = odd displacements,  D_e = even ...
# as an identity of integer-valued functions of x:
#     sum over set APs (+1, holes -1) of [x in AP]  ==  sum over pieces of [x in AP],
# together with "left side is 0/1".  Argument for all i >= 0:
#   (a) every slope is even, so the parity of every end point is the same for all i;
#   (b) every pair of end points f, g is *sign-stable*: f - g = c + a i never changes strict sign
#       on i >= 1, and |f - g| is non-decreasing in i >= 0 (checked: not (c>0, a<0), not (c<0, a>0));
#   hence for i >= 1 the sorted order of all end points (ties included) is the same, each open gap
#   between consecutive end points only grows, and the value of both sides at x depends only on the
#   region (end point or open gap) containing x and on x mod 2.  At I, chosen so that every
#   non-constant difference has |f - g| >= 3, every region and parity that occurs at any i >= 1
#   is present.  So the identity at i = 0 and at i = I (checked by brute force over x) proves it
#   for every i >= 0.  Piece lengths >= 1 are checked separately.
# The five sets are derived here at each tested i *from Lemma F's cells* (brute force, not from
# section 3's formulas) and compared with section 3's linear formulas as a further check.
import sys
from table import BLOCKS


def lin_sets():
    """Section 3 sets as signed AP lists [(sign, lo, hi, step)], lo/hi = (c, a), K = (13, 4)."""
    K = lambda m, c: (13 * m + c, 4 * m)          # m*K + c
    P = lambda c: (c, 0)
    U = [(1, P(0), P(0), 1), (1, P(4), K(1, 2), 1), (1, K(1, 4), K(3, 2), 1), (1, K(3, 4), K(4, 2), 1)]
    Vo = [(1, P(3), P(4), 1), (1, K(1, 2), K(2, 1), 1), (1, K(2, 6), K(3, 3), 1)]
    Ve = [(1, P(5), K(1, 0), 1), (1, K(2, 2), K(2, 4), 1), (1, K(3, 4), K(4, 2), 1)]
    Do = [(1, K(-1, 0), K(1, 1), 1), (-1, P(1), P(1), 1), (-1, K(-1, 2), K(-1, 2), 1)]
    De = [(1, K(-1, 0), K(1, 0), 1), (-1, P(0), P(0), 1), (-1, P(-3), P(-3), 1), (-1, K(1, -2), K(1, -2), 1)]
    return dict(U=U, Vo=Vo, Ve=Ve, Do=Do, De=De)


def lin_pieces():
    out = dict(U=[], Vo=[], Ve=[], Do=[], De=[])
    for p, s, v, n, a_s, a_v, a_n in BLOCKS:
        assert n >= 1 and a_n >= 0                     # length n + a_n i >= 1 for all i >= 0
        S, V, N = (s, a_s), (v, a_v), (n, a_n)
        hi = lambda st, ln: (st[0] + ln[0] - 1, st[1] + ln[1])
        out["U"].append((1, S, hi(S, N), 1))
        out["V" + p].append((1, V, hi(V, N), 1))
        dlo = (v - s - n + 1, a_v - a_s - a_n); dhi = (v - s + n - 1, a_v - a_s + a_n)
        out["D" + p].append((1, dlo, dhi, 2))
    return out


ev = lambda f, i: f[0] + f[1] * i


def count(aps, i):
    c = {}
    for sg, lo, hi, st in aps:
        for x in range(ev(lo, i), ev(hi, i) + 1, st): c[x] = c.get(x, 0) + sg
    return {x: y for x, y in c.items() if y != 0}


def from_frame(i):
    """Section 3 sets computed directly from Lemma F's cell description at K = 13 + 4i."""
    K = 13 + 4 * i; k = 2 * K + 1; N = 4 * k + 2
    frame = {3, 4, 5, 3 * k + 4, 6, 8, 7, k + 7, k + 6, 3 * k + 5}
    dom = [c for c in range(1, N + 1) if c not in frame]
    U = sorted((c - 1) // 2 for c in dom if c % 2 == 1)
    assert sorted(dom) == sorted([2 * u + 1 for u in U] + [2 * u + 2 for u in U])
    Mset = {0} | set(range(2, N + 1))
    img = {3, 4, 5, 3 * k + 5, 0, 2, k + 2, 2 * k + 2, 10, 2 * k + 9}
    Mp = sorted(Mset - img)
    # unique domino tiling of each maximal run of M'
    Vo, Ve = [], []; j = 0
    while j < len(Mp):
        y = Mp[j]; assert Mp[j + 1] == y + 1
        (Vo if y % 2 == 0 else Ve).append(y // 2); j += 2
    Tset = set(range(-k, k + 1)) - {0, 1, -6, k - 5, -(k - 4)}
    Do = sorted((t + 1) // 2 for t in Tset if t % 2 != 0)
    De = sorted(t // 2 for t in Tset if t % 2 == 0)
    return dict(U=U, Vo=Vo, Ve=Ve, Do=Do, De=De)


def main(extra):
    S = lin_sets(); Pc = lin_pieces()
    ok = True
    for name in S:
        fs = [f for _, lo, hi, _ in S[name] + Pc[name] for f in (lo, hi)]
        assert all(f[1] % 2 == 0 for f in fs), "odd slope"
        I = 1; stable = True
        for f in fs:
            for g in fs:
                c, a = f[0] - g[0], f[1] - g[1]
                if (c > 0 and a < 0) or (c < 0 and a > 0): stable = False; print(name, "unstable pair", f, g)
                if a != 0: I = max(I, (3 + abs(c)) // abs(a) + 1)
        res = []
        for i in sorted({0, I} | set(range(extra))):
            L = count(S[name], i); R = count(Pc[name], i)
            good = L == R and set(L.values()) <= {1}
            good = good and sorted(L) == from_frame(i)[name]
            res.append(good)
        print(f"{name}: sign-stable={stable}, I={I}, identity at i=0 and i=I and i<{extra}: {all(res)}")
        ok = ok and stable and all(res)
    print("Lemma C certified for all i >= 0:", ok)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
