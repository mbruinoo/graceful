"""J = 1: the hole bound is vacuous; are there all-same-side cores with A >= 12?"""
import sys; sys.path.insert(0, '.')
from qcore import *
from qsat import build, solve
for A in (12, 13, 16, 20):
    m, ex = build(1, A, 1, 0)
    sv, st = solve(m, 20, workers=1)
    core = ex(sv) if st in ("OPTIMAL", "FEASIBLE") else None
    print("J=1 A=%d q=1 n=0" % A, st, core, check(1, A, 1, core) if core else "")
