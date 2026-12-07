"""For odd m and each class e: which class T (with k >= 2m+1) have an infeasible LP relaxation
(then no class block exists at that T; scipy/HiGHS, independent of CP-SAT).
usage: python3 lpscan.py m1,m2,... span"""
import sys
from lpcert import phase1
import tb5
ms = [int(x) for x in sys.argv[1].split(',')]; span = int(sys.argv[2])
for m in ms:
    for e in tb5.classes(m):
        out = []
        T = 1
        while tb5.kof(m, e, T) < 2*m + 1 or T % 3 != (-e) % 3: T += 1
        for TT in range(T, T + 3*span, 3):
            res, _, _ = phase1(m, tb5.kof(m, e, TT), TT)
            out.append((TT, 'inf' if res.fun > 1e-7 else 'feas'))
        firstfeas = next((t for t, s in out if s == 'feas'), None)
        lastinf = max([t for t, s in out if s == 'inf'], default=None)
        print(f"m={m} e={e}: LP-infeasible class T: {[t for t, s in out if s == 'inf']}; first LP-feasible T {firstfeas} (k={tb5.kof(m, e, firstfeas) if firstfeas else None}); scanned to T={out[-1][0]}", flush=True)
