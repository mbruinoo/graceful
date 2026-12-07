#!/usr/bin/env python3
"""Resolve UNKNOWN entries of results.json with a+b >= 2m+1: first by the explicit families (mixed.py),
then by a longer CP-SAT run (4 workers).  Usage: resolve.py [time]"""
import json, sys
sys.dont_write_bytecode = True
from sat23 import solve, is_block
from mixed import block_odd, O_demoted, block_B, counts
tl = float(sys.argv[1]) if len(sys.argv) > 1 else 120
db = json.load(open("results.json"))
for key, v in list(db.items()):
    if v != "UNKNOWN": continue
    m, a, b, c = map(int, key.split(","))
    if a + b < 2*m + 1 or c: continue
    k, L = a + b, None
    if k == 2*m + 1: L = block_odd(m, a, b)
    elif a == 1 and b % 2 == 0: L = O_demoted(m, (b - 2*m)//2)
    else:
        j = (k - 2*m - 1)//2
        if (k - 2*m - 1) % 2 == 0 and 1 <= j <= m + 1 and a >= j and (b == j or (b > j and (a - j) % 2 == 0)):
            L = block_B(m, j, a, b)
    how = "explicit"
    if L is None:
        how = "CP-SAT"
        st, L = solve(m, a, b, 0, tl, 4, 7)
    if L is not None:
        assert is_block(m, L) and counts(L) == (a, b)
        db = json.load(open("results.json")); db[key] = L; json.dump(db, open("results.json", "w"))
    print(m, a, b, "SAT" if L else "UNKNOWN", how, flush=True)
