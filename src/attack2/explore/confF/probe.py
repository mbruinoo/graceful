# For given (p,q), find several min-block folded designs (no-good cuts on solutions) and report family dims.
import sys
from ortools.sat.python import cp_model
from fold import blocks, show, unfold, check_F
from Ftypes import type_of
from typeinfo import conv
from famlib import solve_type
from showfam import fmt
def designs(p, q, K, count, time):
    n = p+q; vals = set([2*i-1 for i in range(1, q+1)] + [2*i for i in range(1, p+1)]); N2 = 2*n+1
    m = cp_model.CpModel(); x = {}
    for c in range(1, n+1):
        for t in range(1, n+1):
            if abs(t-c) in vals: x[c, t, 'D'] = m.NewBoolVar("")
            if N2-(t+c) in vals: x[c, t, 'A'] = m.NewBoolVar("")
    for c in range(1, n+1): m.AddExactlyOne([v for (cc, t, k), v in x.items() if cc == c])
    for t in range(1, n+1): m.AddExactlyOne([v for (c, tt, k), v in x.items() if tt == t])
    def val(c, t, k): return abs(t-c) if k == 'D' else N2-(t+c)
    for v in vals: m.AddExactlyOne([b for (c, t, k), b in x.items() if val(c, t, k) == v])
    brk = []
    for c in range(1, n):
        lk = []
        for t in range(1, n+1):
            for k, dt in (('D', -1), ('A', 1)):
                if (c, t, k) in x and (c+1, t+dt, k) in x:
                    b = m.NewBoolVar(""); m.AddImplication(b, x[c, t, k]); m.AddImplication(b, x[c+1, t+dt, k]); lk.append(b)
        L = m.NewBoolVar(""); m.Add(sum(lk) >= L); brk.append(L)
    m.Add(n-1-sum(brk) <= K-1)
    out = []
    for it in range(count):
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 8
        st = s.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): break
        tau = [0]*n; typ = ['']*n; on = []
        for (c, t, k), b in x.items():
            if s.Value(b): tau[c-1] = t; typ[c-1] = k; on.append(b)
        m.AddBoolOr([b.Not() for b in on])
        out.append((tau, typ))
    return out
if __name__ == "__main__":
    K = int(sys.argv[1]); cnt = int(sys.argv[2]); T = float(sys.argv[3])
    seen = set()
    for tok in sys.argv[4:]:
        p, q = map(int, tok.split(","))
        for tau, typ in designs(p, q, K, cnt, T):
            Ty = conv(type_of(tau, typ, p, q))
            if Ty in seen: continue
            seen.add(Ty)
            part, basis, free = solve_type(Ty)
            fr = [f for f in free]
            two = Ty[0] in fr or True
            pq = (Ty[0] in free) and (Ty[0]+1 in free)
            if pq: print(p, q, "2D", Ty, "::", fmt(Ty, (part, basis, free)), flush=True)
            else: print(p, q, "--", show(tau, typ), flush=True)
