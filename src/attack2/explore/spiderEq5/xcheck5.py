#!/usr/bin/env python3
"""Cross-check the length-5 (and length-6) rules with the repository's check_deal
(src/rules/equal/rule_equal.py), which recomputes labels from numbers and directions.
Usage: xcheck5.py AMAX"""
import sys, os, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../rules/equal"))
from rule_equal import check_deal
RULES = [r for r in ("rule5_0", "rule5_1", "rule5_2", "rule6") if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), r + ".py"))]


def conv(nums, labs):
    out, prev = [], 0
    for w, y in zip(nums, labs):
        out.append((w, 1 if y > prev else -1)); prev = y
    return out


N = int(sys.argv[1]) if len(sys.argv) > 1 else 500
for name in RULES:
    mod = importlib.import_module(name)
    bad, Ks = [], []
    for a in range(mod.AMIN if hasattr(mod, "AMIN") else 0, N + 1):
        legs = mod.deal(a)
        r = check_deal([conv(n, l) for n, l in legs])
        Ks.append(len(legs))
        if r:
            bad.append((a, r))
    print(name, "K = %d..%d" % (min(Ks), max(Ks)), "all valid (repo check_deal)" if not bad else bad[:5])
