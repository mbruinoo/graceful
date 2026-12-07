#!/usr/bin/env python3
"""Deals of the two-leg spider (L, L) (labels and lengths 1..2L, centre 0, lengths decreasing outward) whose two
first labels are 2L and 2L-1. By the half-unit lemma these are exactly the s = 1 gadgets of the band frame.
Usage: twoleg.py LMAX     prints, for each L, one such deal or NONE."""
import sys
sys.dont_write_bytecode = True
sys.setrecursionlimit(10000)


def find(L):
    n = 2 * L
    legs = [[n], [n - 1]]
    used = [False] * (n + 1); used[n] = used[n - 1] = True
    def go(w):  # deal length w (w = n-2 .. 1)
        if w == 0:
            return True
        for g in (0, 1):
            if len(legs[g]) < L:
                t = legs[g][-1]
                for y in (t - w, t + w):
                    if 1 <= y <= n and not used[y]:
                        used[y] = True; legs[g].append(y)
                        if go(w - 1):
                            return True
                        legs[g].pop(); used[y] = False
        return False
    return [list(l) for l in legs] if go(n - 2) else None


if __name__ == '__main__':
    for L in range(2, int(sys.argv[1]) + 1):
        r = find(L)
        print(L, r if r else 'NONE', flush=True)
