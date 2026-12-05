# Template search for e1 leaves (even J = 4r+2, k = 2r+1), some blocks fixed.
import sys
from template import solve, show
from tmpl_even import O_, L_
Jf = lambda r: 4*r+2
def H_e1(J, r): k = J//2; return [k-1, k] + [x for x in range(k+2, 3*k+1) if x != 2*k]
# k = 2r+1: positions as A*r+B
FIX = [dict(A1=2, B1=0, A2=2, B2=-1, A3=0, B3=2, below=1),     # [k-1,k] -> [k-2,k-3]
       dict(A1=2, B1=3, A2=6, B2=4, A3=0, B3=1, below=0),      # k+2 -> 3k+1
       dict(A1=4, B1=3, A2=8, B2=5, A3=0, B3=1, below=0)]      # 2k+1 -> 4k+1
if __name__ == "__main__":
    secs, B = float(sys.argv[1]), int(sys.argv[2]); Rs = [int(x) for x in sys.argv[3:]]
    from template import build
    import template
    res = solve("leaf", Rs, B, Jf, H_e1, O_(H_e1), L_, secs, fixblocks=[])  if False else None
    # put fixed blocks first in hub order is not guaranteed; solve() orders by hub start at r0, so fix by search
    from ortools.sat.python import cp_model
    md, blocks = build("leaf", Rs, B, Jf, H_e1, O_(H_e1), L_, Amax=8, Bmax=8, A3max=2)
    for v, f in zip(blocks, FIX):
        for key, val in f.items(): md.Add(v[key] == val)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(show([{k_: s.Value(x) for k_, x in v.items()} for v in blocks]))
    else: print({cp_model.INFEASIBLE: "none"}.get(st, "unknown"))
