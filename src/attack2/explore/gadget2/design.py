# sigma perm of [1,n], n=p+q; S of size q.  Non-S columns: |sigma(c)-c| = 1..p each once.
# S columns: |2(sigma(c)+c) - (2n+3)| = 1,3,..,2q-1 each once.
import sys
from ortools.sat.python import cp_model
def design(p, q, time=20, extra=None):
    n = p + q
    m = cp_model.CpModel()
    x = {}
    for c in range(1, n+1):
        for t in range(1, n+1):
            ok_d = 1 <= abs(t - c) <= p
            ok_s = abs(2*(t+c) - (2*n+3)) <= 2*q - 1
            if ok_d: x[c, t, 0] = m.NewBoolVar("")
            if ok_s: x[c, t, 1] = m.NewBoolVar("")
    for c in range(1, n+1):
        m.AddExactlyOne([v for (cc, t, k), v in x.items() if cc == c])
    for t in range(1, n+1):
        m.AddExactlyOne([v for (c, tt, k), v in x.items() if tt == t])
    for v in range(1, p+1):
        m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 0 and abs(t-c) == v])
    for j in range(1, q+1):
        m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 1 and abs(2*(t+c)-(2*n+3)) == 2*j-1])
    if extra: extra(m, x, n)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sig = [0]*(n+1); S = []
        for (c, t, k), b in x.items():
            if s.Value(b):
                sig[c] = t
                if k: S.append(c)
        return sig[1:], sorted(S)
    return s.StatusName(st)
if __name__ == "__main__":
    N = int(sys.argv[1])
    for p in range(0, N+1):
        row = []
        for q in range(1, N+1):
            r = design(p, q)
            row.append("Y" if isinstance(r, tuple) else r[0])
        print(p, "".join(row), flush=True)
