#!/usr/bin/env python3
"""Re-solve single cases with a longer CP-SAT time limit.  Usage: recheck.py TLIMIT SHAPE:m:k:a [...]"""
import sys
sys.dont_write_bytecode = True
from branchy import SHAPES, solve

TL = float(sys.argv[1])
for spec in sys.argv[2:]:
    s, m, k, a = spec.split(":")
    m, k, a = int(m), int(k), int(a)
    st, sol = solve(m, [SHAPES[s]] * k, a, tlimit=TL)
    txt = " | ".join(",".join(map(str, lab)) for p, lab in sol if len(p) > 1) if sol else ""
    print(f"{s} m={m} k={k} a={a}: {st} {txt}", flush=True)
