#!/usr/bin/env python3
"""Fattening of top blocks of legs of length 3 (top-block form of README Theorem 13).
A top block at offset mu with G legs and any h >= 0 (w = 2h+1) give a top block at offset
w*mu + h with w*G legs: leg (x1, x2, x3) and i in [-h, h] give (w*x1 + i, w*x2 + d(i), w*x3 + d(d(i))),
d = Theorem 13's delta on [-h, h].
Base blocks at offset 0 (G = 1, 3..8) are stored here (found by small.py / CP-SAT, checked).
Usage: fatten.py MMAX   checks every fattened line inside the window for every m <= MMAX."""
import sys
sys.dont_write_bytecode = True
from check import is_block

BASE0 = {  # offset-0 blocks: valid deals of the spider with G legs of length 3, centre 0
    1: [(3, 1, 2)],
    3: [(9, 3, 2), (8, 1, 6), (4, 7, 5)],
    4: [(12, 4, 9), (11, 7, 5), (10, 1, 8), (6, 3, 2)],
    5: [(15, 5, 12), (14, 1, 13), (11, 7, 10), (9, 4, 6), (8, 2, 3)],
    6: [(18, 3, 6), (17, 9, 5), (16, 10, 15), (14, 7, 8), (13, 4, 2), (12, 1, 11)],
    7: [(21, 16, 12), (20, 4, 11), (19, 8, 2), (18, 10, 9), (17, 7, 5), (15, 6, 3), (14, 1, 13)],
    8: [(24, 1, 14), (22, 19, 17), (21, 2, 10), (20, 3, 8), (18, 4, 11), (16, 7, 6), (15, 9, 5), (12, 23, 13)],
}


def delta(x, h):
    return -x - h if x <= 0 else h + 1 - x


def fatten(legs, h):
    w = 2 * h + 1
    out = []
    for (x1, x2, x3) in legs:
        for i in range(-h, h + 1):
            d1 = delta(i, h); d2 = delta(d1, h)
            out.append((w * x1 + i, w * x2 + d1, w * x3 + d2))
    return out


def base0(G):
    if G in BASE0: return BASE0[G]
    from ortools.sat.python import cp_model
    sys.path.insert(0, "../top3")
    from sat3 import build
    M, x = build(0, G)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 60; S.parameters.num_workers = 4
    r = S.Solve(M)
    assert r in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    legs = [tuple(S.Value(v) for v in l) for l in x]
    assert is_block(0, G, legs)
    BASE0[G] = legs
    return legs


if __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for G in [1] + list(range(3, 9)):
        b = base0(G)
        assert is_block(0, G, b)
        print("base G=%d:" % G, b)
    bad = 0; cnt = 0
    for m in range(1, MMAX + 1):
        for G in [1] + list(range(3, 9)):
            k = (2 * m + 1) * G
            if k > 16 * m + 7: continue
            legs = fatten(BASE0[G], m)
            cnt += 1
            if not is_block(m, k, legs): bad += 1; print("FAIL", m, G)
    print(f"fattened lines k=(2m+1)G, G in {{1,3..8}}, k <= 16m+7, m <= {MMAX}: {cnt} blocks, {bad} failures")
