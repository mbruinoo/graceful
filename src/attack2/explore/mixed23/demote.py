#!/usr/bin/env python3
"""Demotion Lemma test: in a block, the legs of length 3 carrying the top j first labels, (x1,x2,x3) -> (x3,x2).
Valid iff those j legs are the top j labels' legs, {|x1-x2|} = {x3} over them, and x3 > |x2-x3|.
Usage: demote.py MMAX TMAX  -- which j work for the explicit length-3 families."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3b")
from families3b import O, L4, L6, L8, F1, F2
from sat23 import is_block


def demotable(legs):
    L = sorted([list(l) for l in legs], key=lambda l: -l[0]); out = []
    for j in range(1, len(L) + 1):
        S = L[:j]
        if any(len(l) != 3 for l in S): break
        if sorted(abs(l[0] - l[1]) for l in S) == sorted(l[2] for l in S) and all(l[2] > abs(l[1] - l[2]) for l in S):
            out.append(j)
    return out


def demote(legs, j):
    L = sorted([list(l) for l in legs], key=lambda l: -l[0])
    return [[l[2], l[1]] for l in L[:j]] + L[j:]


if __name__ == "__main__":
    MM, TT = int(sys.argv[1]), int(sys.argv[2])
    for m in range(0, MM + 1):
        fams = {"F1": F1(m), "L4": L4(m), "L6": L6(m), "L8": L8(m)}
        if m >= 1: fams["F2"] = F2(m)
        for t in range(1, TT + 1): fams[f"O{t}"] = O(m, t)
        res = {}
        for name, B in fams.items():
            js = demotable(B)
            for j in js: assert is_block(m, demote(B, j))
            res[name] = js
        print(m, res)
