#!/usr/bin/env python3
"""Summarize results.json (sweep.py) against the coin bound 2m(N-k) <= (k-1)(N-k) + a*b (README section 15).
Re-checks every stored block from the definition.  Usage: summarize.py"""
import json, sys
sys.dont_write_bytecode = True
from sat23 import is_block
db = json.load(open("results.json"))
coin = lambda m, a, b: 2*m*(a + 2*b) <= (a + b - 1)*(a + 2*b) + a*b
rows = {}
for key, v in db.items():
    m, a, b, c = map(int, key.split(","))
    if isinstance(v, list): assert is_block(m, v) and sorted(map(len, v)) == sorted([2]*a + [3]*b)
    st = "SAT" if isinstance(v, list) else v
    r = rows.setdefault(m, {"ks": set(), "SAT": 0, "UNSAT": 0, "UNKNOWN": [], "clash": []})
    r["ks"].add(a + b); r[st] = r[st] + 1 if st != "UNKNOWN" else r[st] + [(a, b)]
    if (st == "SAT") != coin(m, a, b) and st != "UNKNOWN": r["clash"].append((a, b, st))
for m in sorted(rows):
    r = rows[m]
    full = [k for k in sorted(r["ks"]) if all(f"{m},{a},{k-a},0" in db for a in range(k + 1))]
    print(f"m={m}: k = a+b complete for {full}; SAT {r['SAT']}, UNSAT {r['UNSAT']}, "
          f"UNKNOWN {r['UNKNOWN']}, disagreements with the coin bound: {r['clash']}")
