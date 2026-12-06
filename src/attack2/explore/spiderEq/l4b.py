#!/usr/bin/env python3
"""L = 4, level windows, x2 = 2s-1; only up-down and down-up legs (types given by a predicate),
regularity objective.  Usage: l4b.py K time"""
import sys
from ortools.sat.python import cp_model
from lvlsat import solve, check
from regsat import extra_reg
K = int(sys.argv[1]); tl = float(sys.argv[2])
mode = sys.argv[3] if len(sys.argv) > 3 else "noUU"
def ex(md, w, x, up):
    for s in range(K):
        md.Add(w[s][2] == 3 * K - s)
        if mode == "noUU":
            md.AddBoolOr([up[s][3].Not(), up[s][4].Not()])
            md.AddBoolOr([up[s][3], up[s][4]])
    extra_reg(md, w, x, up)
st, legs = solve(K, 4, 0, "level", tl, extra=ex)
print(K, st, legs and check(legs))
if legs:
    for j in range(4):
        print("w%d" % (j + 1), [l[j][0] for l in legs])
    for j in range(4):
        sg = ["+" if (l[j][1] - (l[j-1][1] if j else 0)) > 0 else "-" for l in legs]
        print("s%d" % (j + 1), "".join(sg), " x", [l[j][1] for l in legs])
