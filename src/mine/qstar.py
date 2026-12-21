#!/usr/bin/env python3
"""qstar.py FILE..: P(live) for openings with Q / Q* only / neither, by class and size (Q: largest demand on an end dot;
Q*: a gap lies under every bracket and the largest demand is on a dot of the length-1 bracket)."""
import sys
from tab import *
for f in sys.argv[1:]:
    ix, X = load(f); c = lambda k: X[:, ix[k]]; print(f)
    for cl in range(4):
        for lo, hi in ((3, 4), (5, 6), (7, 8), (9, 14)):
            m = (c("cls") == cl) & (c("s") >= lo) & (c("s") <= hi) & (c("r") >= 3)
            if m.sum() < 60: continue
            g = lambda q: "%.3f (%d)" % (X[m & q, 1].mean() if (m & q).any() else -1, (m & q).sum())
            Q, S = c("Q") == 1, c("Qs") == 1; print("  %s s %d-%d  Q&Q* %s  Q only %s  Q* only %s  neither %s | neither, common gap %s, no common gap %s" % ("TNBA"[cl], lo, hi, g(Q & S), g(Q & ~S), g(~Q & S), g(~Q & ~S), g(~Q & ~S & (c("alpha") == 1)), g(~Q & ~S & (c("alpha") == 0))))
