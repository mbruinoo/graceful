#!/usr/bin/env python3
"""One arm with leaf filler, exhaustively: least a for a single broom / chair / fork / star3 at offset m.
By the reduction in REPORT.md (leaves only fill cells), a block exists iff the arm's labels lie in
[m+1, m+N] with its non-root edge lengths equal to its non-root labels; so a_min = (least possible top label of
the arm) - m - (number of arm vertices), where the top label is the largest label used by the arm.
Usage: single.py MMAX"""
import sys, itertools
sys.dont_write_bytecode = True
from branchy import SHAPES


def least_top(m, par, cap):
    n = len(par)
    best = None
    for labs in itertools.permutations(range(m + 1, cap + 1), n):
        top = max(labs)
        if best is not None and top >= best:
            continue
        nonroot = sorted(labs[v] for v in range(1, n))
        lens = sorted(abs(labs[v] - labs[par[v]]) for v in range(1, n))
        if lens == nonroot:
            best = top
    return best


MMAX = int(sys.argv[1])
for name, formula in (("fork", lambda m: m), ("star3", lambda m: m), ("broom", lambda m: 3 * m),
                      ("chair", lambda m: 2 * m - (m % 2))):
    row = []
    for m in range(0, MMAX + 1):
        t = least_top(m, SHAPES[name], 4 * m + 8)
        a = t - m - len(SHAPES[name])
        row.append(f"{a}{'' if a == formula(m) else '!'}")
    print(f"{name}: a_min for m = 0..{MMAX}: {' '.join(row)}   ('!' = differs from the stated formula)")
