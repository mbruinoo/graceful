#!/usr/bin/env python3
"""Splits of a top block of legs of any lengths: T is a split if every move y = x +- L (written as an
addition: bigger = smaller + L) has as many summands above T as results above T.
Hole insertion (same argument as README section 15 for length 2): shifting every label and length > T by 3j
and putting any top block of j legs of length 3 at offset T into [T+1, T+3j] gives a block with k+j legs."""
import sys
sys.dont_write_bytecode = True


def equations(leg):
    eq = []; prev = 0
    for x in leg:
        L = abs(x - prev)
        if prev > 0:
            big, small = max(x, prev), min(x, prev)
            eq.append((big, small, L))   # big = small + L
        prev = x
    return eq


def splits(m, legs):
    top = max(max(l) for l in legs)
    eqs = [e for l in legs for e in equations(l)]
    return [T for T in range(m, top + 1)
            if all((y > T) == ((x > T) + (L > T)) for y, x, L in eqs)]


def insert(m, legs, T, legs2):
    """legs2: top block at offset T with j legs (labels T+1..T+3j)."""
    j3 = sum(len(l) for l in legs2)
    sh = lambda v: v + j3 if v > T else v
    return [tuple(sh(v) for v in l) for l in legs] + [tuple(l) for l in legs2]

if __name__ == "__main__":
    from families import FAMILIES
    for name, F in FAMILIES.items():
        for m in range(1, 7):
            k, legs = F(m)
            print(name, m, k, splits(m, legs))
