#!/usr/bin/env python3
"""Route 2 (layering) tests.  A general length-3 block (any directions) in which the pairs
(x2, x3) form a generalised length-2 structure on the interval S = [M+1, M+2k]:
labels {x2, x3} = S, {|x2 - x3|} = {x3}, {|x1 - x2|} = {x2}  (so the first labels are I \\ S).
Usage: layer.py m k M [time] [opt]   opt=1: {L3}={x3},{L2}={x2};  opt=2: {L3}={x2},{L2}={x3}"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3")
from sat3 import solve, check

m, k, Mo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
opt = int(sys.argv[5]) if len(sys.argv) > 5 else 1
j3, j2 = (2, 1) if opt == 1 else (1, 2)
S = set(range(Mo + 1, Mo + 2 * k + 1))
U = [v for v in range(m + 1, m + 3 * k + 1) if v not in S]


def extra(M, x, L2, L3, s2, s3):
    for i in range(k):
        M.AddAllowedAssignments([x[i][0]], [[u] for u in U])
        M.Add(x[i][1] >= Mo + 1); M.Add(x[i][1] <= Mo + 2 * k)
        M.Add(x[i][2] >= Mo + 1); M.Add(x[i][2] <= Mo + 2 * k)
    # {L3} = {x3}, {L2} = {x2}: equal multisets via AllDifferent + element-wise inclusion
    for i in range(k):
        z = [M.NewBoolVar("") for j in range(k)]
        for j in range(k):
            M.Add(L3[i] == x[j][j3]).OnlyEnforceIf(z[j])
        M.AddBoolOr(z)
        w = [M.NewBoolVar("") for j in range(k)]
        for j in range(k):
            M.Add(L2[i] == x[j][j2]).OnlyEnforceIf(w[j])
        M.AddBoolOr(w)


st, legs = solve(m, k, "**", tl, 4, extra)
print(m, k, Mo, opt, st)
if legs:
    assert check(m, k, legs)
    for l in legs: print(l)
