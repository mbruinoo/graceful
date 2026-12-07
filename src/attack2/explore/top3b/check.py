#!/usr/bin/env python3
"""Independent checker from the definition: k legs (x1, x2, x3); labels {x1,x2,x3} = m+1..m+3k once
each; lengths {x1, |x1-x2|, |x2-x3|} = m+1..m+3k once each; x1 > |x1-x2| > |x2-x3| on every leg."""
import sys
sys.dont_write_bytecode = True


def is_block(m, k, legs):
    if len(legs) != k: return False
    want = set(range(m + 1, m + 3 * k + 1))
    seen_l, seen_n = set(), set()
    for leg in legs:
        if len(leg) != 3: return False
        x1, x2, x3 = leg
        n1, n2, n3 = x1, abs(x1 - x2), abs(x2 - x3)
        if not (n1 > n2 > n3 > 0): return False
        for v in (x1, x2, x3):
            if v not in want or v in seen_l: return False
            seen_l.add(v)
        for v in (n1, n2, n3):
            if v not in want or v in seen_n: return False
            seen_n.add(v)
    return len(seen_l) == len(seen_n) == 3 * k
