#!/usr/bin/env python3
"""All-DU top blocks of legs of length 3: each leg is a triple b < c < a (labels: first a, then b, then c),
lengths a, a-b, c-b.  Conditions: triples partition I = [m+1, m+3k], and {a-b} u {c-b} = {b} u {c}.
Usage: python3 du.py m k [--bbottom] [--time T]   (--bbottom: the b's are the k smallest labels)"""
import sys
sys.dont_write_bytecode = True
import argparse
from sat3 import solve, check


def run(m, k, bbottom=False, tl=60, workers=8, more=None):
    def extra(M, x, L2, L3, s2, s3):
        if bbottom:
            for i in range(k):
                M.Add(x[i][1] <= m + k)
        if more: more(M, x, L2, L3, s2, s3)
    return solve(m, k, "DU", tl, workers, extra)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int)
    ap.add_argument("--bbottom", action="store_true"); ap.add_argument("--time", type=float, default=60)
    a = ap.parse_args()
    st, legs = run(a.m, a.k, a.bbottom, a.time)
    print(st)
    if legs:
        assert check(a.m, a.k, legs)
        for x1, x2, x3 in sorted(legs, key=lambda l: l[1]):
            print(f"b={x2:4d} c={x3:4d} a={x1:4d}   a-b={x1-x2:4d} c-b={x3-x2:4d}")
