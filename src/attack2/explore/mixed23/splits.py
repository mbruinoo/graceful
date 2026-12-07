#!/usr/bin/env python3
"""Splits of a block: T with m < T < top such that every edge with exactly one endpoint above T has length > T and
every edge with both endpoints above T has length <= T (then any block at offset T can be inserted at T).
Usage: splits.py MMAX TMAX  -- splits of Theorem M blocks and of O_demoted."""
import sys
sys.dont_write_bytecode = True
from mixed import block_odd, O_demoted


def splits(m, legs):
    top = max(x for l in legs for x in l); out = []
    E = [(p, q) for l in legs for p, q in zip([0] + list(l), l)]
    for T in range(m + 1, top):
        if all((abs(p - q) > T) if ((p > T) != (q > T)) else (abs(p - q) <= T or p <= T) for p, q in E):
            out.append(T)
    return out


if __name__ == "__main__":
    MM, TT = int(sys.argv[1]), int(sys.argv[2])
    for m in range(1, MM + 1):
        r = {b: splits(m, block_odd(m, 2*m+1-b, b)) for b in range(2*m+2)}
        print("M", m, {b: s for b, s in r.items() if s})
        print("Odem", m, {t: splits(m, O_demoted(m, t)) for t in range(1, TT + 1)})
