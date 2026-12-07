#!/usr/bin/env python3
"""Solver coverage: for each (m, k) try CP-SAT (top3/sat3.py model, 4 workers, short runs with fresh
seeds), check every block from the definition (own checker), append to solved.json.
Usage: solvebatch.py m kmin kmax [time] [tries]"""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3")
from sat3 import build
from ortools.sat.python import cp_model
from check import is_block

m, k0, k1 = map(int, sys.argv[1:4])
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
tries = int(sys.argv[5]) if len(sys.argv) > 5 else 2
fn = "solved.json"
db = json.load(open(fn)) if os.path.exists(fn) else {}
for k in range(k0, k1 + 1):
    key = f"{m},{k}"
    if key in db: print(key, "have"); continue
    st = "UNKNOWN"
    for seed in range(tries):
        M, x = build(m, k)
        S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
        S.parameters.num_workers = 4; S.parameters.random_seed = 17 * seed + k
        r = S.Solve(M)
        if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            legs = [[S.Value(v) for v in l] for l in x]
            assert is_block(m, k, legs)
            db = json.load(open(fn)) if os.path.exists(fn) else {}
            db[key] = legs; json.dump(db, open(fn, "w")); st = "SAT"; break
        if r == cp_model.INFEASIBLE: st = "UNSAT"; break
    print(key, st, flush=True)
