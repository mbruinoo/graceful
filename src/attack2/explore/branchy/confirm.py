#!/usr/bin/env python3
"""Second check of every scan line: is a_min - 1 really impossible?
(More leaves are free, so a_min - 1 impossible implies every smaller a impossible.)
First the independent exhaustive program ./brute (no CP-SAT) with a time limit; if it times out, CP-SAT again
with a longer limit.  Usage: confirm.py SCANFILE [BRUTE_SECONDS] [SAT_SECONDS]
Output per line: m k a_min  check-of-(a_min-1): BRUTE-NONE / SAT-UNSAT / UNDECIDED / CONTRADICTION."""
import sys, re, subprocess
sys.dont_write_bytecode = True
from branchy import SHAPES, solve

fn = sys.argv[1]
BT = float(sys.argv[2]) if len(sys.argv) > 2 else 20
ST = float(sys.argv[3]) if len(sys.argv) > 3 else 600
shape = re.search(r"scan_(\w+)\.out", fn).group(1)
tally = {}
for line in open(fn):
    mm = re.match(r"m=(\d+) k=(\d+) a_min=(\S+)", line)
    if not mm:
        continue
    m, k, am = int(mm.group(1)), int(mm.group(2)), mm.group(3)
    if not am.isdigit():
        print(f"m={m} k={k} a_min={am}  (no block found in the scan; not checked)", flush=True)
        tally["open"] = tally.get("open", 0) + 1
        continue
    am = int(am)
    if am == 0:
        res = "nothing to check"
    else:
        try:
            out = subprocess.run(["./brute", str(m), str(am - 1), shape, str(k)], capture_output=True,
                                 text=True, timeout=BT).stdout
            res = "BRUTE-NONE" if out.startswith("NONE") else "CONTRADICTION " + out.strip()
        except subprocess.TimeoutExpired:
            st, _ = solve(m, [SHAPES[shape]] * k, am - 1, tlimit=ST)
            res = {"UNSAT": "SAT-UNSAT", "SAT": "CONTRADICTION (CP-SAT finds a block)", "UNKNOWN": "UNDECIDED"}[st]
    tally[res.split()[0]] = tally.get(res.split()[0], 0) + 1
    print(f"m={m} k={k} a_min={am}  a_min-1: {res}", flush=True)
print("tally:", tally)
