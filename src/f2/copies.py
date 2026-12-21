#!/usr/bin/env python3
"""copies.py: two small trees (equal or not) on c instead of two stars, 1 or 2 spares, at most 14 dots; every graceful line (out/fam)."""
import itertools, subprocess
P = {"leg2": "(())", "leg3": "((()))", "leg4": "(((())))", "st2": "(()())", "st3": "(()()())", "cat": "(()(()))", "y": "((()()))", "sp22": "((())(()))", "sp12": "(()()(()))"}
for j in (1, 2):
    inp = ""
    for p, q in itertools.combinations_with_replacement(P, 2):
        t = "(" + "()"*j + "(" + P[p] + P[q] + "))"
        if t.count("(") <= 14: inp += "%s+%s %s\n" % (p, q, t)
    R = [l.split() for l in subprocess.run(["out/fam"], input=inp, capture_output=True, text=True).stdout.splitlines()]; g = lambda w, k: int(w[w.index(k)+1])
    print("spares", j, "pairs", len(R), "| no universal line, buildable:", [w[0] for w in R if not g(w, "univ_b")], "| rest graceful:", [w[0] for w in R if not g(w, "univ_g")], "| LAST fails:", [w[0] for w in R if g(w, "last_b") < g(w, "orbits")])
