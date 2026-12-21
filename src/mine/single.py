#!/usr/bin/env python3
"""single.py FEATFILE CLASS SMIN SMAX: per feature, the best single threshold split of live from dead (AUC and the
largest zero-exception tails), sorted by AUC."""
import sys, numpy as np
f, cl, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
names = open(f).readline().split(); X = np.loadtxt(f, skiprows=1, dtype=np.int32, delimiter="\t"); ix = {k: i for i, k in enumerate(names)}
X = X[(X[:, 0] == cl) & (X[:, ix["s"]] >= a) & (X[:, ix["s"]] <= b)]; y = X[:, 1]; L, D = y.sum(), (1 - y).sum(); print("rows", len(y), "live", L); out = []
for k, i in ix.items():
    if i < 2: continue
    v = X[:, i]; u = np.unique(v); l = np.array([(y[v == t]).sum() for t in u]); d = np.array([(v == t).sum() for t in u]) - l
    auc = sum(l[j] * (d[:j].sum() + d[j] / 2) for j in range(len(u))) / (L * D)
    pure = [("live" if d[j] == 0 else "dead", int(u[j]), int(l[j] + d[j])) for j in range(len(u)) if (d[j] == 0 or l[j] == 0) and l[j] + d[j] >= 50]
    out.append((abs(auc - .5), auc, k, pure[:6]))
for _, auc, k, p in sorted(out, reverse=True): print("%.3f %-9s %s" % (auc, k, p))
