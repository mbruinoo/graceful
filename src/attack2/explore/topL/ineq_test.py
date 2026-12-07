#!/usr/bin/env python3
"""Brute-force test of candidate per-leg inequalities.

A leg of length l: labels x1..xl (distinct, >= 1), lengths L1 = x1, Lj = |x_{j-1} - x_j|,
strictly decreasing.  D = sum_{j>=2} (x_j - L_j).
Candidate (band inequality):  D >= sum_j a_j y_j, y = sorted labels ascending,
  a = (3,...,3, 2, -1,...,-1)  (l even: l/2-1 threes, one 2, l/2 minus-ones)
  a = (3,...,3, 0, -1,...,-1)  (l odd: (l-1)/2 threes, one 0, (l-1)/2 minus-ones)
Also tests the min/max form D >= l*min - max (expected to fail for l >= 4).
Usage: ineq_test.py LMAX M
"""
import sys
sys.dont_write_bytecode = True


def coeffs(l):
    h = l // 2
    if l % 2 == 0:
        return [3] * (h - 1) + [2] + [-1] * h
    return [3] * h + [0] + [-1] * h


def legs(l, M):
    """all legs of length l with labels in 1..M"""
    out = []

    def rec(xs, last_len):
        if len(xs) == l:
            out.append(tuple(xs))
            return
        x = xs[-1]
        for L in range(1, last_len):
            for y in (x + L, x - L):
                if 1 <= y <= M and y not in xs:
                    xs.append(y)
                    rec(xs, L)
                    xs.pop()

    for x1 in range(1, M + 1):
        rec([x1], x1)
    return out


def D(leg):
    s = 0
    for j in range(1, len(leg)):
        s += leg[j] - abs(leg[j - 1] - leg[j])
    return s


def main():
    LMAX, M = int(sys.argv[1]), int(sys.argv[2])
    for l in range(2, LMAX + 1):
        pass_ = None
        a = coeffs(l)
        bad_band = bad_mm = 0
        tight = {}
        ex_band = ex_mm = None
        lg = legs(l, M)
        for leg in lg:
            y = sorted(leg)
            d = D(leg)
            rhs = sum(ai * yi for ai, yi in zip(a, y))
            if d < rhs:
                bad_band += 1
                if ex_band is None:
                    ex_band = (leg, d, rhs)
            if d == rhs:
                pat = ''.join('u' if leg[j] > leg[j - 1] else 'd' for j in range(1, l))
                tight[pat] = tight.get(pat, 0) + 1
            if d < l * y[0] - y[-1]:
                bad_mm += 1
                if ex_mm is None:
                    ex_mm = (leg, d, l * y[0] - y[-1])
        print(f"l={l} M={M} legs={len(lg)} a={a} band-viol={bad_band} {ex_band} "
              f"minmax-viol={bad_mm} {ex_mm} tight-patterns={tight}")


if __name__ == '__main__':
    main()
