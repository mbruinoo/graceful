"""Classify the spiral deals of (L,2,1) listed by alldeals into exact affine types.
Usage: python3 types21.py deals.txt LMIN"""
import sys
from fractions import Fraction as F
from collections import defaultdict
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from spiral import shadows, is_deal


def solve3(A, r):
    # Gaussian elimination over Fractions; returns None if singular
    M = [list(map(F, A[i])) + [r[i]] for i in range(3)]
    for col in range(3):
        piv = next((i for i in range(col, 3) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for i in range(3):
            if i != col and M[i][col] != 0:
                f = M[i][col] / M[col][col]
                M[i] = [M[i][k] - f * M[col][k] for k in range(4)]
    return [M[i][3] / M[i][i] for i in range(3)]


def type_of(m, a, b, c):
    s = shadows(m, (a, b, c))
    e = abs(c - b); eps = 1 if c > b else -1
    lengths = {'a': (1, 0, 0), 'b': (0, 1, 0), 'e': (0, -eps, eps)}
    lenval = {'a': a, 'b': b, 'e': e}
    rows_m, rows_1, A, key = [], [], [], []
    for idx, h in enumerate((a, b, c)):
        side, f, sh = s[h]
        name = [k for k, v in lenval.items() if v == sh][0]
        coef = [0, 0, 0]
        if side == 'L':
            alpha, beta = -2, 1
        elif side == 'H':
            alpha, beta = 2, -1
        else:
            alpha, beta = 1, F(-1, 2)
        delta = sh - alpha * h - beta * m
        coef[idx] += alpha
        lv = lengths[name]
        row = [coef[k] - lv[k] for k in range(3)]
        A.append(row); rows_m.append(-beta); rows_1.append(-delta)
        key.append((side, name, delta))
    P = solve3(A, rows_m)
    Q = solve3(A, rows_1)
    return tuple(key), eps, (tuple(P), tuple(Q)) if P else None


if __name__ == '__main__':
    fn, Lmin = sys.argv[1], int(sys.argv[2])
    groups = defaultdict(list)
    nonspiral = 0
    for line in open(fn):
        if line[0] == '#':
            continue
        parts = line.split('|'); L, m = map(int, parts[0].split())
        if L < Lmin:
            continue
        b, c = map(int, parts[2].split()); a = int(parts[3])
        if not is_deal(m, a, b, c):
            nonspiral += 1; continue
        key, eps, sol = type_of(m, a, b, c)
        groups[sol].append((L, key, eps))
    print("non-spiral deals with L >=", Lmin, ":", nonspiral)
    for sol, v in sorted(groups.items(), key=lambda kv: (max(x.denominator for x in kv[0][0]) if kv[0] else 0, kv[0])):
        if sol is None:
            print("SINGULAR", len(v), v[:5]); continue
        P, Q = sol
        d = 1
        for x in P + Q:
            d = d * x.denominator // __import__('math').gcd(d, x.denominator)
        Ls = sorted(set(x[0] for x in v))
        res = sorted(set(L % d for L in Ls))
        print("a,b,c = %s m + %s ; mod %d, L res %s ; n=%d first %s keys=%d" % (
            [str(x) for x in P], [str(x) for x in Q], d, res, len(Ls), Ls[:4], len(set(x[1] for x in v))))
