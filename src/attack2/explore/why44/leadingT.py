"""Leading-order types of spiral deals of a spider (L, T): holes at t_i * m, shadow of a
hole at t*m is |1 - 2t| m + O(1); each shadow equals one short-leg edge length.
Enumerates every sign pattern (hole below/above m/2, edge up/down) and every matching,
solves, and keeps solutions consistent with the signs, with every leg's lengths
non-increasing at leading order (strict decrease needs constants).
Usage: python3 leadingT.py 2 1   (or 2 2, 3 1, 3 2)"""
import sys
from fractions import Fraction as F
from itertools import permutations, product


def solve(A, r):
    n = len(A)
    M = [list(map(F, A[i])) + [F(r[i])] for i in range(n)]
    for col in range(n):
        piv = next((i for i in range(col, n) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for i in range(n):
            if i != col and M[i][col] != 0:
                f = M[i][col] / M[col][col]
                M[i] = [M[i][k] - f * M[col][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]


def run(T):
    # holes indexed leg by leg; edge i ends at hole i, starts at previous hole of the leg (or centre)
    start = []
    for leg in T:
        prev = None
        for _ in range(leg):
            start.append(prev); prev = len(start) - 1
    n = len(start)
    sols = {}
    nsing = 0
    for sides in product((1, -1), repeat=n):        # +1: hole below m/2 (shadow 1-2t), -1 above
        for esg in product((1, -1), repeat=n):      # edge i: esg*(t_i - t_start)
            for perm in permutations(range(n)):     # shadow of hole i = length of edge perm[i]
                A, r = [], []
                for i in range(n):
                    row = [F(0)] * n
                    row[i] += -2 * sides[i]
                    e = perm[i]
                    row[e] -= esg[e]
                    if start[e] is not None:
                        row[start[e]] += esg[e]
                    A.append(row); r.append(-sides[i])
                v = solve(A, r)
                if v is None:
                    nsing += 1; continue
                if not all(0 <= t <= 1 for t in v):
                    continue
                if not all(sides[i] * (1 - 2 * v[i]) >= 0 for i in range(n)):
                    continue
                lens = []
                ok = True
                for e in range(n):
                    s = v[start[e]] if start[e] is not None else F(0)
                    d = esg[e] * (v[e] - s)
                    if d < 0:
                        ok = False
                    lens.append(d)
                # lengths decrease outward along each leg (non-strict at leading order)
                for e in range(n):
                    if start[e] is not None and not lens[e] <= lens[start[e]]:
                        ok = False
                if ok:
                    sols.setdefault(tuple(v), 0)
                    sols[tuple(v)] += 1
    return sols, nsing


if __name__ == '__main__':
    T = list(map(int, sys.argv[1:]))
    sols, nsing = run(T)
    dens = sorted(set(max(t.denominator for t in v) for v in sols))
    print("T =", T, ": leading points", len(sols), "; singular systems", nsing)
    import math
    lcms = sorted(set(math.lcm(*[t.denominator for t in v]) for v in sols))
    print("denominators (lcm per point):", lcms)
    if len(sys.argv) > 1 and len(sols) < 60:
        for v in sorted(sols, key=lambda v: (math.lcm(*[t.denominator for t in v]), v)):
            print("  ", [str(t) for t in v])
