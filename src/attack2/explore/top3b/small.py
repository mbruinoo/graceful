#!/usr/bin/env python3
"""Exhaustive enumeration of top blocks of G legs of length 3 at offset mu (small cases),
with their splits.  Usage: small.py mu G"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3")
from splits import splits
from itertools import permutations


def blocks(mu, G):
    N = 3 * G; lo, hi = mu + 1, mu + N
    out = []
    used_l = set(); used_n = set()
    legs = []

    def rec():
        if len(legs) == G:
            out.append(list(legs)); return
        # first label of next leg: largest unused label that is a first label?  enumerate legs with x1 decreasing
        last = legs[-1][0] if legs else hi + 1
        for x1 in range(min(last - 1, hi), lo - 1, -1):
            if x1 in used_l or x1 in used_n: continue
            for x2 in range(lo, hi + 1):
                if x2 in used_l or x2 == x1: continue
                L2 = abs(x1 - x2)
                if not (L2 < x1) or L2 in used_n or L2 == x1 or not (lo <= L2 <= hi): continue
                for x3 in range(lo, hi + 1):
                    if x3 in used_l or x3 in (x1, x2): continue
                    L3 = abs(x2 - x3)
                    if not (L3 < L2) or L3 in used_n or L3 in (x1, L2) or not (lo <= L3 <= hi): continue
                    used_l.update((x1, x2, x3)); used_n.update((x1, L2, L3)); legs.append((x1, x2, x3))
                    rec()
                    legs.pop(); used_l.difference_update((x1, x2, x3)); used_n.difference_update((x1, L2, L3))
    rec()
    return out


if __name__ == "__main__":
    mu, G = int(sys.argv[1]), int(sys.argv[2])
    bs = blocks(mu, G)
    top = mu + 3 * G
    best = None
    for b in bs:
        sp = [t for t in splits(mu, b) if mu < t < top]
        if sp and (best is None or min(sp) < best[0]): best = (min(sp), b)
    print(f"offset {mu}, {G} legs: {len(bs)} blocks; lowest split below the top:", best)
