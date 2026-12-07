#!/usr/bin/env python3
"""Markdown tables from the scan files: least number of leaves a_min(k) for k arms of one shape at offset m,
with the charge bounds Q and Q+ (REPORT.md section 2).  Entry 'a' = a_min; 'a/q' when the best bound q is
smaller (the bound is not tight there).  Usage: tables.py SHAPE [SHAPE ...]  (reads scan_SHAPE.out)"""
import sys, re
sys.dont_write_bytecode = True
from branchy import charge_bound_ok, charge_plus_ok

for shape in sys.argv[1:]:
    rows = {}
    for line in open(f"scan_{shape}.out"):
        mm = re.match(r"m=(\d+) k=(\d+) a_min=(\S+)", line)
        if mm:
            rows.setdefault(int(mm.group(1)), {})[int(mm.group(2))] = mm.group(3)
    K = max(max(r) for r in rows.values())
    print(f"\n**{shape}** (entry: least a; `a/q` where the bound Q+ only gives q)\n")
    print("| m | " + " | ".join(f"k={k}" for k in range(1, K + 1)) + " |")
    print("|---|" + "---|" * K)
    for m in sorted(rows):
        cells = []
        for k in range(1, K + 1):
            v = rows[m].get(k)
            if v is None:
                cells.append(""); continue
            if not v.isdigit():
                cells.append(v); continue
            b = 0
            while not charge_plus_ok(m, {shape: k}, b):
                b += 1
            cells.append(v if b == int(v) else f"{v}/{b}")
        print(f"| {m} | " + " | ".join(cells) + " |")
