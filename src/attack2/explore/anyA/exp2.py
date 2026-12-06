# exp2.py -- layers 1..A-1 full (free or identity), last edge + opposite leaves share the top block.
import sys, coresat as S, core as C
A, q, n_o, ident = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == "1"
tmax = float(sys.argv[5])
for J in map(int, sys.argv[6:]):
    sig = None
    if ident:
        sig = [[J - 1 - j for j in range(J)]] + [list(range(J))] * (A - 2) + [None]
    no = n_o if n_o >= 0 else J
    r = S.solve(J, A, q, n_o=no, layered=set(range(1, A)), sigma=sig, tmax=tmax)
    print(A, q, no, ident, J, r if not isinstance(r, list) else (C.hyp(J, A, q, r), r), flush=True)
