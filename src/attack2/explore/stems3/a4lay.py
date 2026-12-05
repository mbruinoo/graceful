# a4lay.py -- layered ansatz for A = 4 core data (q = 1, tau = 2, beta = 3), stem i = 0..J-1:
#   u1 = i, b2 = 2J-1-2i, u3 = J+i       (co-lengths: u1 = i, u1+b2 = 2J-1-i, u3+b2 = 3J-1-i)
#   bh = 2J + k_i - i with k a permutation of [0,J-1]   (co u3+bh = 3J + k_i)
#   bf, delta free: |bh-bf| = [1,J], bh + delta = [3J+1,4J], delta = [J+1,2J], {b2,bh,bf} = [1,3J].
#   python3 a4lay.py J [secs]
import sys
from ortools.sat.python import cp_model

def solve(J, secs=60, extra=None):
    md = cp_model.CpModel()
    k = [md.NewIntVar(0, J - 1, "") for i in range(J)]
    bh = [md.NewIntVar(1, 3 * J, "") for i in range(J)]
    bf = [md.NewIntVar(1, 3 * J, "") for i in range(J)]
    dl = [md.NewIntVar(J + 1, 2 * J, "") for i in range(J)]
    md.AddAllDifferent(k); md.AddAllDifferent(dl)
    for i in range(J): md.Add(bh[i] == 2 * J + k[i] - i)
    b2 = [2 * J - 1 - 2 * i for i in range(J)]
    md.AddAllDifferent(bh + bf + [md.NewConstant(x) for x in b2])
    L = []
    for i in range(J):
        l = md.NewIntVar(1, J, ""); md.AddAbsEquality(l, bh[i] - bf[i]); L.append(l)
        e = md.NewIntVar(3 * J + 1, 4 * J, ""); md.Add(e == bh[i] + dl[i]); L  # slot
        dl[i] = (dl[i], e)
    md.AddAllDifferent(L); md.AddAllDifferent([e for d, e in dl])
    if extra: extra(md, k, bh, bf, dl)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [dict(u1=i, b2=b2[i], u3=J + i, bh=s.Value(bh[i]), bf=s.Value(bf[i]), d=s.Value(dl[i][0])) for i in range(J)]

def core(J, sol):
    return dict(J=J, A=4, q=1, tau=2, beta=3,
                core=[([v["u1"], v["b2"], v["u3"], v["bh"]], [(True, v["bf"])], v["d"]) for v in sol])

if __name__ == "__main__":
    from verify_core import verify
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    r = solve(J, secs)
    if not isinstance(r, list): print(J, r); sys.exit()
    print(J, verify(core(J, r)))
    for v in r: print("  ", v)
