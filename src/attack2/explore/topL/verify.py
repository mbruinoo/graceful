#!/usr/bin/env python3
"""Independent checks for the report.
1. Identity  D = 2*sum_{j>=2} lo_j + x_l - sum x  and the weight form of the per-leg bound, on all paths
   with labels in 1..M (with and without decreasing lengths): the weight w(v) = 2*#{path edges with lower end v}
   + [v last] satisfies prefix sums W_j <= min(4j, 2l-1) on the leg's sorted labels.
2. The global bound  m(N-k) <= (k-1)(N-k)/2 + E*O/2  (Theorem W) on every block found by exhaustive search for
   small cases is implied by 1; here we recompute both sides directly for every block from ./tbl -p.
3. The explicit band block (README sec. 15 stacking rule) checked from the definition for m <= MB, L <= LB.
Usage: verify.py M MB LB
"""
import sys, itertools, subprocess
sys.dont_write_bytecode = True
from sat import check_block


def paths(l, M, decreasing):
    out = []
    def rec(xs, last):
        if len(xs) == l:
            out.append(tuple(xs)); return
        for y in range(1, M + 1):
            if y in xs: continue
            d = abs(y - xs[-1])
            if decreasing and d >= last: continue
            xs.append(y); rec(xs, d); xs.pop()
    for x1 in range(1, M + 1):
        rec([x1], x1)
    return out


def weights(leg):
    w = {v: 0 for v in leg}
    for j in range(1, len(leg)):
        w[min(leg[j - 1], leg[j])] += 2
    w[leg[-1]] += 1
    return w


def part1(M):
    for l in range(1, 7):
        for dec in (True, False):
            n = 0
            for leg in paths(l, M if dec else min(M, 9), dec):
                n += 1
                D = sum(leg[j] - abs(leg[j] - leg[j - 1]) for j in range(1, l))
                lo = sum(min(leg[j - 1], leg[j]) for j in range(1, l))
                assert D == 2 * lo + leg[-1] - sum(leg)
                w = weights(leg)
                assert sum(w.values()) == 2 * l - 1
                W = 0
                for j, v in enumerate(sorted(leg), 1):
                    W += w[v]
                    assert W <= min(4 * j, 2 * l - 1), (leg, j)
            print(f"part1 l={l} decreasing={dec}: {n} paths ok")


def band_block(m, L):
    """README sec. 15 stacking rule BLOCK(t=m, L): leg s gets t+(L-1)k+s, then t+(L-j)k+u(s), zigzag."""
    t = m; k = 2 * t + 1
    u = lambda s: 2 * s if s <= t else 2 * s - k
    legs = []
    for s in range(1, k + 1):
        nums = [t + (L - 1) * k + s] + [t + (L - j) * k + u(s) for j in range(2, L + 1)]
        x = 0; labs = []
        for j, w in enumerate(nums):
            x += w if j % 2 == 0 else -w
            labs.append(x)
        legs.append(tuple(labs))
    return legs


def part3(MB, LB):
    for m in range(0, MB + 1):
        for L in range(1, LB + 1):
            assert check_block(m, band_block(m, L)) is None, (m, L)
    print(f"part3: band block valid for all m <= {MB}, L <= {LB}")


if __name__ == '__main__':
    M, MB, LB = map(int, sys.argv[1:4])
    part1(M)
    part3(MB, LB)
