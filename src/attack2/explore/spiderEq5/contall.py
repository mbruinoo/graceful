#!/usr/bin/env python3
"""Enumerate all continuum fat deals (cont.py model) for given L, weights, steps; JSON lines.
Usage: contall.py L w1,w2,.. steps [max] [S]"""
import sys, json
from ortools.sat.python import cp_model
import cont

L = int(sys.argv[1]); ws = [int(x) for x in sys.argv[2].split(",")]
steps = tuple(int(x) for x in sys.argv[3].split(","))
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
S = int(sys.argv[5]) if len(sys.argv) > 5 else 1
sols = []


def extra(md, V):
    for prev in sols:
        lits = []
        for g, lev in enumerate(prev):
            for j, (nlo, nhi, d, plo, phi, e) in enumerate(lev, 1):
                for line, lo in (("N", nlo), ("P", plo)):
                    b = md.NewBoolVar("")
                    md.Add(V[line, g, j]["lo"] == lo).OnlyEnforceIf(b)
                    md.Add(V[line, g, j]["lo"] != lo).OnlyEnforceIf(b.Not())
                    lits.append(b.Not())
        md.AddBoolOr(lits)


while len(sols) < mx:
    st, out = cont.solve(L, ws, S, steps, 600, 2, extra=extra)
    if st != "SAT":
        print("#", st, len(sols), file=sys.stderr)
        break
    sols.append(out)
    print(json.dumps(out), flush=True)
