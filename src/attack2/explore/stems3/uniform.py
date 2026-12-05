# uniform.py -- feasibility of coresat core data when every hub has the same number of same-side leaves.
#   python3 uniform.py A q tau J1 J2 [secs] [U1block]
import sys
from coresat import solve
A, q, tau, J1, J2 = map(int, sys.argv[1:6]); secs = float(sys.argv[6]) if len(sys.argv) > 6 else 30
blk = len(sys.argv) > 7
for J in range(J1, J2 + 1):
    beta = A + q - tau; ntop_path = (A + 1) // 2; nbot = A // 2
    nsame = (tau - ntop_path) if A % 2 else (beta - nbot)
    def ex(md, W, Lf, dl):
        for i in range(J):
            md.Add(sum(s for s, c in Lf[i]) == nsame)
            if blk: md.Add(W[i][1] <= J - 1)
    r = solve(J, A, q, tau, secs, extra=ex)
    print(A, q, tau, J, "feasible" if isinstance(r, dict) else r, flush=True)
