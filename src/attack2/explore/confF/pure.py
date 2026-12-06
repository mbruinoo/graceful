# Pure folded designs: odd values all A-type, even values all D-type. Appending a fixed block
# of length r turns a pure design for F(p,q) into one for F(p,q+r).
import sys
from ortools.sat.python import cp_model
from fold import blocks, show, unfold, check_F
def solve_pure(p, q, time=20, minbreak=True):
    n = p+q; W = 2*n+1
    m = cp_model.CpModel(); x = {}
    for c in range(1, n+1):
        for t in range(1, n+1):
            d = abs(t-c)
            if d % 2 == 0 and 2 <= d <= 2*p: x[c, t, 'D'] = m.NewBoolVar("")
            a = W-(t+c)
            if a % 2 == 1 and 1 <= a <= 2*q-1: x[c, t, 'A'] = m.NewBoolVar("")
    for c in range(1, n+1): m.AddExactlyOne([v for (cc, t, k), v in x.items() if cc == c])
    for t in range(1, n+1): m.AddExactlyOne([v for (c, tt, k), v in x.items() if tt == t])
    for v in range(2, 2*p+1, 2): m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 'D' and abs(t-c) == v])
    for v in range(1, 2*q, 2): m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 'A' and W-t-c == v])
    if minbreak:
        links = []
        for c in range(1, n):
            lk = []
            for t in range(1, n+1):
                for k, dt in (('D', -1), ('A', 1)):
                    if (c, t, k) in x and (c+1, t+dt, k) in x:
                        b = m.NewBoolVar(""); m.AddImplication(b, x[c, t, k]); m.AddImplication(b, x[c+1, t+dt, k]); lk.append(b)
            L = m.NewBoolVar(""); m.Add(sum(lk) >= L); links.append(L)
        m.Maximize(sum(links))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 2
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st)
    tau = [0]*n; typ = ['']*n
    for (c, t, k), b in x.items():
        if s.Value(b): tau[c-1] = t; typ[c-1] = k
    assert check_F(unfold(tau, typ), p, q)
    return tau, typ
if __name__ == "__main__":
    P = int(sys.argv[1]); T = float(sys.argv[2])
    for p in range(1, P+1):
        for q in range(1, 4*p+3):
            r = solve_pure(p, q, T, minbreak=False)
            if isinstance(r, tuple):
                r2 = solve_pure(p, q, T)
                print(p, "min q", q, show(*r2), flush=True); break
            elif r != "INFEASIBLE": print(p, q, r)
