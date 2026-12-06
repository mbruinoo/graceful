# joint.py -- joint CP-SAT for R(u) over several u at once: windows at c*u (shared relative contents),
# stretches between windows with a shared constant d.
import sys, itertools
from ortools.sat.python import cp_model

def Rdata(u):
    m, N = 2*u-1, 3*u
    L = set([0] + [j for j in range(2, N+2) if j != m])
    S = set([1] + list(range(5, 2*N, 2)) + [2*m+6])
    return N, L, S

def build(us, wins, D=(-3, -1, 1, 3, 5), lpad=8, secs=60, workers=4, extra_leaf_wins=()):
    md = cp_model.CpModel()
    hubs = [(t, e) for t, (c, lo, hi) in enumerate(wins) for e in range(lo, hi+1)]
    lw = list(wins) + list(extra_leaf_wins)
    leaves = sorted(set((t, e) for t, (c, lo, hi) in enumerate(lw) for e in range(lo-lpad, hi+lpad+1)))
    def hv(h, u): return int(wins[h[0]][0]*u) + h[1]
    def lv(l, u): return int(lw[l[0]][0]*u) + l[1]
    y = {}
    for h in hubs:
        for l in leaves:
            ok = True
            for u in us:
                N, L, S = Rdata(u)
                if lv(l, u) not in L or hv(h, u) + lv(l, u) not in S: ok = False; break
            if ok: y[h, l] = md.NewBoolVar("")
    for h in hubs: md.AddExactlyOne([v for (hh, l), v in y.items() if hh == h])
    # stretches
    order = sorted(range(len(wins)), key=lambda t: wins[t][0])
    z = {}
    stretches = []
    for a, b in zip(order, order[1:]):
        stretches.append((a, b))
    for s, (a, b) in enumerate(stretches):
        for d in D:
            ok = True
            for u in us:
                N, L, S = Rdata(u)
                lo = int(wins[a][0]*u) + wins[a][2] + 1; hi = int(wins[b][0]*u) + wins[b][1] - 1
                for i in range(lo, hi+1):
                    if i+d not in L or 2*i+d not in S: ok = False; break
                if not ok: break
            if ok: z[s, d] = md.NewBoolVar("")
        md.AddExactlyOne([z[s, d] for d in D if (s, d) in z])
    for u in us:
        N, L, S = Rdata(u)
        cl = {v: [] for v in L}; cs = {v: [] for v in S}
        for (h, l), v in y.items():
            cl[lv(l, u)].append(v); cs[hv(h, u) + lv(l, u)].append(v)
        for s, (a, b) in enumerate(stretches):
            lo = int(wins[a][0]*u) + wins[a][2] + 1; hi = int(wins[b][0]*u) + wins[b][1] - 1
            for d in D:
                if (s, d) not in z: continue
                for i in range(lo, hi+1):
                    cl[i+d].append(z[s, d]); cs[2*i+d].append(z[s, d])
        # check hub coverage of [1,N]
        cov = set(hv(h, u) for h in hubs)
        for s, (a, b) in enumerate(stretches):
            cov |= set(range(int(wins[a][0]*u) + wins[a][2] + 1, int(wins[b][0]*u) + wins[b][1]))
        assert cov == set(range(1, N+1)), (u, len(cov))
        for v in L: md.AddExactlyOne(cl[v]) if cl[v] else md.AddBoolOr([])
        for v in S: md.AddExactlyOne(cs[v]) if cs[v] else md.AddBoolOr([])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None
    sol = {'pairs': sorted((h, l) for (h, l), v in y.items() if s.Value(v)),
           'd': {s_: d for (s_, d), v in z.items() if s.Value(v)}, 'stretches': stretches}
    return s.StatusName(st), sol

if __name__ == "__main__":
    w = int(sys.argv[1]); us = list(map(int, sys.argv[2].split(',')))
    wins = [(0, 1, w), (1, -w, w), (2, -w, w), (3, -w, 0)]
    st, sol = build(us, wins, secs=float(sys.argv[3]) if len(sys.argv) > 3 else 60)
    print(st)
    if sol:
        print(sol['d'])
        for (h, l) in sol['pairs']: print('  hub %du%+d -> leaf %du%+d' % (wins[h[0]][0], h[1], wins[l[0]][0], l[1]))
