#!/usr/bin/env python3
"""Solver ladders for larger m using the chain-2 restriction (inv.py 'set' mode); stored in bases.json."""
import sys, json, os
sys.dont_write_bytecode = True
from inv import run
sys.path.insert(0, "../top3c")
from ladder import legs_of
from mycheck import is_block, is_split
tl = float(sys.argv[1]); fn = "bases.json"
for m in map(int, sys.argv[2:]):
    db = json.load(open(fn)) if os.path.exists(fn) else {}
    h = m+2 if m % 2 else m+3
    key = f"{m},{h}"
    if key in db: continue
    st, v = run(m, h, "set", tl)
    print(m, h, st, flush=True)
    if v:
        legs = legs_of(m, h, *v)
        assert is_block(m, 3*h, legs) and is_split(legs, m+2*h)
        db[key] = [list(l) for l in legs]; json.dump(db, open(fn, "w"))
