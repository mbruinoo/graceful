#!/usr/bin/env python3
"""buried.py: largest depth of a branch missing at a buried dot on LIVE lines, by class and r (dots missing), over all feature tables; and live share when it is 0."""
import glob
from tab import *
M = {}; S = {}
for f in sorted(glob.glob("out/x_u?_*.tsv") + glob.glob("out/x_r?_*.tsv") + ["out/f_uopening.tsv", "out/f_uline.tsv"]):
    ix, X = load(f)
    for cl in range(4):
        m = (X[:, 0] == cl) & (X[:, 1] == 1)
        for r in np.unique(X[m, ix["r"]]):
            q = X[m & (X[:, ix["r"]] == r)][:, ix["dburied"]]; a = M.setdefault((cl, int(r)), [0, 0, 0]); a[2] += len(q)
            if q.max() > a[0]: a[0], a[1] = int(q.max()), 0
            a[1] += int((q == a[0]).sum())
for cl in range(4): print("TNBA"[cl], "r:max depth on live lines (count)", "  ".join("%d:%d(%d)" % (r, v[0], v[1]) for (c, r), v in sorted(M.items()) if c == cl))
