# Lemma-4 designs (sigma, S) with minimum number of blocks: non-S blocks reversed, S blocks translated.
import sys
from ortools.sat.python import cp_model
def solve_l4(p, q, time=20):
    n = p+q
    m = cp_model.CpModel(); x = {}
    for c in range(1, n+1):
        for t in range(1, n+1):
            if 1 <= abs(t-c) <= p: x[c, t, 0] = m.NewBoolVar("")
            if abs(2*(t+c)-(2*n+3)) <= 2*q-1: x[c, t, 1] = m.NewBoolVar("")
    for c in range(1, n+1): m.AddExactlyOne([v for (cc, t, k), v in x.items() if cc == c])
    for t in range(1, n+1): m.AddExactlyOne([v for (c, tt, k), v in x.items() if tt == t])
    for v in range(1, p+1): m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 0 and abs(t-c) == v])
    for j in range(1, q+1): m.AddExactlyOne([b for (c, t, k), b in x.items() if k == 1 and abs(2*(t+c)-(2*n+3)) == 2*j-1])
    links = []
    for c in range(1, n):
        lk = []
        for t in range(1, n+1):
            for k, dt in ((0, -1), (1, 1)):
                if (c, t, k) in x and (c+1, t+dt, k) in x:
                    b = m.NewBoolVar(""); m.AddImplication(b, x[c, t, k]); m.AddImplication(b, x[c+1, t+dt, k]); lk.append(b)
        L = m.NewBoolVar(""); m.Add(sum(lk) >= L); links.append(L)
    m.Maximize(sum(links))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    sig = [0]*n; typ = ['']*n
    for (c, t, k), b in x.items():
        if s.Value(b): sig[c-1] = t; typ[c-1] = 'S' if k else 'N'
    return sig, typ, st == cp_model.OPTIMAL
def show(sig, typ):
    out = []; c = 0; n = len(sig)
    while c < n:
        d = c
        while d+1 < n and typ[d+1] == typ[c] and sig[d+1]-sig[d] == (1 if typ[c] == 'S' else -1): d += 1
        out.append("%s[%d..%d]->[%d..%d]" % (typ[c], c+1, d+1, sig[c], sig[d]) if d > c else "%s%d->%d" % (typ[c], c+1, sig[c]))
        c = d+1
    return " ".join(out), len(out)
if __name__ == "__main__":
    T = float(sys.argv[1])
    for tok in sys.argv[2:]:
        p, q = map(int, tok.split(","))
        r = solve_l4(p, q, T)
        if r: s, k = show(r[0], r[1]); print(p, q, k, "opt" if r[2] else "", s, flush=True)
