#!/usr/bin/env python3
"""Independent check of every scan line whose a* exceeds the coin-bound price: CP-SAT (sat.py, not dfs.cpp)
must find a block with a* leaves and prove there is none with a*-1 leaves.
Usage: crosscheck.py scanfile"""
import sys
sys.dont_write_bytecode = True
import sat
n_ok = n_bad = 0
for line in open(sys.argv[1]):
    f = line.split()
    m = int(f[0]); rest = tuple(int(x) for x in f[1:4]); price = int(f[4]); a = int(f[5])
    if a <= price:
        continue
    r1, _ = sat.solve(m, (a,) + rest, tlimit=600)
    r0, _ = sat.solve(m, (a - 1,) + rest, tlimit=600)
    ok = (r1 == 'SAT' and r0 == 'UNSAT')
    n_ok += ok; n_bad += (not ok)
    print(m, *rest, 'a*=', a, 'CP-SAT at a*:', r1, ' at a*-1:', r0, 'OK' if ok else 'DISAGREE', flush=True)
print('agree', n_ok, 'disagree/unknown', n_bad)
