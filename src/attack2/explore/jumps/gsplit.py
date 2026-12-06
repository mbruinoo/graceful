# Conjecture G: does Q(O) = U_{b in O} {+-1..+-b} split into two IS multisets (interval support,
# sum 0) of equal size sum(O)?  If so, 2Q(O) is a JM given the IS conjecture for the halves
# (parity split, README Lemma 22.18(a)).
import sys, itertools
from collections import Counter
def Q(O):
    c = Counter()
    for b in O:
        for v in range(1, b + 1): c[v] += 1; c[-v] += 1
    return c
def isIS(c):
    ks = [v for v in c if c[v] > 0]
    if not ks or sum(v * c[v] for v in ks) != 0: return False
    return all(c[v] > 0 for v in range(min(ks + [0]), max(ks + [0]) + 1) if v != 0)
def splits(O, want_all=False):
    c = Q(O); half = sum(O); vals = sorted(c)
    # positive part of Y1: choose top M1 and counts; brute force over counts (small)
    res = []
    for ys in itertools.product(*[range(c[v] + 1) for v in vals]):
        if sum(ys) != half: continue
        y = Counter({v: n for v, n in zip(vals, ys) if n})
        if sum(v * n for v, n in y.items()) != 0: continue
        z = c - y
        if isIS(y) and isIS(z):
            res.append((dict(y), dict(z)))
            if not want_all: return res
    return res
if __name__ == "__main__":
    N = int(sys.argv[1])
    fams = []
    for b in range(2, N + 1):
        for a in range(1, b): fams.append(("T", (a, b)))
    for c3 in range(3, N + 1):
        for b in range(2, c3):
            for a in range(1, b): fams.append(("W", (a, b, c3)))
    for c2 in range(1, N + 1):
        for b in range(1, N + 1):
            if (b, c2) != (1, 1): fams.append(("L", (b, c2, c2)))
    bad = 0
    for name, O in fams:
        if sum(O) > 12: continue
        r = splits(O)
        if not r: bad += 1; print("no IS split", name, O)
    print("done, failures", bad)
