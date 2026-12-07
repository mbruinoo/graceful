#!/usr/bin/env python3
"""Every multiset of k legs (each >= 2) at offset m, N in [N0, N1], that the coin bound allows:
run ./tbl (exhaustive DFS, compile: g++ -O2 -o tbl ../topL/tbl.cpp) with a time cap, then CP-SAT (../topL/sat.py) on a timeout.
Usage: scan.py m k N0 N1 [TBL_SECONDS] [SAT_SECONDS] [WORKERS]
Prints one line per allowed multiset: N slack status legs."""
import sys, subprocess, os
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
m, k, N0, N1 = map(int, sys.argv[1:5])
T1 = float(sys.argv[5]) if len(sys.argv) > 5 else 30
T2 = float(sys.argv[6]) if len(sys.argv) > 6 else 300
W = sys.argv[7] if len(sys.argv) > 7 else '4'
for N in range(max(N0, 2 * k), N1 + 1):
    for ls in parts(N, k, 2):
        E = sum(l % 2 == 0 for l in ls); O = k - E
        sl = (k - 1) * (N - k) + E * O - 2 * m * (N - k)
        if sl < 0: continue
        try:
            out = subprocess.run([here + '/tbl', str(m)] + list(map(str, ls)), capture_output=True, text=True, timeout=T1).stdout
            st = out.split()[0]; how = 'tbl'
        except subprocess.TimeoutExpired:
            out = subprocess.run(['python3', here + '/../topL/sat.py', str(m)] + list(map(str, ls)) + ['--t', str(T2), '--w', W],
                                 capture_output=True, text=True).stdout
            st = out.split()[0]; how = 'sat'
        print(N, sl, st, how, ' '.join(map(str, ls)), out.strip()[3:].strip() if st == 'SAT' else '', flush=True)
