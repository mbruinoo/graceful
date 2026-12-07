#!/usr/bin/env python3
"""Solver ladders (top3c model) for larger m; stored in bases.json (legs, checked by mycheck)."""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ladder import solve
from mycheck import is_block, is_split
tl = float(sys.argv[1]); fn = "bases.json"
db = json.load(open(fn)) if os.path.exists(fn) else {}
for m in map(int, sys.argv[2:]):
    h = m+2 if m % 2 else m+3
    key = f"{m},{h}"
    if key in db: continue
    st, vals, legs = solve(m, h, tl, workers=4)
    print(m, h, st, flush=True)
    if legs:
        assert is_block(m, 3*h, legs) and is_split(legs, m+2*h)
        db[key] = [list(l) for l in legs]; json.dump(db, open(fn, "w"))
