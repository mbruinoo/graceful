# exp5.py -- unlayered core search over all n_o (number of opposite leaves).
import sys, coresat as S, core as C
A, q, J, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
nos = range(q * J + 1) if len(sys.argv) < 6 else map(int, sys.argv[5].split(","))
for no in nos:
    r = S.solve(J, A, q, n_o=no, layered=False, c1_rev=False, tmax=tmax, workers=int(__import__("os").environ.get("W","4")))
    print(A, q, J, no, r if not isinstance(r, list) else (C.hyp(J, A, q, r), r), flush=True)
