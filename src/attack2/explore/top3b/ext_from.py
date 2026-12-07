#!/usr/bin/env python3
"""Extend a known line family (given at offset m0 as a base solution) in the s-direction and the
m-direction to a two-parameter family k = 2m+1+s.  Usage: imported; see run()."""
import sys
sys.dont_write_bytecode = True
from extend import solve, legs_from
from extend2 import fit2, describe2, grid
from check import is_block

def run(base, m0, s0, dm, ds, tl=200, seed=0):
    NP, G = len(base["pieces"]), len(base["gadgets"])
    k = lambda m, s: 2 * m + 1 + s
    assert is_block(m0, k(m0, s0), legs_from(base))
    st, b = solve(m0, k(m0, s0 + ds), NP, G, tl, seed, hint=base, dm=ds); print("s-ext", st, flush=True)
    if not b: return None
    st, c = solve(m0 + dm, k(m0 + dm, s0), NP, G, tl, seed, hint=base, dm=dm); print("m-ext", st, flush=True)
    if not c: return None
    fam = fit2(base, b, c, m0, s0, dm, ds)
    print(describe2(fam)); print(repr(fam))
    good, bad = grid(fam, 25)
    ms = {}
    for m, s in good: ms.setdefault(m, []).append(s)
    for m in sorted(ms): print(m, "s:", ms[m][:3], "...", ms[m][-3:], "count", len(ms[m]))
    return fam
