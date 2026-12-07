#!/usr/bin/env python3
"""Own checker from the definition (top block of k legs of length 3 at offset m) and split finder."""
import sys
sys.dont_write_bytecode = True


def is_block(m, k, legs):
    if len(legs) != k: return False
    want = set(range(m + 1, m + 3 * k + 1))
    labs, lens = [], []
    for leg in legs:
        x1, x2, x3 = leg
        n1, n2, n3 = x1, abs(x1 - x2), abs(x2 - x3)
        if not (n1 > n2 > n3 > 0): return False
        labs += [x1, x2, x3]; lens += [n1, n2, n3]
    return sorted(labs) == sorted(want) and sorted(lens) == sorted(want) and len(set(labs)) == 3 * k


def splits(m, legs):
    """T is a split iff every non-centre bracket has length > T exactly when it straddles T."""
    top = max(max(l) for l in legs)
    out = []
    for T in range(m, top + 1):
        ok = True
        for x1, x2, x3 in legs:
            for u, v in ((x1, x2), (x2, x3)):
                if (abs(u - v) > T) != ((u > T) != (v > T)): ok = False; break
            if not ok: break
        if ok: out.append(T)
    return out


def insert(legs, T, legs2):
    """Hole insertion: shift every label > T by 3*len(legs2), add legs2 (a block at offset T)."""
    s = 3 * len(legs2)
    return [tuple(v + s if v > T else v for v in l) for l in legs] + [tuple(l) for l in legs2]
