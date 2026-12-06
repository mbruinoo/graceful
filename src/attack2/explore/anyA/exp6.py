# exp6.py -- A = 6, q = 2, all leaves on the hub side, first two layers as Theorem 22.8; extra ansatz.
import sys, coresat as S, core as C
mode, tmax = sys.argv[1], float(sys.argv[2])
A, q = 6, 2
for J in map(int, sys.argv[3:]):
    fix = 3 if mode == "c" else 2
    sig = ([[J - 1 - j for j in range(J)]] + [list(range(J))] * 5)[:fix] + [None] * (A - fix)
    def extra(m, c, leafv):
        for j in range(J):
            if mode == "a": m.Add(c[j][5] == c[j][3] + J)
            if mode == "b": m.Add(c[j][6] == c[j][4] + J)
            if mode == "d": m.Add(c[j][5] == c[j][3] + J); m.Add(c[j][6] == c[j][4] + J)
            if mode == "e": m.Add(c[j][4] == c[j][2] + J)
            if mode == "f": m.Add(c[j][3] == c[j][1] + J)
    r = S.solve(J, A, q, n_o=0, layered=set(range(1, fix + 1)), sigma=sig, tmax=tmax, extra=extra, workers=4)
    print(mode, J, r if not isinstance(r, list) else (C.hyp(J, A, q, r), r), flush=True)
