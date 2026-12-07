#!/usr/bin/env python3
"""sweep.py CONTJSONL start step p tl residues : run tp2 on every step-th continuum solution,
requiring (sum c + p) mod G in the given residues (comma list); print found solutions."""
import sys, json
import tp2
from beta2 import report
lines = [l for l in open(sys.argv[1]) if l.startswith("[")]
start, step, p, tl = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
res = [int(x) for x in sys.argv[6].split(",")]
for i in range(start, len(lines), step):
    cont = json.loads(lines[i]); G = len(cont); L = len(cont[0])
    def ex(md, c, wv, W):
        t = md.NewIntVar(0, 100, "")
        b = [md.NewBoolVar("") for r in res]
        md.AddExactlyOne(b)
        for bb, r in zip(b, res):
            md.Add(sum(c) + p == G * t + r).OnlyEnforceIf(bb)
    try:
        st, sol = tp2.solve(cont, [1] * G, L, p, 1, tl, rmax=4, extra=ex)
    except Exception as e:
        st, sol = "exc %s" % e, None
    print(i, st, flush=True)
    if sol:
        print("  c", sol["c"][:G], "K = %da+%d" % (G, sum(sol["c"][:G]) + p), "valid a:", report(sol, 0, 30), flush=True)
        print("SOL", i, json.dumps(sol), flush=True)
