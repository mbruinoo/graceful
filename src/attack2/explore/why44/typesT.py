"""Classify the deals of a spider (L, T) (one long leg, short legs T) into exact affine
types, from the output of alldeals.  For a deal whose long leg alternates (a spiral),
every short-leg label is a hole of the spiral; its shadow (Spiral Lemma) is
  low: m - 2h + delta,  high: 2h - m + delta,  core: h - maxLo,
and equals the length of exactly one short-leg edge.  That gives one linear equation
per hole in the hole labels and m; solving gives labels = P m + Q.
Usage: python3 typesT.py deals.txt LMIN [LMAX]"""
import sys
from fractions import Fraction as F
from collections import defaultdict
import math
sys.path.insert(0, __file__.rsplit('/', 1)[0])


def shadowsH(m, H):
    import bisect
    Hs = set(H)
    X = [x for x in range(m + 1) if x not in Hs]
    N = len(X) - 1
    nlo = (N + 2) // 2
    Lo, Hi = X[:nlo], X[nlo:]
    maxLo = Lo[-1]; minHi = Hi[0] if Hi else m + 1
    HiDesc = Hi[::-1]
    out = {}
    for h in H:
        if h < maxLo:
            j = bisect.bisect_left(Lo, h); f = HiDesc[j - 1]; out[h] = ('L', f - h)
        elif h > minHi:
            j = len(Hi) - bisect.bisect_right(Hi, h); f = X[j]; out[h] = ('H', h - f)
        else:
            out[h] = ('C', h - maxLo)
    return out


def solve(A, r):
    n = len(A)
    M = [list(map(F, A[i])) + [F(r[i])] for i in range(n)]
    for col in range(n):
        piv = next((i for i in range(col, n) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for i in range(n):
            if i != col and M[i][col] != 0:
                f = M[i][col] / M[col][col]
                M[i] = [M[i][k] - f * M[col][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]


def classify(line):
    parts = line.split('|')
    L, m = map(int, parts[0].split())
    P = [0] + list(map(int, parts[1].split()))
    legs = [list(map(int, p.split())) for p in parts[2:]]
    dirs = [1 if P[i + 1] > P[i] else -1 for i in range(len(P) - 1)]
    if any(dirs[i] == dirs[i - 1] for i in range(1, len(dirs))):
        return L, None
    H = [x for leg in legs for x in leg]
    n = len(H)
    idx = {h: i for i, h in enumerate(H)}
    # edges: (i_from or None for centre, i_to), length
    edges = []
    for leg in legs:
        prev = None
        for x in leg:
            edges.append((prev, idx[x]))
            prev = idx[x]
    def elen(e):
        u = 0 if e[0] is None else H[e[0]]
        return abs(H[e[1]] - u)
    sh = shadowsH(m, H)
    A, rm, r1, key = [], [], [], []
    for i, h in enumerate(H):
        side, s = sh[h]
        e = [e for e in edges if elen(e) == s][0]
        row = [F(0)] * n
        if side == 'L':
            row[i] += -2; beta = 1
        elif side == 'H':
            row[i] += 2; beta = -1
        else:
            row[i] += 1; beta = F(-1, 2)
        alpha = row[i]
        delta = s - alpha * h - beta * m
        # subtract edge length as linear form: sign*(H[to] - H[from])
        u = 0 if e[0] is None else H[e[0]]
        sg = 1 if H[e[1]] > u else -1
        row[e[1]] -= sg
        if e[0] is not None:
            row[e[0]] += sg
        A.append(row); rm.append(-beta); r1.append(-delta)
        key.append(side)
    Pv = solve(A, rm); Qv = solve(A, r1)
    if Pv is None:
        return L, ('SINGULAR', tuple(key))
    return L, (tuple(Pv), tuple(Qv))


if __name__ == '__main__':
    fn, Lmin = sys.argv[1], int(sys.argv[2])
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    groups = defaultdict(list); nonsp = []
    for line in open(fn):
        if line[0] == '#':
            continue
        L = int(line.split()[0])
        if L < Lmin or L > Lmax:
            continue
        L, t = classify(line)
        if t is None:
            nonsp.append(L); continue
        groups[t].append(L)
    print("non-spiral deals:", len(nonsp), sorted(set(nonsp))[:20])
    for t, Ls in sorted(groups.items(), key=lambda kv: (0, str(kv[0])) if kv[0][0] == 'SINGULAR' else
                                                        (max(x.denominator for x in kv[0][0] + kv[0][1]), str(kv[0]))):
        if t[0] == 'SINGULAR':
            print("SINGULAR", t[1], len(Ls), Ls[:5]); continue
        P, Q = t
        d = 1
        for x in P + Q:
            d = d * x.denominator // math.gcd(d, x.denominator)
        Ls = sorted(set(Ls))
        print("labels = %s m + %s ; mod %d, L res %s ; n=%d first %s" % (
            [str(x) for x in P], [str(x) for x in Q], d, sorted(set(L % d for L in Ls)), len(Ls), Ls[:4]))
