"""Exhaustive over hub-size multisets: which B(M_1..M_J) have a centre-0 growth placement.
Usage: python3 sweep.py J MMAX SECS"""
import sys, itertools, time
from bsat import solve
J, MM, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
none, unk = [], []
n = 0
for Ms in itertools.combinations_with_replacement(range(1, MM + 1), J):
    Ms = sorted(Ms, reverse=True); n += 1
    r = solve(Ms, secs)
    if r is None: none.append(Ms)
    elif r == "UNKNOWN": unk.append(Ms)
print("J=%d MMAX=%d tested=%d none=%s unknown=%s" % (J, MM, n, none, unk), flush=True)
