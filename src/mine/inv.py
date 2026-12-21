#!/usr/bin/env python3
"""inv.py FILE [FILE2]: features that are constant, bounded, or tied to another feature on every row of FILE (compare with FILE2, all lines)."""
import sys, numpy as np
from tab import load
ix, X = load(sys.argv[1]); N = [k for k in ix if k not in ("cls", "live")]; Y = load(sys.argv[2])[1] if len(sys.argv) > 2 else None
print("rows", len(X)); C = lambda Z, k: Z[:, ix[k]]
for a in N:
    if len(np.unique(C(X, a))) == 1 and (Y is None or len(np.unique(C(Y, a))) > 1): print("constant", a, C(X, a)[0])
for a in N:
    for b in N:
        if a == b: continue
        d = C(X, a) - C(X, b); m = d.max()
        if m > 1 or C(X, a).max() < 3 or C(X, b).max() < 3: continue
        if Y is not None:
            v = (C(Y, a) - C(Y, b) > m).mean()
            if v < .02: continue
            print("%s <= %s%+d  tight %.2f; broken by %.1f%% of all lines" % (a, b, m, (d == m).mean(), 100 * v))
