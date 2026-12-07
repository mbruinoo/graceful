#!/usr/bin/env python3
"""Explicit deal for the spider with K = 2a + 4 legs of length 4 (a >= 0), m = 8a + 16.

Each leg is listed as its four numbers; the moves are read off from the labels.
  A_u, u = 1..a   : numbers 4a+9+u, 4a+7-u, 3a+5-u, 2u+1     labels 4a+9+u, 2u+2, 3a+7+u, 3a+6-u
  B_v, v = 1..a+1 : numbers 7a+14+v, 7a+13-v, 6a+11-v, 2v    labels 7a+14+v, 2v+1, 6a+12+v, 6a+12-v
  T1              : numbers 4a+9, 4a+7, 3a+5, 2a+3            labels 4a+9, 2, 3a+7, 5a+10
  T2              : numbers 7a+14, 7a+13, 6a+11, 3a+6         labels 7a+14, 1, 6a+12, 3a+6
  T3              : numbers 8a+16, 4a+8, 2a+4, 1              labels 8a+16, 4a+8, 2a+4, 2a+5
Checked here from the definition of a deal only (numbers, labels, moves recomputed).
Usage: rule4even.py AMAX
"""
import sys


def deal(a):
    legs = []
    for u in range(1, a + 1):
        legs.append([4*a+9+u, 4*a+7-u, 3*a+5-u, 2*u+1])
    for v in range(1, a + 2):
        legs.append([7*a+14+v, 7*a+13-v, 6*a+11-v, 2*v])
    legs.append([4*a+9, 4*a+7, 3*a+5, 2*a+3])
    legs.append([7*a+14, 7*a+13, 6*a+11, 3*a+6])
    legs.append([8*a+16, 4*a+8, 2*a+4, 1])
    return legs


def valid(legs):
    """numbers -> is there a choice of directions making a valid deal?  Directions are forced
    greedily here only through the stated labels, so we recompute them independently:
    try both directions at each step and require exactly the label set 1..m (DFS per leg is
    not needed: we test the stated direction pattern recovered from the rule's labels)."""
    m = sum(len(l) for l in legs)
    nums = sorted(x for l in legs for x in l)
    if nums != list(range(1, m + 1)):
        return False, "numbers"
    seen = set()
    for l in legs:
        if any(l[i] <= l[i + 1] for i in range(len(l) - 1)):
            return False, "not decreasing"
    return True, None


def labels(a):
    out = []
    for u in range(1, a + 1):
        out.append([4*a+9+u, 2*u+2, 3*a+7+u, 3*a+6-u])
    for v in range(1, a + 2):
        out.append([7*a+14+v, 2*v+1, 6*a+12+v, 6*a+12-v])
    out.append([4*a+9, 2, 3*a+7, 5*a+10])
    out.append([7*a+14, 1, 6*a+12, 3*a+6])
    out.append([8*a+16, 4*a+8, 2*a+4, 2*a+5])
    return out


def check(a):
    legs, labs = deal(a), labels(a)
    m = 8 * a + 16
    ok, why = valid(legs)
    if not ok:
        return why
    if sorted(x for l in labs for x in l) != list(range(1, m + 1)):
        return "labels"
    for n, x in zip(legs, labs):
        prev = 0
        for w, y in zip(n, x):
            if abs(y - prev) != w:
                return "move"
            prev = y
        if x[0] != n[0]:
            return "first move"
    return None


if __name__ == "__main__":
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    bad = [a for a in range(0, A + 1) if check(a)]
    print("K = 2a+4 legs of length 4, a = 0..%d: %s" % (A, "all valid" if not bad else "FAIL at a = %s" % bad[:10]))
