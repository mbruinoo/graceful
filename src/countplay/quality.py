"""How close is a score to log F? python3 quality.py  (reads scratch p*.pkl)
rank: F>0 positions, rank correlation inside each (n, lengths left), averaged. auc: F>0 above F=0 inside the same group."""
import sys, pickle, random, math, os
import numpy as np
from common import *
from feats import crude, facts

S = sys.argv[1]


def load(ns, per=10 ** 9):
    out = []
    for n in ns:
        for adj, got, F in pickle.load(open(f"{S}/p{n}.pkl", "rb"))[:per]:
            t = Tree(adj)
            out += [(n, t, p, f) for p, f in zip(got, F)]
    return out


def ranks(v):
    order = np.argsort(v, kind="stable")
    v = np.asarray(v)[order]
    r = np.empty(len(v))
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[j + 1] == v[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2
        i = j + 1
    return r


def quality(rows, score):
    groups = {}
    for (n, t, p, F), s in zip(rows, score):
        groups.setdefault((n, len([0 for v in range(n) if not p[0] >> v & 1])), []).append((F, s))
    cs, cw, au, aw = [], [], [], []
    for g in groups.values():
        F = np.array([a for a, _ in g])
        s = np.array([b for _, b in g])
        pos = F > 0
        if pos.sum() > 20 and len(set(F[pos])) > 1 and len(set(s[pos])) > 1:
            cs.append(np.corrcoef(ranks(s[pos]), ranks(F[pos]))[0, 1])
            cw.append(pos.sum())
        if pos.sum() > 10 and (~pos).sum() > 10:
            r = ranks(s)
            au.append((r[pos].mean() - (pos.sum() - 1) / 2) / (~pos).sum())
            aw.append(len(g))
    return round(float(np.average(cs, weights=cw)), 3), round(float(np.average(au, weights=aw)), 3)


if __name__ == "__main__":
    rows = load([14], 1500) + load([16])
    print("positions", len(rows))
    for which in ["orders", "pairs", "pairs+repeats", "waiting only"]:
        sc = [crude(t, n, p, which) for n, t, p, F in rows]
        fin = [(s, math.log(F)) for s, (n, t, p, F) in zip(sc, rows) if F > 0 and s > -1e300]
        x, y = np.array(fin).T
        A = np.vstack([x, np.ones_like(x)]).T
        res = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
        print(which, "rank/auc", quality(rows, [max(s, -1e9) for s in sc]), "corr with log F", round(float(np.corrcoef(x, y)[0, 1]), 3),
              "spread of log F", round(float(y.std()), 2), "left after a line fit", round(float(res.std()), 2))
