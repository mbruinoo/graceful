#!/usr/bin/env python3
"""Explicit deals for the spider with K legs of length 5, every K >= 1.

K = 3a + r with r in {3, 4, 5}, a >= 0; m = 5K.  Three fat families A_u, B_u, C_u (numbers and
labels affine in a and u) plus three single legs T1, T2, T3.  Each leg is (numbers, labels), numbers
largest first; the moves are read off from the labels.  K = 1, 2: small deals found by search.
Usage: rule5.py AMAX   (checks every K from 1 to 3*AMAX+5 from the definition)
"""
import sys
LEN = 5


def deal(K):
    if K == 1:
        return [([5, 4, 3, 2, 1], [5, 1, 4, 2, 3])]
    if K == 2:
        return [([10, 4, 3, 2, 1], [10, 6, 3, 5, 4]), ([9, 8, 7, 6, 5], [9, 1, 8, 2, 7])]
    a, r = divmod(K - 3, 3)
    legs = []
    if r == 0:      # K = 3a+3, m = 15a+15
        for u in range(1, a + 1):
            legs.append(([10*a+9+u, 10*a+9-u, 9*a+8-u, 6*a+5+2*u, 2*u+1], [10*a+9+u, 2*u, 9*a+8+u, 3*a+3-u, 3*a+4+u]))
        for u in range(1, a + 1):
            legs.append(([11*a+10+u, 6*a+4+2*u, 4*a+3-u, 3*a+3-u, 2*u+2], [11*a+10+u, 5*a+6-u, 9*a+9-2*u, 6*a+6-u, 6*a+8+u]))
        for u in range(1, a + 1):
            legs.append(([14*a+13+u, 14*a+14-u, 13*a+13-u, 6*a+4-u, 5*a+4-u], [14*a+13+u, 2*u-1, 13*a+12+u, 7*a+8+2*u, 12*a+12+u]))
        legs.append(([12*a+11, 10*a+9, 9*a+8, 8*a+7, 1], [12*a+11, 2*a+2, 11*a+10, 3*a+3, 3*a+4]))
        legs.append(([15*a+15, 11*a+10, 6*a+4, 4*a+3, 2], [15*a+15, 4*a+5, 10*a+9, 6*a+6, 6*a+8]))
        legs.append(([15*a+14, 13*a+13, 12*a+12, 8*a+6, 6*a+5], [15*a+14, 2*a+1, 14*a+13, 6*a+7, 12*a+12]))
    elif r == 1:    # K = 3a+4, m = 15a+20
        for u in range(1, a + 1):
            legs.append(([10*a+13+u, 10*a+13-u, 9*a+12-u, 6*a+8+2*u, 2*u], [10*a+13+u, 2*u, 9*a+12+u, 3*a+4-u, 3*a+4+u]))
        for u in range(1, a + 1):
            legs.append(([11*a+14+u, 6*a+7+2*u, 4*a+5-u, 3*a+4-u, 2*u+1], [11*a+14+u, 5*a+7-u, 9*a+12-2*u, 6*a+8-u, 6*a+9+u]))
        for u in range(1, a + 2):
            legs.append(([14*a+18+u, 14*a+19-u, 13*a+18-u, 6*a+8-u, 5*a+6-u], [14*a+18+u, 2*u-1, 13*a+17+u, 7*a+9+2*u, 12*a+15+u]))
        legs.append(([11*a+14, 9*a+12, 8*a+11, 6*a+8, 2*a+2], [11*a+14, 2*a+2, 10*a+13, 4*a+5, 2*a+3]))
        legs.append(([12*a+15, 8*a+9, 5*a+6, 3*a+4, 1], [12*a+15, 4*a+6, 9*a+12, 6*a+8, 6*a+9]))
        legs.append(([15*a+20, 12*a+16, 10*a+13, 8*a+10, 2*a+3], [15*a+20, 3*a+4, 13*a+17, 5*a+7, 7*a+10]))
    else:           # K = 3a+5, m = 15a+25
        for u in range(1, a + 2):
            legs.append(([10*a+18+u, 10*a+18-u, 9*a+17-u, 6*a+12+2*u, 2*u], [10*a+18+u, 2*u, 9*a+17+u, 3*a+5-u, 3*a+5+u]))
        for u in range(1, a + 2):
            legs.append(([11*a+19+u, 6*a+11+2*u, 4*a+8-u, 3*a+7-u, 2*u-1], [11*a+19+u, 5*a+8-u, 9*a+16-2*u, 6*a+9-u, 6*a+8+u]))
        for u in range(1, a + 1):
            legs.append(([14*a+24+u, 14*a+23-u, 13*a+22-u, 6*a+10-u, 5*a+8-u], [14*a+24+u, 2*u+1, 13*a+23+u, 7*a+13+2*u, 12*a+21+u]))
        legs.append(([12*a+21, 5*a+9, 2*a+5, 2*a+4, 2*a+3], [12*a+21, 7*a+12, 9*a+17, 7*a+13, 9*a+16]))
        legs.append(([14*a+24, 14*a+23, 13*a+22, 10*a+18, 6*a+10], [14*a+24, 1, 13*a+23, 3*a+5, 9*a+15]))
        legs.append(([15*a+25, 8*a+15, 6*a+12, 6*a+11, 5*a+8], [15*a+25, 7*a+10, 13*a+22, 7*a+11, 2*a+3]))
    return legs


def check(legs, K, L=5):
    """valid deal of K legs of length L: numbers and labels each exactly 1..m, every move equals
    |label difference|, the first move starts at the centre 0, numbers strictly decrease outward."""
    if len(legs) != K:
        return "leg count"
    m = K * L
    if any(len(n) != L or len(x) != L for n, x in legs):
        return "length"
    if sorted(v for n, _ in legs for v in n) != list(range(1, m + 1)):
        return "numbers"
    if sorted(v for _, x in legs for v in x) != list(range(1, m + 1)):
        return "labels"
    for n, x in legs:
        prev = 0
        for i in range(L):
            if abs(x[i] - prev) != n[i]:
                return "move"
            if i and n[i] >= n[i - 1]:
                return "decrease"
            prev = x[i]
    return None


if __name__ == "__main__":
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    Kmax = 3 * A + 5
    bad = [K for K in range(1, Kmax + 1) if check(deal(K), K)]
    print("K legs of length 5, K = 1..%d: %s" % (Kmax, "all valid" if not bad else "FAIL at K = %s" % bad[:10]))
