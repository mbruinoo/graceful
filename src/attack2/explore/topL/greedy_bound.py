#!/usr/bin/env python3
"""The weight bound for mixed leg lengths.

For a multiset of leg lengths (each >= 2), k legs, N vertices, the weight argument gives
    m (N - k) = N(N+1)/2 - sum_v w(v) r(v)  <=  N(N+1)/2 - G,
where G is the greedy (front-loaded) arrangement: weight 4 on ranks 1..H, 3 on the next E ranks,
1 on the next O ranks (H = sum (ceil(l/2)-1), E = #even legs, O = #odd legs).
Check that the resulting bound always gives m <= (k-1)/2, and print where it is tight.
Usage: greedy_bound.py KMAX LMAX
"""
import sys
import itertools
from fractions import Fraction
sys.dont_write_bytecode = True


def mbound(ls):
    k = len(ls)
    N = sum(ls)
    H = sum((l + 1) // 2 - 1 for l in ls)
    E = sum(1 for l in ls if l % 2 == 0)
    O = k - E
    w = [4] * H + [3] * E + [1] * O
    G = sum(wi * (r + 1) for r, wi in enumerate(w))
    return Fraction(N * (N + 1) // 2 - G, N - k)


def main():
    KMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
    worst = None
    cnt = 0
    for k in range(1, KMAX + 1):
        for ls in itertools.combinations_with_replacement(range(2, LMAX + 1), k):
            cnt += 1
            b = mbound(ls)
            # claim: b < k/2 ; exact slack k/2 - b
            slack = Fraction(k, 2) - b
            if slack <= 0:
                print("FAIL", ls, b)
                return
            if worst is None or slack < worst[0]:
                worst = (slack, ls, b)
    print("multisets", cnt, "all give m < k/2; smallest slack", worst)


if __name__ == '__main__':
    main()
