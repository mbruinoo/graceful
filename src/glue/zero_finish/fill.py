#!/usr/bin/env python3
"""Runs settle.py on every kernel at distance 3 that coverage.py still misses.   python3 fill.py EXE OUT TMAX DEPTH MS FILE..."""
from coverage import *
import settle as S, time
exe, out, tmax, dep, ms = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), [int(c) for c in sys.argv[5]]
load(sys.argv[6:]); o = open(out, 'a'); Tb = S.Table(exe, 2500, True); st = [0, 0, [], time.time(), dep]
for m in ms:
    A, B = all3(m)
    for nm, t in A+B: print('#', m, nm, flush=True); S.settle(Tb, t, o, tmax, 0, st)
print('settled', st[0], 'kernels', st[1], 'rows', round(time.time()-st[3]), 's')
