#!/usr/bin/env python3
"""Cross-check rule5.py (and rule6.py if present) with the repository's check_deal
(src/rules/equal/rule_equal.py), which recomputes the labels from numbers and directions.
Usage: xcheck5.py KMAX"""
import sys, os, importlib
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "../../../rules/equal"))
from rule_equal import check_deal


def conv(nums, labs):
    out, prev = [], 0
    for w, y in zip(nums, labs):
        out.append((w, 1 if y > prev else -1)); prev = y
    return out


N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
for name in ("rule5", "rule6"):
    if not os.path.exists(os.path.join(here, name + ".py")):
        continue
    mod = importlib.import_module(name)
    bad, done = [], []
    for K in range(1, N + 1):
        legs = mod.deal(K)
        if legs is None:
            continue
        done.append(K)
        r = check_deal([conv(n, l) for n, l in legs])
        if r or len(legs) != K or any(len(n) != mod.LEN for n, _ in legs):
            bad.append((K, r))
    print(name, "checked K in", "%d..%d (%d values)" % (min(done), max(done), len(done)), "all valid (repo check_deal)" if not bad else bad[:5])
