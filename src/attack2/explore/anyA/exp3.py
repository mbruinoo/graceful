# exp3.py -- fully layered path, n_o opposite leaves, free layer permutations.
import sys, coresat as S, core as C
A, q, n_o, tmax = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
for J in map(int, sys.argv[5:]):
    no = J if n_o == "J" else int(n_o)
    r = S.solve(J, A, q, n_o=no, layered=True, tmax=tmax, workers=2)
    print(A, q, no, J, r if not isinstance(r, list) else (C.hyp(J, A, q, r), r), flush=True)
