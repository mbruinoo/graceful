#!/usr/bin/env python3
"""Sweep mixed blocks (a legs of 2, b legs of 3, c legs of 1) at offset m.
Usage: sweep.py m smin smax [c] [time]  -- all a+b in [smin, smax], a,b >= 0. Results appended to results.json
(key "m,a,b,c" -> legs or "UNSAT"/"UNKNOWN")."""
import sys, json, os
sys.dont_write_bytecode = True
from multiprocessing import Pool
from sat23 import solve

m, s0, s1 = map(int, sys.argv[1:4])
c = int(sys.argv[4]) if len(sys.argv) > 4 else 0
tl = float(sys.argv[5]) if len(sys.argv) > 5 else 30
fn = "results.json"
db = json.load(open(fn)) if os.path.exists(fn) else {}


def job(ab):
    a, b = ab
    st = "UNKNOWN"
    for seed in range(3):
        st, legs = solve(m, a, b, c, tl, 1, seed)
        if st == "SAT": return ab, legs
        if st == "UNSAT": return ab, st
    return ab, st


todo = [(a, s - a) for s in range(s0, s1 + 1) for a in range(s + 1)
        if f"{m},{a},{s-a},{c}" not in db or db[f"{m},{a},{s-a},{c}"] == "UNKNOWN"]
todo = [ab for ab in todo if ab[0] + ab[1] + c > 0]
with Pool(4) as P:
    for (a, b), r in P.imap_unordered(job, todo):
        db = json.load(open(fn)) if os.path.exists(fn) else {}
        db[f"{m},{a},{b},{c}"] = r
        json.dump(db, open(fn, "w"))
        print(m, a, b, c, r if isinstance(r, str) else "SAT", flush=True)
