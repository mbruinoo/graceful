# Folded design for F(p,q): permutation tau of [1,n], n=p+q, each cell of type
#   D (diagonal):  value |tau(x)-x|
#   A (antidiag):  value 2n+1-(tau(x)+x)
# values must be exactly {1,3,..,2q-1} u {2,4,..,2p}.  Unfold: rho(x)=tau(x) (D) or 2n+1-tau(x) (A)
# on [1,n], rho(2n+1-x) = 2n+1-rho(x).  Minimise breakpoints (blocks: D reversed, A translated).
import sys
from collections import Counter
from ortools.sat.python import cp_model

def target(p, q): return sorted([2*i-1 for i in range(1, q+1)] + [2*i for i in range(1, p+1)])

def unfold(tau, typ):
    n = len(tau); N = 2*n
    rho = [0]*(N+1)
    for x in range(1, n+1):
        y = tau[x-1] if typ[x-1] == 'D' else N+1-tau[x-1]
        rho[x] = y; rho[N+1-x] = N+1-y
    return rho[1:]

def check_F(rho, p, q):
    N = len(rho)
    if sorted(rho) != list(range(1, N+1)): return False
    J = Counter(r-i-1 for i, r in enumerate(rho))
    T = Counter([s*(2*i) for i in range(1, p+1) for s in (1, -1)] + [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)])
    return J == T

def solve(p, q, time=20, fix=None, maxbreaks=None):
    n = p+q; vals = set(target(p, q)); N2 = 2*n+1
    m = cp_model.CpModel(); x = {}
    for c in range(1, n+1):
        for t in range(1, n+1):
            if abs(t-c) in vals: x[c, t, 'D'] = m.NewBoolVar("")
            if N2-(t+c) in vals: x[c, t, 'A'] = m.NewBoolVar("")
    for c in range(1, n+1): m.AddExactlyOne([v for (cc, t, k), v in x.items() if cc == c])
    for t in range(1, n+1): m.AddExactlyOne([v for (c, tt, k), v in x.items() if tt == t])
    def val(c, t, k): return abs(t-c) if k == 'D' else N2-(t+c)
    for v in vals: m.AddExactlyOne([b for (c, t, k), b in x.items() if val(c, t, k) == v])
    # smoothness: link[c]=1 if (c,t,D)&(c+1,t-1,D) or (c,t,A)&(c+1,t+1,A)
    links = []
    for c in range(1, n):
        lk = []
        for t in range(1, n+1):
            for k, dt in (('D', -1), ('A', 1)):
                if (c, t, k) in x and (c+1, t+dt, k) in x:
                    b = m.NewBoolVar(""); m.AddImplication(b, x[c, t, k]); m.AddImplication(b, x[c+1, t+dt, k]); lk.append(b)
        L = m.NewBoolVar(""); m.Add(sum(lk) >= L); m.Add(sum(lk) <= 1); links.append(L)
    if fix: fix(m, x, n)
    if maxbreaks is not None: m.Add(n-1-sum(links) <= maxbreaks)
    else: m.Maximize(sum(links))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 8
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    tau = [0]*n; typ = ['']*n
    for (c, t, k), b in x.items():
        if s.Value(b): tau[c-1] = t; typ[c-1] = k
    return tau, typ, st == cp_model.OPTIMAL

def blocks(tau, typ):
    out = []; c = 0; n = len(tau)
    while c < n:
        d = c
        while d+1 < n and typ[d+1] == typ[c] and tau[d+1]-tau[d] == (-1 if typ[c] == 'D' else 1): d += 1
        out.append((c+1, d+1, tau[c], tau[d], typ[c])); c = d+1
    return out

def show(tau, typ):
    return " ".join("%s[%d..%d]->[%d..%d]" % (k, a, b, ta, tb) if a != b else "%s%d->%d" % (k, a, ta) for a, b, ta, tb, k in blocks(tau, typ))

if __name__ == "__main__":
    q = int(sys.argv[1]); P0, P1 = int(sys.argv[2]), int(sys.argv[3]); T = float(sys.argv[4]) if len(sys.argv) > 4 else 20
    for p in range(P0, P1+1):
        r = solve(p, q, T)
        if r is None: print(p, q, "none"); continue
        tau, typ, opt = r
        assert check_F(unfold(tau, typ), p, q)
        print(p, q, len(blocks(tau, typ)), "opt" if opt else "", show(tau, typ), flush=True)
