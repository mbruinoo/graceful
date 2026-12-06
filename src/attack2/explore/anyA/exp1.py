# exp1.py -- A = 6: first A-2 edges in identity layers (as Theorem 22.8), last two edges free.
import sys, coresat as S, core as C
A, q, n_o = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fix = int(sys.argv[4])  # number of leading identity layers
for J in map(int, sys.argv[5:]):
    sig = [[J - 1 - j for j in range(J)]] + [list(range(J))] * (A - 1)
    sig = sig[:fix] + [None] * (A - fix)
    r = S.solve(J, A, q, n_o=n_o, layered=set(range(1, fix + 1)), sigma=sig, tmax=150)
    print(A, q, n_o, fix, J, r if not isinstance(r, list) else (C.hyp(J, A, q, r), r), flush=True)
