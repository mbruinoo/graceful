#!/usr/bin/env python3
"""Theorem S (REPORT.md): k stars with c leaf-children each, plus a leaves, at offset m, by residue classes.

For k = 2j+1 <= 2m+1 or k = 2j+2 <= 2m, a = m - j:
  children of star i (i = 0..k-1):  m+1+i+k*t,  t = 0..c-1        (the residue class of i in [m+1, m+kc])
  root of star i:                    2m+2+k(c-1)+i+p(i)
  p(i) = (j+i) mod k                               (k = 2j+1)
  p(i) = 2j-2i (i <= j),  4j+3-2i (i > j)          (k = 2j+2)
  leaves: every other label of [m+1, m+N], N = k(c+1)+a.
Extra leaves go on new top labels.  Usage: construct.py MMAX CMAX  -> checks every case from the definition.
"""
import sys
sys.dont_write_bytecode = True
from branchy import check


def star_block(m, c, k, extra=0):
    if k % 2:
        j = (k - 1) // 2
        assert j <= m
        p = [(j + i) % k for i in range(k)]
    else:
        j = (k - 2) // 2
        assert j <= m - 1
        p = [2 * j - 2 * i if i <= j else 4 * j + 3 - 2 * i for i in range(k)]
    a = m - j + extra
    N = k * (c + 1) + a
    arms = []
    used = set()
    for i in range(k):
        kids = [m + 1 + i + k * t for t in range(c)]
        root = 2 * m + 2 + k * (c - 1) + i + p[i]
        arms.append(([-1] + [0] * c, [root] + kids))
        used |= set(kids) | {root}
    leaves = [x for x in range(m + 1, m + N + 1) if x not in used]
    assert len(leaves) == a, (m, c, k, len(leaves), a)
    arms += [([-1], [x]) for x in leaves]
    return arms, a


if __name__ == "__main__":
    MMAX, CMAX = int(sys.argv[1]), int(sys.argv[2])
    n = 0
    for m in range(0, MMAX + 1):
        for c in range(1, CMAX + 1):
            for k in range(1, 2 * m + 2):
                if k % 2 == 0 and k > 2 * m:
                    continue
                for extra in range(3):
                    arms, a = star_block(m, c, k, extra)
                    r = check(m, arms)
                    assert r is None, (m, c, k, extra, r)
                    n += 1
    print(f"Theorem S blocks checked from the definition: {n} (m <= {MMAX}, c <= {CMAX}, least a and two more)")
    arms, a = star_block(3, 3, 5)
    print("example m=3, c=3, k=5:", " | ".join(f"{lab[0]}:{','.join(map(str, lab[1:]))}" for p, lab in arms if len(p) > 1),
          " leaves", [lab[0] for p, lab in arms if len(p) == 1])
