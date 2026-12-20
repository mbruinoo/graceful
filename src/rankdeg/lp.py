#!/usr/bin/env python3
"""LP relaxation of Conjecture G.

Variables y[d,k] >= 0  (rod d has length k+1, k = 0..M-d-1), sum_k y[d,k] <= 1.
Rod (d,k) covers [0,k] and [d,d+k].  Degree equations: coverage of j = b_j.
(y is the difference variable x[d][k] - x[d][k+1]; x in [0,1] monotone <=> y >= 0, sum <= 1.)

python3 lp.py scan M      # all nonincreasing b with entries in [0,M-1], even sum:
                          #   compare LP feasibility with Erdos-Gallai; test vertex integrality
"""
import sys, itertools, random
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gsat import eg


def build(M):
    cols = []
    for d in range(1, M):
        for k in range(M - d):
            cols.append((d, k))
    A = np.zeros((M, len(cols)))
    B = np.zeros((M - 1, len(cols)))
    for c, (d, k) in enumerate(cols):
        A[0:k + 1, c] += 1
        A[d:d + k + 1, c] += 1
        B[d - 1, c] = 1
    return cols, A, B


def lpfeas(b, M, cols, A, B, obj=None):
    c = np.zeros(len(cols)) if obj is None else obj
    r = linprog(c, A_ub=B, b_ub=np.ones(M - 1), A_eq=A, b_eq=np.array(b, float),
                bounds=(0, None), method='highs-ds')
    return r


def seqs(M):
    for c in itertools.combinations_with_replacement(range(M - 1, -1, -1), M):
        b = list(c)
        if sum(b) % 2 == 0: yield b


if __name__ == '__main__':
    M = int(sys.argv[2])
    cols, A, B = build(M)
    R = random.Random(1)
    n = lpf = egn = bad1 = bad2 = frac = 0
    fracex = None
    for b in seqs(M):
        n += 1
        r = lpfeas(b, M, cols, A, B)
        f = r.status == 0
        g = eg(b)
        lpf += f; egn += g
        if f and not g:
            bad1 += 1
            if bad1 <= 5: print('LP-feasible, not graphical:', b, np.round(r.x[r.x > 1e-9], 3))
        if g and not f:
            bad2 += 1
            print('graphical, LP-infeasible:', b)
        if f:
            for _ in range(3):  # random-objective vertices
                rr = lpfeas(b, M, cols, A, B, obj=np.array([R.random() for _ in cols]))
                x = rr.x
                if np.any(np.abs(x - np.round(x)) > 1e-7):
                    frac += 1
                    if fracex is None: fracex = (b, [(cols[i], round(x[i], 3)) for i in range(len(x)) if x[i] > 1e-9])
                    break
    print(f'M={M}: {n} even-sum sorted b; LP-feasible {lpf}; EG {egn}; LP-feas-not-EG {bad1}; '
          f'EG-not-LP {bad2}; b with a fractional vertex found {frac}')
    if fracex: print('first fractional vertex:', fracex)
