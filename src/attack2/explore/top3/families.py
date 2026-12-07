#!/usr/bin/env python3
"""Explicit families of top blocks of legs of length 3, and a checker from the definition.
A leg is (x1, x2, x3): labels going outward from the centre 0.
Usage: python3 families.py [MMAX]   checks every family for m = 1..MMAX (default 200)."""
import sys
sys.dont_write_bytecode = True


def is_block(m, k, legs):
    """From the definition: k legs; labels {x1,x2,x3} = m+1..m+3k once each; lengths
    {x1, |x1-x2|, |x2-x3|} = m+1..m+3k once each; x1 > |x1-x2| > |x2-x3| on every leg."""
    if len(legs) != k:
        return False
    R = list(range(m + 1, m + 3 * k + 1))
    labs, lens = [], []
    for leg in legs:
        if len(leg) != 3:
            return False
        x1, x2, x3 = leg
        l1, l2, l3 = abs(x1 - 0), abs(x1 - x2), abs(x2 - x3)
        if not (l1 > l2 > l3):
            return False
        labs += [x1, x2, x3]
        lens += [l1, l2, l3]
    return sorted(labs) == R and sorted(lens) == R


# ---------------------------------------------------------------- k = 2m+1 (band rotation)
def delta(x, m):
    """Theorem 13's delta on [-m, m]."""
    return -x - m if x <= 0 else m + 1 - x


def F1(m):
    """k = 2m+1.  Bands B = [m+1,3m+1], C = [3m+2,5m+2], A = [5m+3,7m+3] (width K = 2m+1).
    For x in [-m, m]: b = 2m+1+delta(x), c = 4m+2+x, a = c + K; then
    L3 = c - b = 2m+1+tau(x) runs over B and L2 = a - b = 4m+2+tau(x) over C (tau = x - delta).
    Legs are tuples (x1, x2, x3) = (a, b, c)."""
    K = 2 * m + 1
    legs = []
    for x in range(-m, m + 1):
        b = 2 * m + 1 + delta(x, m)      # B = K + W shifted: values m+1..3m+1
        c = 4 * m + 2 + x                # C = 2K + W: values 3m+2..5m+2
        legs.append((c + K, b, c))
    return K, legs


# ---------------------------------------------------------------- k = 2m+2
def F2(m):
    k = 2 * m + 2
    legs = []
    for i in range(1, m + 1):
        legs.append((6 * m + 8 - i, m + i, 3 * m + 3 + 2 * i))
    legs.append((5 * m + 7, 2 * m + 1, 5 * m + 6))
    legs.append((3 * m + 4, 2 * m + 2, 3 * m + 3))
    for j in range(1, m):
        legs.append((7 * m + 7 - j, 2 * m + 2 + j, 3 * m + 4 + 2 * j))
    legs.append((5 * m + 5, 3 * m + 2, 5 * m + 4))
    return k, legs


FAMILIES = {"F1 (k=2m+1)": F1, "F2 (k=2m+2)": F2}

if __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for name, F in FAMILIES.items():
        bad = [m for m in range(1, MMAX + 1) if not is_block(m, *F(m))]
        print(f"{name}: m=1..{MMAX}: {'all valid' if not bad else 'FAIL at ' + str(bad[:10])}")
