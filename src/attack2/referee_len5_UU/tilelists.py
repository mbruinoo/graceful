#!/usr/bin/env python3
"""Referee check of REPORT.md section 2-3: parse each written tiling list and verify, for a = 0..AMAX,
that every listed piece is exactly the set of values of the named family level (or patch-leg values)
over the stated u-range, that pieces are consecutive from 1 to m, and that each of the 30 level
slots (A1..C5, T1..T3 levels) is used exactly once.  Tables parsed from REPORT.md (fromtables.py)."""
import re, sys
from fromtables import parse, ev, ranges, REP

def lists():
    txt = open(REP, encoding="utf8").read().replace("−", "-")
    sec = {}
    for which, hdr in ((0, "**2. Number tiling.**"), (1, "**3. Label tiling.**")):
        part = txt.split(hdr)[1].split("\n\n")[0]
        for m in re.finditer(r"- \*\*3a\+(\d):\*\* (.*)", part):
            sec[(which, int(m.group(1)))] = m.group(2).rstrip(".")
    return sec

def check(F, which, r, text, a):
    f = F[r]; rg = ranges(f["ranges"], a); m = ev("15a+%d" % f["m"], a)
    legs = f["legs"]
    fam = {}
    for name, cols in legs.items():
        g = name[0] if name[0] in "ABC" else name
        for j in range(5):
            if g in "ABC":
                fam[g + str(j + 1)] = [ev(cols[which][j], a, u) for u in range(1, rg[g] + 1)]
    tvals = {name: [ev(e, a) for e in legs[name][which]] for name in ("T1", "T2", "T3")}
    used = []; cover = []
    for piece in text.split("; "):
        piece = piece.strip()
        mm = re.match(r"\[(.+?),(.+?)\] (\S+)$", piece)
        if mm:
            lo, hi = ev(mm.group(1).strip(), a), ev(mm.group(2).strip(), a)
            names = mm.group(3).split("+")
            vals = sorted(v for n in names for v in fam[n]); used += names
            if vals != list(range(lo, hi + 1)): return "piece %s" % piece
            cover += vals
        else:
            mm = re.match(r"(.+) (T\d)$", piece)
            nums = [ev(x.strip(), a) for x in mm.group(1).split(",")]
            for v in nums:
                tv = tvals[mm.group(2)]
                if v not in tv: return "patch %s" % piece
                used.append("%s@%d" % (mm.group(2), tv.index(v)))
            cover += nums
    if cover != list(range(1, m + 1)): return "cover"
    exp = sorted([g + str(j) for g in "ABC" for j in range(1, 6)] + ["T%d@%d" % (t, j) for t in (1, 2, 3) for j in range(5)])
    if sorted(used) != exp: return "slots %s" % sorted(set(exp) ^ set(used))
    return None

if __name__ == "__main__":
    F = parse(); S = lists(); A = int(sys.argv[1])
    for (which, r), text in sorted(S.items()):
        bad = [(a, c) for a in range(A + 1) for c in [check(F, which, r, text, a)] if c]
        print(("numbers" if which == 0 else "labels"), "3a+%d" % r, "OK a=0..%d" % A if not bad else bad[:3])
