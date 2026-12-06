#!/usr/bin/env python3
"""L = 4, level windows, with w1 = 3K+s, w2 = 3K+1-s (so x2 = 2s-1).  Search levels 3, 4.
Usage: l4odd.py K [time] [reg]"""
import sys
from ortools.sat.python import cp_model
from lvlsat import solve, check
from regsat import extra_reg

K = int(sys.argv[1]); tl = float(sys.argv[2]) if len(sys.argv) > 2 else 30
reg = len(sys.argv) > 3
def ex(md, w, x, up):
    for s in range(K):
        md.Add(w[s][2] == 3 * K - s)   # s is 0-based: 3K+1-(s+1)
    if reg:
        extra_reg(md, w, x, up)
st, legs = solve(K, 4, 0, "level", tl, extra=ex)
print(K, st, legs and check(legs))
if legs:
    for j in range(4):
        print("w%d" % (j + 1), [l[j][0] for l in legs])
    for j in range(4):
        sg = ["+" if (l[j][1] - (l[j-1][1] if j else 0)) > 0 else "-" for l in legs]
        print("s%d" % (j + 1), "".join(sg), " x", [l[j][1] for l in legs])
