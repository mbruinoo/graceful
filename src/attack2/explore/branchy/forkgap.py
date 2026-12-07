#!/usr/bin/env python3
"""The one open case for forks: k >= 2m+2 forks and NO leaves, k in the residues mod 4 where no perfect
Langford triple system exists (m even: k = 2,3 mod 4; m odd: k = 1,2 mod 4).  CP-SAT search.
Usage: forkgap.py MMAX KEXTRA [TLIMIT]  -> one line per (m, k): SAT with a block (checked), UNSAT or UNKNOWN."""
import sys
sys.dont_write_bytecode = True
from branchy import SHAPES, solve

MMAX, KX = int(sys.argv[1]), int(sys.argv[2])
TL = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
for m in range(0, MMAX + 1):
    bad = (2, 3) if m % 2 == 0 else (1, 2)
    for k in range(2 * m + 2, 2 * m + KX + 1):
        if k % 4 not in bad:
            continue
        st, sol = solve(m, [SHAPES["fork"]] * k, 0, tlimit=TL)
        s = " | ".join(",".join(map(str, lab)) for p, lab in sol) if sol else ""
        print(f"m={m} k={k} a=0 {st} {s}", flush=True)
