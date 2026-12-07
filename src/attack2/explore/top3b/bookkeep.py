#!/usr/bin/env python3
"""Print the interval bookkeeping of a line family: for each piece of legs (consecutive in the
family's list, same affine pattern) the label and length sets it contributes, as runs with
symbolic endpoints (fitted from m = 40 and m = 41), sorted.  Usage: bookkeep.py NAME"""
import sys
sys.dont_write_bytecode = True
import families3b as F

def runs(vals):
    vals = sorted(vals); out = []; i = 0
    while i < len(vals):
        j = i; step = None
        if i + 1 < len(vals): step = vals[i+1] - vals[i]
        while j + 1 < len(vals) and vals[j+1] - vals[j] == step and step in (1, 2): j += 1
        out.append((vals[i], vals[j], step if j > i else 0)); i = j + 1
    return out

def sym(v40, v41):
    a = v41 - v40; b = v40 - 40 * a
    s = ("" if a == 0 else ("m" if a == 1 else f"{a}m")); 
    return s + (f"{b:+d}" if s and b else (str(b) if not s else ""))

def segs(fam, m, groups):
    legs = fam(m); out = []
    pos = 0
    for name, n in groups(m):
        part = legs[pos:pos + n]; pos += n
        for role, f in (("x1/L1", lambda l: l[0]), ("x2", lambda l: l[1]), ("x3", lambda l: l[2]),
                        ("L2", lambda l: abs(l[0]-l[1])), ("L3", lambda l: abs(l[1]-l[2]))):
            for r in runs([f(l) for l in part]): out.append((name, role, r))
    return out

GROUPS = {
  "L4": lambda m: [("A", m), ("B", m), ("g1", 1), ("g2", 1), ("g3", 1), ("g4", 1)],
  "L6": lambda m: [("A", m), ("B", m + 1), ("g1", 1), ("g2", 1), ("g3", 1), ("g4", 1), ("g5", 1)],
  "L8": lambda m: [("A", m), ("B", m + 2), ("g1", 1), ("g2", 1), ("g3", 1), ("g4", 1), ("g5", 1), ("g6", 1)],
}
name = sys.argv[1]; fam = getattr(F, name)
s40 = segs(fam, 40, GROUPS[name]); s41 = segs(fam, 41, GROUPS[name])
for kind in ("labels", "lengths"):
    rows = []
    for (n, role, r0), (_, _, r1) in zip(s40, s41):
        if kind == "labels" and role in ("L2", "L3"): continue
        if kind == "lengths" and role in ("x2", "x3"): continue
        rows.append((r0[0], f"{n}.{role}: [{sym(r0[0], r1[0])}, {sym(r0[1], r1[1])}]" + (f" step {r0[2]}" if r0[2] == 2 else "")))
    print(kind + ":"); [print("  ", t) for _, t in sorted(rows)]
