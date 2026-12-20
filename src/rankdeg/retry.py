#!/usr/bin/env python3
"""Re-solve TIMEOUT instances from a gsat.py hunt log: first as the complement-reversal
b'_j = M-1-b_{M-1-j} (GRAPHICAL.md 2c; t_d -> M-d-t_d maps solutions back), then directly, each with a longer limit.
python3 retry.py hunt.log timelimit"""
import sys, ast
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gsat import solve, degs, eg
tl = float(sys.argv[2])
for line in open(sys.argv[1]):
    if not line.startswith('TIMEOUT'): continue
    _, fam, M, rest = line.split(' ', 3)
    b = ast.literal_eval(rest.strip()); M = len(b)
    bp = [M - 1 - b[M - 1 - j] for j in range(M)]
    r, t = solve(bp, tl)
    how = 'complement-reversal'
    if r == 'sol':
        t = [0] + [M - d - t[d] for d in range(1, M)]
    else:
        r, t = solve(b, tl); how = 'direct'
    if r == 'sol': assert degs(t, M) == b
    print(fam, M, 'b0..', b[:3], r, how, flush=True)
