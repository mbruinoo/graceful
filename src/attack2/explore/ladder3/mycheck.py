#!/usr/bin/env python3
"""Own checker, written from the definition.
Top block of k legs of length 3 at offset m: k triples (x1,x2,x3) whose 3k labels are exactly m+1..m+3k,
whose 3k lengths x1, |x1-x2|, |x2-x3| are exactly m+1..m+3k, with x1 > |x1-x2| > |x2-x3|.
Split T: every non-centre edge (x1x2, x2x3) has length > T iff its two ends lie on opposite sides of T."""
import sys
sys.dont_write_bytecode = True

def is_block(m, k, legs):
    if len(legs) != k: return False
    labs = []; lens = []
    for (x1, x2, x3) in legs:
        l1, l2, l3 = x1, abs(x1 - x2), abs(x2 - x3)
        if not (l1 > l2 > l3): return False
        labs += [x1, x2, x3]; lens += [l1, l2, l3]
    want = list(range(m + 1, m + 3 * k + 1))
    return sorted(labs) == want and sorted(lens) == want

def is_split(legs, T):
    for (x1, x2, x3) in legs:
        for u, v in ((x1, x2), (x2, x3)):
            if (abs(u - v) > T) != ((u > T) != (v > T)): return False
    return True

def insert(legs, T, top):
    s = 3 * len(top)
    return [tuple(v + s if v > T else v for v in l) for l in legs] + [tuple(l) for l in top]

def delta(x, g): return -x - g if x <= 0 else g + 1 - x

def fatten(legs, g):
    w = 2 * g + 1; out = []
    for (a, b, c) in legs:
        for i in range(-g, g + 1):
            d1 = delta(i, g); d2 = delta(d1, g)
            out.append((w * a + i, w * b + d1, w * c + d2))
    return out

# the two top families used for insertion (README Thm 15.2), retyped here
def F1(m):
    K = 2 * m + 1
    d = lambda x: -x - m if x <= 0 else m + 1 - x
    return [(4*m + 2 + x + K, 2*m + 1 + d(x), 4*m + 2 + x) for x in range(-m, m + 1)]

def O(m, t):
    L = []
    for i in range(1, m + 1): L.append((6*m + 3 + 5*t - i, m + t + i, 4*m + 2 + 3*t - i))
    for i in range(1, m + t): L.append((7*m + 2 + 6*t - i, 2*m + 2 + 2*t + i, 5*m + 1 + 4*t - i))
    for j in range(1, t + 1): L.append((5*m + 4*t + 1 + j, 2*m + 2*t + 2 - j, m + j))
    L.append((7*m + 6*t + 2, 2*m + 2*t + 2, 5*m + 4*t + 1))
    L.append((7*m + 6*t + 3, 2*m + t + 1, 5*m + 5*t + 2))
    return L

def odd_top(T, k):
    """explicit top block at offset T with odd k >= 2T+1 legs"""
    return F1(T) if k == 2 * T + 1 else O(T, (k - 2 * T - 1) // 2)
