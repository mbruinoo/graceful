#!/usr/bin/env python3
"""Perfect ladders (k = 3h odd, split T = m + 2h) by CP-SAT for small m, stored in ladders.json;
then hole insertion of F1/O at offset T, every resulting even k checked from the definition."""
import sys, json, os
sys.dont_write_bytecode = True
from ladder import solve
from check import is_block, splits, insert
sys.path.append("../top3b")
import families3b as F
tl = float(sys.argv[1]); M = int(sys.argv[2])
fn = "ladders.json"
db = json.load(open(fn)) if os.path.exists(fn) else {}
for m in range(1, M + 1):
    h = m + 2 if m % 2 else m + 3
    key = f"{m},{h}"
    if key not in db:
        st, vals, legs = solve(m, h, tl)
        if not legs: print(m, h, st, flush=True); continue
        db[key] = legs; json.dump(db, open(fn, "w"))
    legs = [tuple(l) for l in db[key]]; T = m + 2 * h
    assert is_block(m, 3 * h, legs) and T in splits(m, legs)
    ks = []
    for t in range(0, 6):
        top = F.F1(T) if t == 0 else F.O(T, t)
        top = top[1] if isinstance(top, tuple) else top
        big = insert(legs, T, top)
        assert is_block(m, len(big), big); ks.append(len(big))
    print(f"m={m} h={h} T={T} ladder k={3*h}; inserted even k = {ks} (threshold {3*h+2*T+1} = 2m+7h+1; old 16m+8 = {16*m+8})", flush=True)
