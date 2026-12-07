#!/usr/bin/env python3
"""Explicit deal for the spider with K = 3a + 5 legs of length 5 (a >= 0), m = 15a + 25.

Each leg: its five numbers (largest first) and the five labels it visits.
  A_u, u = 1..a+1: numbers 10a+18+u, 10a+18-u, 9a+17-u, 6a+12+2u, 2u
                   labels  10a+18+u, 2u, 9a+17+u, 3a+5-u, 3a+5+u
  B_u, u = 1..a+1: numbers 11a+19+u, 6a+11+2u, 4a+8-u, 3a+7-u, 2u-1
                   labels  11a+19+u, 5a+8-u, 9a+16-2u, 6a+9-u, 6a+8+u
  C_u, u = 1..a  : numbers 14a+24+u, 14a+23-u, 13a+22-u, 6a+10-u, 5a+8-u
                   labels  14a+24+u, 2u+1, 13a+23+u, 7a+13+2u, 12a+21+u
  T1: numbers 12a+21, 5a+9, 2a+5, 2a+4, 2a+3     labels 12a+21, 7a+12, 9a+17, 7a+13, 9a+16
  T2: numbers 14a+24, 14a+23, 13a+22, 10a+18, 6a+10  labels 14a+24, 1, 13a+23, 3a+5, 9a+15
  T3: numbers 15a+25, 8a+15, 6a+12, 6a+11, 5a+8  labels 15a+25, 7a+10, 13a+22, 7a+11, 2a+3
Checked here from the definition only.  Usage: rule5_2.py AMAX
"""
import sys


def deal(a):
    legs = []
    for u in range(1, a + 2):
        legs.append(([10*a+18+u, 10*a+18-u, 9*a+17-u, 6*a+12+2*u, 2*u],
                     [10*a+18+u, 2*u, 9*a+17+u, 3*a+5-u, 3*a+5+u]))
    for u in range(1, a + 2):
        legs.append(([11*a+19+u, 6*a+11+2*u, 4*a+8-u, 3*a+7-u, 2*u-1],
                     [11*a+19+u, 5*a+8-u, 9*a+16-2*u, 6*a+9-u, 6*a+8+u]))
    for u in range(1, a + 1):
        legs.append(([14*a+24+u, 14*a+23-u, 13*a+22-u, 6*a+10-u, 5*a+8-u],
                     [14*a+24+u, 2*u+1, 13*a+23+u, 7*a+13+2*u, 12*a+21+u]))
    legs.append(([12*a+21, 5*a+9, 2*a+5, 2*a+4, 2*a+3], [12*a+21, 7*a+12, 9*a+17, 7*a+13, 9*a+16]))
    legs.append(([14*a+24, 14*a+23, 13*a+22, 10*a+18, 6*a+10], [14*a+24, 1, 13*a+23, 3*a+5, 9*a+15]))
    legs.append(([15*a+25, 8*a+15, 6*a+12, 6*a+11, 5*a+8], [15*a+25, 7*a+10, 13*a+22, 7*a+11, 2*a+3]))
    return legs


def check(legs, L=5):
    """valid deal: K legs of length L, numbers and labels each exactly 1..m, every move |label
    difference| equals the number, first move from the centre 0, numbers strictly decreasing."""
    m = sum(len(n) for n, _ in legs)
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
    bad = [a for a in range(0, A + 1) if check(deal(a))]
    print("K = 3a+5 legs of length 5, a = 0..%d (K = 5..%d): %s" % (A, 3 * A + 5, "all valid" if not bad else "FAIL at a = %s" % bad[:10]))
