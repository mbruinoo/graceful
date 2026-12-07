#!/usr/bin/env python3
"""Stored frame-Phi blocks with exactly c(m) legs (from framescan_opt.out, found by CP-SAT, m = 3..40) plus the
three small bases (0,0,1), (1,2,1), (2,4,1); each is re-checked from the definition and for the frame, then
lifted (lift.py) while m <= MMAX; every lifted block is checked from the definition and compared with c(m)."""
import sys, ast
sys.dont_write_bytecode = True
from lift import lift, to_legs, in_frame, from_legs
from family import check
from emcheck import cfloor
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
bases = {0: [(3, 1, 2)], 1: [(6, 2), (8, 3, 5), (7, 4)], 2: [(9, 3), (12, 4), (10, 5, 8), (13, 6), (11, 7)]}
best = {}
for line in open("framescan_opt.out"):
    if line.startswith("   block"):
        _, m, E, O, rest = line.split(None, 4)
        m, E = int(m), int(E)
        if m not in best or E - m < best[m][0]:
            best[m] = (E - m, ast.literal_eval(rest.strip()))
for m, (v0, legs) in best.items():
    if v0 <= 2: bases[m] = legs
covered = {}; nblocks = 0
for m0, legs in sorted(bases.items()):
    m = m0; sig, tip = from_legs(m, legs)
    assert in_frame(m, sig, tip) and check(m, to_legs(m, sig, tip)) is None
    v0 = len(sig) - 2 * len(tip) - m + len(tip)
    assert 0 <= v0 <= 2
    if m >= 3:
        assert len(sig) == cfloor(m); covered.setdefault(m, "stored")
    while True:
        m, sig, tip = lift(m, sig, tip)
        if m > MMAX: break
        L = to_legs(m, sig, tip); nblocks += 1
        assert check(m, L) is None and in_frame(m, sig, tip), m
        assert len(L) == cfloor(m), (m0, m)
        covered.setdefault(m, f"lift of m={m0}")
lifted = sorted(m for m, s in covered.items() if s != "stored")
print(f"{len(bases)} bases; {nblocks} lifted blocks checked (m <= {MMAX}), all with exactly c(m) legs")
print("lifted offsets:", lifted)
rot3 = [m for m in range(3, MMAX + 1) if 2 * (-(-(6 * m + 3) // 7)) == cfloor(m)]
expl = sorted(set(lifted) | set(rot3))
print("explicit families (lift orbits + Rot3) meet c(m) at", len([x for x in expl if x <= 300]), "offsets m <= 300 and",
      len(expl), f"offsets m <= {MMAX}")
